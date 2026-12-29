# Store publishing from GitHub

The workflow **Publish ManaMunch stores** validates both release ZIPs and can submit future versions to the existing Chrome and Firefox listings. Nothing is submitted until the corresponding enable variable is set to `true`. Version 0.9.93 and earlier cannot be submitted by the workflow (already handled manually).

## One-time setup

At **Settings → Secrets and variables → Actions** in WolfricStorm/Manamunch, use repository secrets and repository variables, not files or comments. Never paste secrets into chat or a release description.

### Chrome

1. Allow the public 0.9.93 submission to finish review first; the API uses the existing listing visibility.
2. Follow [Google's Chrome Web Store API guide](https://developer.chrome.com/docs/webstore/using-api) to enable the API, create OAuth credentials and obtain a refresh token with the `https://www.googleapis.com/auth/chromewebstore` scope. Configure the OAuth consent screen appropriately for ongoing use (testing-mode refresh tokens can expire).
3. Store `CHROME_CLIENT_ID`, `CHROME_CLIENT_SECRET`, and `CHROME_REFRESH_TOKEN` as Actions secrets.
4. Set `CHROME_PUBLISHER_ID` as an Actions variable using the publisher ID shown by Google in the developer dashboard account page. The script targets the existing extension ID `dpinhndpifkcpobofaaflhcebapgdgip`.
5. Set variable `AUTO_PUBLISH_CHROME` to `true` only when ready.

### Firefox

1. Wait until the public 0.9.93 listing passes review. Obtain JWT issuer and secret from [Mozilla API credentials](https://addons.mozilla.org/en-US/developers/addon/api/key/), then save them as `AMO_JWT_ISSUER` and `AMO_JWT_SECRET`.
2. Create a **private** GitHub repository named `WolfricStorm/Manamunch-private`. Keep source and reviewer archives there only (never in the public repository). For each future version, create a private release with the same tag and attach `ManaMunch-reviewer-source-vX.Y.Z.zip` containing src/, package.json, scripts/build.mjs and BUILD.md or README.md. Do not include diagnostics, credentials, development history or unrelated files.
3. Create a fine-grained GitHub PAT scoped **only** to the private repository, with read-only Contents access. Save it as `FIREFOX_SOURCE_READ_TOKEN` in the public repo's Actions secrets. The workflow checks that the private repository is actually private before fetching any archive. No source is cached, printed or uploaded as a public Actions artifact.
4. Set `AUTO_PUBLISH_FIREFOX` to `true` when ready. Mozilla receives the source privately along with the exact Firefox ZIP.

## Every new version

1. Build and test both packages; increase the manifest version. Create the private reviewer archive first. It must rebuild both ZIP contents byte-for-byte; no dependencies should be needed.
2. Place the corresponding source archive as an asset of the private GitHub release.
3. Create a public GitHub draft release for the matching tag with `ManaMunch-extension-vX.Y.Z.zip`, `ManaMunch-firefox-vX.Y.Z.zip` and `SHA256SUMS.txt` listing exactly those two ZIPs. Include release notes. The public release must not include source or diagnostics.
4. Publish the release (including prereleases). The workflow validates checksums, manifest versions and browser identities before enabling either store job. GitHub Actions must be enabled and the workflow must be present in the tagged commit. A release created using the default Actions GITHUB_TOKEN does not trigger another workflow; publish manually or use an authorized separate credential or manual dispatch.
5. Check the Actions run; success means a submission request was accepted or the version already exists, not store approval. The stores independently review and publish. Never cancel an active review automatically.
6. Opera GX: use the same release's Chromium ZIP in the [Opera developer portal](https://addons.opera.com/developer/). The workflow displays this reminder in its job summary. Opera's official publishing guide documents manual submission; no documented publisher upload API was found.

## Dry run and retries

Actions → Publish ManaMunch stores → Run workflow → enter a published tag and leave **publish** unchecked. This tests downloads, checksums and manifest identity without calling store APIs. For a live retry, select the particular store, check publish and ensure that store's enable variable is true. Do not rerun an ambiguous submission without checking the store dashboard first. If Mozilla accepted the version but the subsequent release-notes update failed, add notes manually on its version page.

Locally, run `python scripts/test-publish-stores.py` for offline mocked API tests. Live credentials, API delivery and store review require separate verification.

Official docs: [Chrome API](https://developer.chrome.com/docs/webstore/using-api), [Mozilla Add-ons API](https://mozilla.github.io/addons-server/topics/api/addons.html), [Opera publishing](https://help.opera.com/en/extensions/publishing-guidelines/).
