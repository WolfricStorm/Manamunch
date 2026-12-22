# ManaMunch

**More cards. Less shipping. More mana.**

ManaMunch is an independent browser extension for Magic: The Gathering collectors and players who shop on Cardmarket. It compares eligible card offers and seller combinations, taking shipping costs into account rather than simply choosing the cheapest individual listing.

## What it does

- Import Cardmarket wants lists, supported deck lists or manual card lists.
- Respect your selected printings, languages, minimum conditions and seller preferences when comparing offers.
- Compare combined and separate shipments, including estimated shipping and fees.
- Preview a suggested basket without adding cards.
- Optionally prepare a Cardmarket basket for manual review; ManaMunch does not complete checkout or pay for orders.

## Download and installation

Visit [Releases](https://github.com/WolfricStorm/Manamunch/releases) for available beta packages.

### Chrome, Edge and Opera (including Opera GX)

1. Download the Chromium extension ZIP from Releases and extract it to a folder.
2. Open your browser's extensions manager (`chrome://extensions`, `edge://extensions` or `opera://extensions`).
3. Enable Developer mode, select **Load unpacked**, and choose the extracted folder containing `manifest.json`.
4. Open ManaMunch and follow the setup instructions. Grant only the website permissions you need.

### Firefox (experimental)

Firefox 140 or newer is required. Download and extract the separate Firefox ZIP. Open `about:debugging#/runtime/this-firefox`, choose **Load Temporary Add-on**, and select `manifest.json`. This unsigned development build is temporary and will need to be reloaded after Firefox restarts.

## Beta testing — please read

**0.9.7 is a pre-release, not a finished production build. Use Preview only for your initial comparisons.** Known issues include budget enforcement after actual shipping differs from estimates, incomplete or contradictory basket verification, and seller-filter revalidation. Do not rely on the configured budget as a hard spending limit. Always independently check every card, quantity, printing, seller and actual shipping fee before checkout. Firefox basket behavior is still experimental.

Results depend on the offers collected, stock availability, seller preferences and postage estimates. A lower price than the Shopping Wizard is not guaranteed. Live browser behavior still needs testing.

## Permissions and privacy

The extension uses browser storage for its local workspace, preferences and cached offers. Active-tab and scripting access enable it to read relevant Cardmarket pages and interact with basket controls when requested. Optional website access supports Cardmarket, its shipping information, Scryfall for card lookups, Archidekt for deck imports, and Formspree for the optional feedback form. Review the browser's permission prompts before granting access.

Never include account credentials, addresses, order details or other private information in public bug reports.

## Feedback

Have a list where ManaMunch performs better or worse than the Shopping Wizard? Found a bug? Open an [issue](https://github.com/WolfricStorm/Manamunch/issues) and include your browser, extension version, a brief description, and anonymized results or screenshots.

ManaMunch is an independent project. It is not affiliated with or endorsed by Cardmarket or Wizards of the Coast. This repository distributes beta builds and documentation; the full development source has not been published.
