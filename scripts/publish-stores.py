#!/usr/bin/env python3
"""Verify release packages and submit existing ManaMunch listings via official APIs."""
import argparse, base64, hashlib, hmac, json, os, re, secrets, stat, subprocess
import sys, tempfile, time, urllib.error, urllib.parse, urllib.request, zipfile
from pathlib import Path, PurePosixPath

BASELINE = (0, 9, 93)
CHROME_ID = "dpinhndpifkcpobofaaflhcebapgdgip"
FIREFOX_GUID = "manamunch@manamunch.local"
AMO = "https://addons.mozilla.org/api/v5"
AMO_ADDON = AMO + "/addons/addon/" + urllib.parse.quote(FIREFOX_GUID, safe="") + "/versions/"

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def version(value):
    require(bool(re.fullmatch(r"(?:0|[1-9]\d{0,4})(?:\.(?:0|[1-9]\d{0,4})){2,3}", value)), "Invalid version")
    parts = tuple(map(int, value.split(".")))
    require(all(x <= 65535 for x in parts), "Invalid version segment")
    return parts + (0,) * (4 - len(parts))

def validate_tag(tag, live=False):
    require(tag.startswith("v"), "Expected v-prefixed release tag")
    v = tag[1:]
    require(not live or version(v) > BASELINE + (0,), "Already-submitted baseline or older version; live publishing blocked")
    version(v)
    return v

def env(name):
    value = os.environ.get(name, "")
    require(bool(value), f"Missing required setting: {name}")
    return value

def packages(directory, v):
    return [directory / f"ManaMunch-{kind}-v{v}.zip" for kind in ("extension", "firefox")]

def zip_contents(path):
    with zipfile.ZipFile(path) as z:
        files = {}
        total = 0
        for info in z.infolist():
            p = PurePosixPath(info.filename)
            require(not p.is_absolute() and ".." not in p.parts and "\\" not in info.filename and not stat.S_ISLNK(info.external_attr >> 16), "Unsafe path in ZIP")
            if info.is_dir():
                continue
            require(info.filename not in files and str(p) == info.filename, "Duplicate or noncanonical ZIP member")
            total += info.file_size
            require(total <= 100_000_000, "ZIP expands beyond safety limit")
            files[info.filename] = z.read(info)
        return files

def verify(directory, v):
    expected = packages(directory, v)
    checksums = {}
    for line in (directory / "SHA256SUMS.txt").read_text().splitlines():
        if line.strip():
            match = re.fullmatch(r"([0-9a-fA-F]{64}) [ *]([^/\\]+)", line)
            require(match is not None, "Invalid checksum line")
            digest, name = match.groups()
            require(name not in checksums, "Duplicate checksum entry")
            checksums[name] = digest.lower()
    require(set(checksums) == {p.name for p in expected}, "Checksums must cover exactly the two release ZIPs")
    for p in expected:
        require(hashlib.sha256(p.read_bytes()).hexdigest() == checksums[p.name], "Checksum mismatch: " + p.name)
        files = zip_contents(p)
        m = json.loads(files["manifest.json"])
        require(m["name"] == "ManaMunch" and m["version"] == v and m["manifest_version"] == 3, "Manifest identity/version mismatch")
        if "firefox" in p.name:
            require(m.get("browser_specific_settings", {}).get("gecko", {}).get("id") == FIREFOX_GUID, "Firefox GUID mismatch")
        else:
            require("service_worker" in m["background"], "Not Chromium package")
    print(f"Verified both ManaMunch {v} ZIPs and checksums")

def verify_source(directory, v):
    archive = directory / f"ManaMunch-reviewer-source-v{v}.zip"
    files = zip_contents(archive)
    permitted = {"package.json", "scripts/build.mjs", "BUILD.md", "README.md"}
    require(all(n.startswith("src/") or n in permitted for n in files), "Reviewer archive contains unrelated development files")
    require("package.json" in files and "scripts/build.mjs" in files and ("BUILD.md" in files or "README.md" in files), "Incomplete build inputs")
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        for name, body in files.items():
            dest = root / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(body)
        require(json.loads(files["package.json"])["version"] == v, "Private source version mismatch")
        # No store credentials or private-repo token in the build environment.
        build = subprocess.run(["npm", "run", "build"], cwd=root, env={"PATH": os.environ["PATH"], "HOME": temp, "CI": "true"}, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
        require(build.returncode == 0, "Reviewer source failed to build")
        for model, p in zip(("dist", "dist-firefox"), packages(directory, v)):
            output = root / model
            actual = {f.relative_to(output).as_posix(): f.read_bytes() for f in output.rglob("*") if f.is_file()}
            require(actual == zip_contents(p), f"Private source does not reproduce {model}")
    print("Private source reproduces both release packages byte-for-byte; source not logged")

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def request(url, method="GET", headers=None, data=None, allowed=()):
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=90) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as error:
        if error.code in allowed:
            return error.code, {}
        # Do not log API bodies, which may contain private data.
        raise RuntimeError(f"Store API returned HTTP {error.code}; check dashboard before retrying") from None

