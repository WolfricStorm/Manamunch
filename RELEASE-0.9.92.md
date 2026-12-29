# ManaMunch 0.9.92 — purchasing workspace update

Built on the corrected 0.9.90 project. Update the existing extension in place; the extension name, Firefox ID, permissions, and existing workspace storage keys remain unchanged. Back up the workspace before updating.

## Basket verification update

- Optimize and Re-optimize check the current Cardmarket basket before collecting offers. An empty basket goes straight to collection. With items present, choose Keep items and continue, Empty basket and continue or Cancel. Clearing requires a matching second inventory and a verified empty result. Incomplete reads stop the run safely.
- The full-list estimate excludes existing basket contents. Fill basket checks actual quantities and reuses recent compatible offers. The previous allocation can compete again if all listings still qualify. A changed allocation or a higher estimate still requires review.
- A cleared access or login page can resume the interrupted read automatically. Manual pauses and cancellations take priority. Recovery never solves a challenge or resends an uncertain click.
- When all quantities are present, ManaMunch rechecks mismatched listings. It can reconcile a single row price discrepancy using an exact listing, verified seller subtotal, matching cart overview and independently checked requirements. An increase must be fully explained by verified shipping and fees. Budget and ownership checks still apply.
- If an eligible full basket still needs verification, leave the dashboard and Cardmarket basket open. Two matching reads can move it to a read-only price review after the discrepancy clears. Unresolved actions and ambiguous changes can still need manual review.
- The learning notice is red. Export diagnostics stays in the header and includes aggregate basket checks, plan differences and recovery outcomes.

## Changes
- Purchase cards combines the original Overview and import screen. Cardmarket, deck link and manual text/CSV imports are all visible above the existing purchasing workspace and purchase history. The separate List(s), Settings, Feedback and Ko-fi controls remain.
- Optimize remains on List(s), beneath the editable card table and card preview. The read-only estimate remains a separate step before Fill basket. Estimated and verified totals are emphasized, and the explicit Fill basket action is larger and green. Technical timing information is grouped under Advanced diagnostics.
- Card requirements live in Settings, with a shortcut beside both deck import actions and a return link to the original form. The URL, list name, source, and pasted/uploaded text are kept in the current dashboard session. Preferences are automatically stored locally; reset restores the existing keep-imported semantics. Cardmarket Wants Lists retain their own restrictions. Direct Moxfield import is not newly supported; use its export as before.
- Settings expands inline, scrolls to the chosen section, and reveals content with a short downward animation (reduced-motion supported). About includes repository, releases, privacy and feedback links and a note about ongoing development.
- The Fast/Thorough choices and Collection Performance setup/settings section are removed. Existing configurations and restored backups use the established Balanced collection baseline. Existing Balanced workflow signatures are unchanged; a saved preview from another collection mode may need to be re-optimized.
- Access recovery checks the existing page every 750 ms instead of 2 seconds, after a 250 ms initial delay instead of 1 second. Existing tab-load events plus tab activation and dashboard visibility/focus can trigger checks. This is passive page inspection only: no challenge bypass, forced refresh, additional network traffic or replay of unverified actions. Browser background scheduling can delay the checks. The user must still clear the obstruction; ambiguous or non-recoverable failures retain the previous safeguards.
- A concise learning note explains that verified shipping observations can help future runs find cheaper combinations, without promising the absolute lowest price or a cheaper result each time.

## Compatibility and scope
The core solver, offer matching and shipping rate calculations are unchanged. This update changes the dashboard workflow, comparison inputs, basket checks and recovery. No new permissions are required.

New import defaults are stored as installation-local preferences, separate from workspace JSON exports. Existing saved lists and printings are not rewritten by changing them.

## Verification
- 700 offline regression tests passed, with no failures or skips. All 1,920 independently evaluated optimization scenarios passed. Both distribution ZIPs passed integrity and manifest-version checks. See [SHA-256 checksums](downloads/v0.9.92/SHA256SUMS.txt).
- Dashboard tests exercise imports, preferences navigation, preview and explicit fill in both browser builds, and simulated 62-card cart recovery/re-optimization.
- Live Cardmarket and visual browser testing remain pending. The local browser executable was unavailable; no live site requests or cart actions were made.

## Downloads

- [ManaMunch-extension-v0.9.92.zip](downloads/v0.9.92/ManaMunch-extension-v0.9.92.zip?raw=true)
- [ManaMunch-firefox-v0.9.92.zip](downloads/v0.9.92/ManaMunch-firefox-v0.9.92.zip?raw=true)
