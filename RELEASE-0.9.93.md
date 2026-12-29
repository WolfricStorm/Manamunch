# ManaMunch 0.9.93 — Public beta

## Downloads

- [Chromium ZIP for Chrome, Edge and Opera GX](downloads/v0.9.93/ManaMunch-extension-v0.9.93.zip?raw=true)
- [Firefox 140+ temporary add-on ZIP](downloads/v0.9.93/ManaMunch-firefox-v0.9.93.zip?raw=true)
- [SHA-256 checksums](downloads/v0.9.93/SHA256SUMS.txt)

## What's new

- Improved deferred basket verification and recovery from interrupted or delayed Cardmarket operations. Offers to clear the basket only when occupied, using the native whole-cart removal control after consent.
- Compare the standard plan with a lower-shipment alternative; choosing a plan explicitly approves filling the basket. Both plans consider delivered cost.
- More stable progress display, with a prominent plan approval button and diagnostics export at the bottom of Optimize.
- Buylist follows the current card during collection. Card showcase uses exact-printing Scryfall mappings or verified Cardmarket images when available; cached metadata is local.
- Record confirmed purchase at the bottom of the Buylist. Fully purchased lists can be archived locally and restored from Purchase History. Partial purchases do not remove the entire list.
- Existing browser identities, numeric version, storage keys and optional permission scope are retained.

## Testing

- 733 automated regression tests passed, zero failed, cancelled or skipped, including mocked Chromium and Firefox flows.
- In the final live Opera GX user test, the run completed with 62 of 62 requested copies covered, 39 shipments, an estimated €2,258.27 and a reconciled actual cart total of €2,259.28 (difference €1.01). No missing copies or basket execution errors were reported.
- One row subtotal discrepancy required reconciliation against the cart summary; exact printing previews still fail for some cards. Automated tests are not a substitute for checking each actual card's printing, condition, language, seller and actual shipping before checkout.

## Beta limitations

Start with Preview only. Market offers, shipping and fees vary; the optimizer does not guarantee the global cheapest basket or better prices than the Shopping Wizard. Some exact product images remain unavailable. Firefox's manual package is unsigned and experimental; the temporary add-on must be loaded again after restarting Firefox. ManaMunch never checks out or pays for orders. Store submission and approval are separate from these manual downloads.

Full development files, test fixtures and personal diagnostics are not included in this repository.