def chrome(directory, v):
    token_data = urllib.parse.urlencode({"client_id": env("CHROME_CLIENT_ID"), "client_secret": env("CHROME_CLIENT_SECRET"), "refresh_token": env("CHROME_REFRESH_TOKEN"), "grant_type": "refresh_token"}).encode()
    _, result = request("https://oauth2.googleapis.com/token", "POST", {"Content-Type": "application/x-www-form-urlencoded"}, token_data)
    auth = {"Authorization": "Bearer " + result["access_token"]}
    publisher = env("CHROME_PUBLISHER_ID")
    require(bool(re.fullmatch(r"[a-zA-Z0-9_-]+", publisher)), "Invalid Chrome publisher ID")
    resource = f"publishers/{publisher}/items/{CHROME_ID}"
    base = "https://chromewebstore.googleapis.com/v2/" + resource
    def status():
        return request(base + ":fetchStatus", headers=auth)[1]
    current = status()
    require(current.get("itemId") == CHROME_ID and not current.get("takenDown"), "Unexpected or removed Chrome listing")
    for key in ("publishedItemRevisionStatus", "submittedItemRevisionStatus"):
        revision = current.get(key) or {}
        state = revision.get("state")
        versions = [c["crxVersion"] for c in revision.get("distributionChannels", []) if c.get("crxVersion")]
        if v in versions:
            require(state in ("PUBLISHED", "PENDING_REVIEW"), "This version exists but needs manual review")
            print("Chrome version already published or pending review; no duplicate submission")
            return
        require(not any(version(x) >= version(v) for x in versions), "Chrome already has a newer release")
        require(key != "submittedItemRevisionStatus" or state not in ("PENDING_REVIEW", "STAGED"), "Another Chrome version is in review; retry after review")
    _, upload = request("https://chromewebstore.googleapis.com/upload/v2/" + resource + ":upload", "POST", {**auth, "Content-Type": "application/zip"}, packages(directory, v)[0].read_bytes())
    state = upload.get("uploadState")
    for _ in range(60):
        if state != "IN_PROGRESS":
            break
        time.sleep(5)
        state = status().get("lastAsyncUploadState")
    require(state == "SUCCEEDED", "Chrome package upload did not succeed")
    request(base + ":publish", "POST", auth, b"")
    # Accepted submission is not the same as a live release.
    print("Chrome publish request accepted; review dashboard for final status")

def b64(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=")

def jwt():
    now = int(time.time())
    header = b64(b'{"alg":"HS256","typ":"JWT"}')
    claims = b64(json.dumps({"iss":env("AMO_JWT_ISSUER"),"jti":secrets.token_hex(16),"iat":now,"exp":now+60}, separators=(",",":")).encode())
    unsigned = header + b"." + claims
    return (unsigned + b"." + b64(hmac.new(env("AMO_JWT_SECRET").encode(),unsigned,hashlib.sha256).digest())).decode()

def multipart(fields, uploads):
    boundary = secrets.token_hex(24)
    parts = []
    for key, value in fields.items():
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n{value}\r\n'.encode())
    for key, path in uploads.items():
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"; filename="{path.name}"\r\nContent-Type: application/zip\r\n\r\n'.encode()+path.read_bytes()+b"\r\n")
    return "multipart/form-data; boundary="+boundary, b"".join(parts)+f"--{boundary}--\r\n".encode()

def amo(url, method="GET", fields=None, uploads=None, payload=None, allowed=()):
    headers = {"Authorization": "JWT "+jwt()}
    body = None
    if fields is not None:
        headers["Content-Type"], body = multipart(fields, uploads or {})
    elif payload is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(payload).encode()
    return request(url, method, headers, body, allowed)

def firefox(directory, v):
    source = directory / f"ManaMunch-reviewer-source-v{v}.zip"
    # Private source was independently rebuilt by the preceding workflow step.
    require(source.is_file(), "Missing private source archive")
    ver_url = AMO_ADDON + v + "/"
    code, existing = amo(ver_url, allowed=(404,))
    if code == 200:
        require(existing.get("version") == v and existing.get("channel") == "listed", "Existing version is not a public submission")
        print("Firefox version already exists; no duplicate submission. Check review status.")
        return
    _, upload = amo(AMO+"/addons/upload/", "POST", {"channel":"listed"}, {"upload":packages(directory,v)[1]})
    uid = upload["uuid"]
    require(bool(re.fullmatch(r"[a-fA-F0-9-]+", uid)), "Unexpected upload ID")
    for _ in range(60):
        _, status = amo(AMO+f"/addons/upload/{uid}/?full_check=true&addon=manamunch")
        if status.get("processed"):
            break
        time.sleep(5)
    require(status.get("processed") and status.get("valid") and status.get("version")==v and not status.get("submitted"), "Firefox validation failed or did not finish")
    _, created = amo(AMO_ADDON, "POST", {"upload":uid}, {"source":source})
    require(created.get("version")==v, "Unexpected Mozilla version response; check dashboard")
    notes = f"ManaMunch {v}. Release notes: https://github.com/WolfricStorm/Manamunch/releases/tag/v{v}"
    amo(ver_url, "PATCH", payload={"release_notes":{"en-US":notes},"approval_notes":"Private source archive accompanies the submission. Extract and follow its build instructions. The GitHub workflow verified both release packages byte-for-byte. Desktop Firefox only; no automatic checkout. Review actual basket before purchasing.","compatibility":["firefox"]})
    print("Firefox version submitted with private reviewer source; awaiting review")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command",choices=["verify","verify-source","chrome","firefox"])
    parser.add_argument("tag")
    parser.add_argument("directory",type=Path)
    args = parser.parse_args()
    v = validate_tag(args.tag, args.command in ("chrome","firefox"))
    verify(args.directory,v)
    if args.command=="verify-source":
        verify_source(args.directory,v)
    if args.command=="chrome":
        chrome(args.directory,v)
    if args.command=="firefox":
        firefox(args.directory,v)

if __name__=="__main__":
    try:
        main()
    except Exception as error:
        # Never print unexpected response data or tracebacks containing secrets.
        print(str(error) if isinstance(error,RuntimeError) else f"Publishing failed ({type(error).__name__}); check the store dashboard before retrying",file=sys.stderr)
        sys.exit(1)
