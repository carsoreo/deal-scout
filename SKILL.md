---
name: deal-scout
description: Find out whether a price is actually good and where to buy something for the least money. Researches current prices for a shopping list across retailers, outlets and secondhand markets, checks each price against its real price history (not the crossed-out "was" price), checks that each item fits the buyer's gear, and builds a buy-list page with a verdict on every item. Use this whenever the user wants deals found, prices compared, a discount checked for being real, a buy-now-or-wait call, a sale shopped (Black Friday, Prime Day, back to school), a wishlist or gift list priced, something found used or refurbished, a cart checked before checkout, or prices watched over time, even if they never say the word "deal".
---

# Deal Scout

Turn "find me deals on the things I need" into a short list of things worth buying now, each with proof, plus an honest account of everything that isn't worth it yet.

Most deal hunting fails in one of three ways: it trusts the crossed-out price, it recommends the cheapest thing that doesn't fit, or it reports a price from an article that ended yesterday. The workflow below exists to prevent those three.

## Ground rules

- **Research only.** Never check out, pay, bid, send an offer or a message to a seller, sign in, enter payment details, or solve a CAPTCHA. The purchase is always the user's click. Add an item to a cart only when the user asks for exactly that, and then report what is in the cart without checking out.
- **Say how you know.** Every price is either checked on the live listing (record the date) or taken from a report (say so). Never present the second as the first.
- **Keep private things private.** Lists often come from the user's notes and messages. Don't put names, addresses or account details into search queries or onto a page that may be shared.

## Workflow

### 1. Build the list

Collect what the user wants from wherever they point: the chat, their notes, a wishlist, screenshots, a gift list in a message thread. For each item write down:

- **What exactly:** model, size, capacity, colour, variant.
- **What it must fit:** the device, room, body or person it is for. Look these facts up before pricing anything (the user's notes, the device's settings page, a spec sheet). A part that doesn't fit is the most expensive one.
- **Limits:** budget ceiling, deadline, new-only or used-is-fine, brands they will or won't consider.

Ask only what blocks the search. Otherwise assume, say what you assumed, and keep going. When the user corrects a fact ("it's the Plus model", "nearby pickup is fine, a two-hour drive isn't"), treat it as a rule for the rest of the job, including any agents or scheduled checks you started.

### 2. Find current prices, wide first

For each item gather candidates from several kinds of seller, because the best price is often not at the store everyone checks first:

1. Main retailers.
2. The maker's own store and its refurbished outlet.
3. Specialist and niche sellers for the category.
4. Secondhand marketplaces, using sold listings to learn the going rate.
5. Local listings and stores within the distance the user will actually travel.

Read `references/sources.md` for where to look by category, how to read price history, and how to get past sites that block automated browsing. If the list is long and you can run subagents, split it by category and run them in parallel. Give each one the ground rules, the fit facts, the current best price to beat, and its own browser tab.

### 3. Judge every price against its history

Ignore list prices and "was" prices: they are set to make the discount look big. Compare with what the item really sold for:

- Price trackers for the store in question (lowest, highest and average over the past year).
- Dated deal posts from earlier in the year.
- For used goods, recent *sold* prices, not asking prices.

Then assign one verdict per item:

| Verdict | Meaning |
|---|---|
| `buy` | At or near its lowest in about a year, or roughly 15% or more under its usual price. Checked live. |
| `haggle` | A used or local listing at a fair asking price where a lower offer is realistic. Say what to offer. |
| `fair` | Its normal price. Fine if needed now; no reason to hurry. |
| `wait` | Above its usual price, or a better price is likely soon. Say what price to wait for. |
| `skip` | A fake discount, the wrong fit, or worse value than another row. Say why in one line. |
| `bought` | The user bought it. Keep the row as a record. |

When a whole category has moved (a shortage, a new generation), judge against the current market and say what it cost before, so "good for now" isn't mistaken for "cheap".

### 4. Check it fits and is what it claims

Before anything gets `buy` or `haggle`, run the checks in `references/pitfalls.md`. The short version:

