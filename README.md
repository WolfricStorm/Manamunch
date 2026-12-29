# ManaMunch

**Because paying €3 in shipping for a €0.10 piece of cardboard feels like a personal attack.**

Hello, fellow cardboard enthusiast.

I wanted to buy Magic cards. Somehow, this escalated into making a browser extension, comparing offers, and developing an unhealthy rivalry with international postage.

I have spent a considerable amount of time trying to make my irresponsible cardboard purchases slightly more responsible. The result is ManaMunch, an independent purchasing assistant for Cardmarket, built by an MTG player who got annoyed by the lacklustre Shopping Wizard. It is not magic. It is math wearing a large wizard hat.

## What the addon actually does

- Import Cardmarket wants lists, supported deck lists or manual card lists.
- Pick printings, languages, minimum conditions and seller preferences. Yes, I understand that you need *that specific artwork*.
- Compare seller combinations, because the cheapest individual card is not necessarily the cheapest delivered card.
- Preview a proposed basket without adding anything. A rare moment of restraint in a Magic player's life.
- Optionally add proposed cards for your manual review. It does not check out or pay for orders.
- Store your workspace locally, with no automatic analytics or advertising trackers.

## Download and installation

Acquire the creature. **Version 0.9.93** is available for manual installation.

- [ManaMunch-extension-v0.9.93.zip](downloads/v0.9.93/ManaMunch-extension-v0.9.93.zip?raw=true) — Chrome, Edge and Opera GX
- [ManaMunch-firefox-v0.9.93.zip](downloads/v0.9.93/ManaMunch-firefox-v0.9.93.zip?raw=true) — Firefox
- [Release notes](RELEASE-0.9.93.md) · [SHA-256 checksums](downloads/v0.9.93/SHA256SUMS.txt)

Earlier versions remain available under [Releases](https://github.com/WolfricStorm/Manamunch/releases).

### Chrome, Edge and Opera (including Opera GX)

1. Download the Chromium extension ZIP and extract it to a folder.
2. Open your browser's extensions manager (`chrome://extensions`, `edge://extensions` or `opera://extensions`).
3. Enable **Developer mode**, select **Load unpacked**, and choose the extracted folder containing `manifest.json`.
4. Open ManaMunch, complete setup and grant only the website permissions you need.

### Firefox (experimental)

The fox is invited to the party, but it is still figuring out the rules.

Firefox 140 or newer is required. Download and extract the separate Firefox ZIP. Open `about:debugging#/runtime/this-firefox`, choose **Load Temporary Add-on**, and select `manifest.json`. Until Mozilla signing is complete, this development build needs to be loaded again after Firefox restarts.

## The fine print, which is not optional

**Version 0.9.93 is the current beta.** Optimize checks the basket first and offers to empty it only when items are present. Review the estimate before choosing Fill basket.

This version improves interrupted basket recovery, compares standard and fewer-shipment plans, follows the active card during collection, and improves the card showcase with verified image fallbacks. Buylist includes a bottom-of-page confirmed-purchase button and local purchase-history archives.

All 733 offline regression tests passed. A live Opera GX user run completed 62/62 copies across 39 shipments; the reconciled basket was €2,259.28 compared with a €2,258.27 estimate. Some printing previews remain unresolved and one cart row required summary reconciliation. See the [complete release notes](RELEASE-0.9.93.md).

Actual prices depend on collected offers, available stock, your preferences and shipping estimates. Compare the result to the Shopping Wizard and inspect the real basket before purchasing. Firefox basket behavior remains experimental.

I am trying to defeat shipping costs, not the laws of mathematics or the entire postal service. Unfortunately.

## Permissions and privacy

Read [the privacy policy](PRIVACY.md). The extension stores its workspace, preferences and cached offers locally. Optional website access supports Cardmarket, shipping information, Scryfall lookups, Archidekt deck imports, and the optional Formspree feedback form. Review your browser's prompts before granting access.

Please do not include credentials, addresses, order details or other private information in public bug reports. I need your bug report, not your complete character sheet.

## Found a bug? Excellent. I fear nothing. (This is a lie.)

If ManaMunch beats the Shopping Wizard, tell me. If the Shopping Wizard beats ManaMunch, tell me that too. Especially that. Open an [issue](https://github.com/WolfricStorm/Manamunch/issues) with your browser, extension version, what happened, and anonymized comparison results or screenshots. For troubleshooting, use Export diagnostics at the bottom of Optimize and attach the file manually if you choose. Help me make this increasingly elaborate excuse to buy more cardboard actually useful.

Created by an MTG player, for MTG players. ManaMunch is independent, not affiliated with or endorsed by Cardmarket or Wizards of the Coast. This repository distributes beta builds and documentation; the full development source has not been published.

May your draws be good, your mana be plentiful, and your shipping costs be suspiciously low.
<img width="1298" height="514" alt="image" src="https://github.com/user-attachments/assets/bc0f556d-a288-4340-8a76-b0ec1b40c35e" />



