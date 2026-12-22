# ManaMunch

**Because paying €3 in shipping for a €0.10 piece of cardboard feels like a personal attack.**

Hello, fellow cardboard enthusiast.

I wanted to buy Magiccards. Somehow, this escalated into making a browser extension, comparing offers, and developing an unhealthy rivalry with international postage.

I have spent an considerable amount of time trying to make my irresponsible cardboard purchases slightly more responsible. The result is well this, Manamunch , an independent purchasing assistant for Cardmarket, built by an MTG player who got annoyed by the lackluster shopping wizard.

It compares eligible offers and seller combinations, including shipping and estimated fees, to find a better overall basket. It is not magic. It is math wearing a large wizard hat.

## What the addon actually does

-  Import your Cardmarket wants lists, supported deck lists or manual card lists.
-  Selected printings, languages, minimum conditions and seller preferences. Yes, I understand that you need *that specific artwork*.
-  Compares different seller combinations, because the cheapest individual card is not necessarily the cheapest delivered card.
-  Compare a proposed basket without adding anything. A rare moment of restraint in a Magic player's life.
-  Optionally adds the proposed cards for your manual review. It does not check out or pay for orders.
-  And its fully private.

## Download and installation

Acquire the creature from [Releases](https://github.com/WolfricStorm/Manamunch/releases).

### Chrome, Edge and Opera (including Opera GX)

1. Download the Chromium extension ZIP and extract it to a folder.
2. Open your browser's extensions manager (`chrome://extensions`, `edge://extensions` or `opera://extensions`).
3. Enable **Developer mode**, select **Load unpacked**, and choose the extracted folder containing `manifest.json`.
4. Open ManaMunch, complete the setup and grant only the website permissions you need.

### Firefox (experimental)

The fox is invited to the party, but it is still figuring out the rules.

Firefox 140 or newer is required. Download and extract the separate Firefox ZIP. Open `about:debugging#/runtime/this-firefox`, choose **Load Temporary Add-on**, and select `manifest.json`. This unsigned development build needs to be loaded again after Firefox restarts.

## The fine print, which is not optional

**Version 0.9.7 is a beta. Start with Preview only.**

Known issues include budget enforcement when actual shipping differs from estimates, and seller filter revalidation. Do a quick check and compare it to the shopping wizard. Firefox basket behavior is still soemtimes iffy and experimental.

Results depend on collected offers, available stock, your preferences and shipping estimates. Manamunch has so far beaten the shopping wizard every single time with a list of 10 or more cards.

I am trying to defeat shipping costs, not the laws of mathematics or the entire postal service. Unfortunately.

## Permissions and privacy

The extension uses browser storage for its local workspace, preferences and cached offers. Active-tab and scripting access allow it to read relevant Cardmarket pages and interact with basket controls when requested. Optional website access supports Cardmarket, its shipping information, Scryfall for card lookups, Archidekt for deck imports, and Formspree for the optional feedback form. Review the browser's permission prompts before granting access.

Please do not include credentials, addresses, order details or other private information in public bug reports. I need your bug report, not your complete character sheet.

## Found a bug? Excellent. I fear nothing. (This is a lie.)

If ManaMunch beats the Shopping Wizard, tell me. If the Shopping Wizard beats ManaMunch, tell me that too. Especially that.

Open an [issue](https://github.com/WolfricStorm/Manamunch/issues) with your browser, extension version, what happened, and anonymized comparison results or screenshots. Help me make this increasingly elaborate excuse to buy more cardboard actually useful.

---

Created by an MTG player, for MTG players. ManaMunch is an independent project, not affiliated with or endorsed by Cardmarket or Wizards of the Coast. This repository distributes beta builds and documentation; the full development source has not been published.

*May your draws be good, your mana be plentiful, and your shipping costs be suspiciously low.*