- **Variant:** the listing's selected size, colour, capacity and model match the item, not the default option.
- **Compatibility:** it works with the user's gear (slots, ports, dimensions, power, standards).
- **Condition and warranty:** new, open box, renewed and used carry very different guarantees, sometimes for the same item from the same seller on different sites.
- **Total cost:** shipping, required extras (a cable, an adapter, a cooler), and coupons that must be clipped or typed.
- **The claim itself:** if the user needs a specific feature, find it in the listing. Look at the photos and spec sheet too, and say so when you could not see them.

### 5. Confirm live before saying "buy"

Prices in articles and trackers are leads. Before recommending, open the listing and confirm the price, the seller, the selected variant and that it is in stock, then record today's date as `checked`. If you can't reach the site, keep the row but leave `checked` empty so the page marks it "not checked live", and tell the user which ones those are.

### 6. Build the page

Put the results in a `deals.json` file and build a single-file page from it:

```bash
python scripts/build.py deals.json -o deals.html
```

The build validates the data first and stops with a list of problems if a row is malformed. The page shows a headline, totals, filters by verdict, search, and for each row the price, how far under or over its usual price it is, a low-to-high range bar, the note, and the verdict. It works opened from disk, attached to a message, or published as a page or artifact.

Data format (see `examples/deals.json` for a full one):

```json
{
  "title": "Desk upgrade buy list",
  "updated": "2026-03-14T09:30:00",
  "currency": "USD",
  "headline": "Buy the monitor today. Wait on the keyboard.",
  "lede": "One or two sentences of context the reader needs.",
  "lists": [{
    "id": "desk", "name": "Desk upgrade",
    "sections": [{
      "id": "screen", "name": "Monitor and mount", "hint": "optional short context",
      "items": [{
        "name": "27-inch 1440p OLED monitor, 240 Hz",
        "price": 279.99, "store": "Big-box store", "url": "https://...",
        "verdict": "buy",
        "history": {"low": 279.99, "avg": 341.5, "high": 449.99},
        "checked": "2026-03-14",
        "note": "Why this verdict, and anything to do before buying.",
        "links": [{"label": "Alternative, $269.99", "url": "https://..."}]
      }]
    }],
    "notes": [{"title": "What fits", "body": "Plain text. Blank line for a new paragraph."}]
  }]
}
```

Optional item fields: `qty`, `condition` ("used", "open box", "recertified"), `priceText` (shown in place of the number, such as "~$95"), `priceNote` (a short line under the price when there is no history, such as "$19 per TB").

Writing the page:

- **The headline is the finding**, not a title: "Buy the monitor today. Wait on the keyboard."
- **Group sections by what the things are for** (a room, a project, a person). Verdicts are already filterable.
- **Order rows by how much they matter**, best buy first, with alternatives and skips after it.
- **Each note says why**, in a sentence or two: the evidence for the verdict and the one thing to check or do. Text is shown as plain text, so write no HTML.
- Use more than one list when the shopping splits naturally (your own list and a gift list); each gets a tab.

To change one row later, edit its line in `deals.json` and rebuild. In a built page each item also sits on a single line inside the `deals-data` block, so a published page can be edited in place.

### 7. Stay with the purchase

- **Cart check.** When asked, read the cart and compare it with the picks: right variant, right quantity, right price, nothing missing. Point out anything odd, including things that are fine. Change nothing.
- **Mark what's bought.** When the user says they bought something, set its verdict to `bought`, update the headline and totals, and stop re-checking it.
- **Watch, if the sale runs for days.** Offer a recurring check. Each run re-checks only what is still open, updates the page, and alerts the user only when something real changed: a new low, a deal that ended, a better option. Keep the watch's instructions current as the user buys things and changes their mind.

## Reporting to the user

Lead with the answer: what to buy now, what to make an offer on, what to wait for. Give each price with a link. Say which prices you could not check live and which sources you could not reach. When an earlier recommendation turns out wrong (the deal ended, a spec was misread), say so plainly and correct the page. Don't bring back things the user already turned down.
