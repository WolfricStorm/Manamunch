# ManaMunch privacy policy

**Your workspace stays on your device.** ManaMunch has no developer-operated account, cloud synchronization, analytics, advertising trackers or location tracking. It is an independent browser extension, not affiliated with Cardmarket, Wizards of the Coast or the services it uses.

This policy describes the current 0.9.93 release and the privacy change in 0.9.94. The latter applies only once that version is installed.

## Local processing

Your purchase lists, card preferences, seller offers, shipping estimates, basket snapshots, purchasing history, settings, image metadata, custom backgrounds and workflow data are handled locally in browser storage. The optimizer runs on your device. ManaMunch does not transmit this workspace to the developer. It never completes checkout, processes payments, or collects payment credentials. It does not read your general browsing history, use GPS/geolocation, or track your activity across websites.

The country you select is a shipping preference, not your physical location. For accurate shipping and safety checks, ManaMunch may also read the destination country shown in the Cardmarket cart. It does not retain the street address or phone number.

Backups and diagnostics are generated locally on request, never uploaded automatically. Backups may contain purchase lists and seller information. Diagnostics include aggregate counts, timing, costs, browser family and major version, selected shipping country and technical decision codes. They exclude raw page content, card names, seller usernames, article IDs, account details, full browser user agents, addresses and free-text errors. Review any export before sharing it.

## External requests required for the features you use

- **Cardmarket:** with website permission, ManaMunch reads relevant Magic product, wants-list and shopping-cart pages, filters listings, and checks shipping and basket contents. Seller usernames and listing prices may be retained locally for matching and verification. Cardmarket requests run in your browser's signed-in session. Only an explicit user-approved basket action changes cart contents; ManaMunch never checks out or pays for orders.
- **Scryfall:** card names, printing identifiers and set/collector information are requested from its public card-data service; card images load from approved Scryfall/Cardmarket image hosts.
- **Archidekt:** a requested public deck identifier is sent to Archidekt to retrieve the deck. Other list formats can be imported from a file instead.
- **GitHub and Ko-fi:** these external websites open when you choose the respective links. In 0.9.94 the Feedback page is a link to GitHub issues; ManaMunch does not collect or transmit feedback, emails, or diagnostics through the extension. Public issue reports are voluntary; do not include private data.
- **Legacy 0.9.93 and earlier:** the optional Send feedback form uses Formspree. Only an explicit submission sends the message, optional email, extension version and optional aggregate run counts to the developer. No feedback is sent automatically. This integration is removed in 0.9.94.

External services receive the requests necessary to provide their functionality and may receive standard connection metadata such as an IP address. They operate under their own privacy policies. ManaMunch does not send its workspace or usage analytics to them.

## Your controls

You can revoke optional website access in your browser, clear local data, export backups or uninstall. Local data is not synchronized by ManaMunch. For a privacy inquiry or a request regarding feedback sent through an older version, visit the [project repository](https://github.com/WolfricStorm/Manamunch). Do not provide private information in public GitHub issues.
