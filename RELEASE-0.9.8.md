# ManaMunch 0.9.8 — release candidate

## Changes
- Stop adding items immediately after a verified additional cart total exceeds the user’s budget, or when the budget cannot be verified. No automatic removal for budget overruns; shipping or price changes can still cause an initial overshoot.
- Require either a matching article ID or complete visible seller/price/language/condition fingerprint for exact native cart confirmation. Explicit country contradictions are never accepted. An uncertain addition is quarantined rather than repeated. This is intentionally more conservative than 0.9.7.
- Recheck visible seller type and reputation during listing preparation; exclude conflicting duplicate listing metadata.
- Reconcile known cart item values and quantities against shipment totals. If the known amounts contradict the summary, the total is reported as unknown.
- Allocate saved basket stock jointly across strict and flexible wants. Accept commas, semicolons and pipes between language choices. Reject malformed imported backup structures.
- Index local offer lookups to avoid repeatedly scanning all offers while verifying the cart. Add a bounded seller-subset search to eligible medium-size, single-copy lists, using the existing objective and checking actual estimated shipping before accepting improvements.
- Firefox: declare external query/content and optional feedback data types; request feedback consent before posting. No new marketing trackers or advertisement code.

## Validation
Original regression suite plus focused release tests; independent synthetic exhaustive and randomized pricing/capacity tests. See TEST-RESULTS-0.9.8.txt. No live Cardmarket requests or cart mutations were made in these tests. The browser executables required for actual installed-extension tests were unavailable here. Test the final browser-store packages in Chrome, Edge, Opera GX and Firefox against real Cardmarket pages before promoting to 1.0. No promise of lower basket prices than every Shopping Wizard run.

## Build and installation
Node.js 22+; no npm dependencies. Run `npm run build` from the project root. `dist` is the Chromium package and `dist-firefox` is the Firefox package. `npm test` builds both and runs offline regression tests. No remote code is loaded or executed by the extension; only native browser APIs and included source code.

Chrome/Edge/Opera: unpack the Chromium ZIP and load its manifest directory in the browser's extension developer mode for local testing, or install the store-reviewed build once published. Firefox: unpack the Firefox ZIP and use `about:debugging#/runtime/this-firefox` → Load Temporary Add-on → manifest.json. The ZIP is unsigned; permanent installation requires Mozilla signing. Do not treat the ZIP as a signed XPI.
