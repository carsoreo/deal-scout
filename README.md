# deal-scout

A [Claude skill](https://docs.claude.com/en/docs/claude-code/skills) that finds out whether a price is actually good, and builds a buy-list page that shows its work.

Ask Claude something like *"find deals on the things in my notes"*, *"is this a real discount?"* or *"price out my Christmas list, used is fine"*. With this skill it will:

1. **Build the list** from your chat, notes or wishlist, and look up what each item has to fit.
2. **Search wide**: main retailers, the maker's refurbished outlet, niche sellers, secondhand marketplaces and local listings.
3. **Judge every price against its real history**, not the crossed-out "was" price, and give each item a verdict: buy now, make an offer, fair price, wait, or skip.
4. **Check it fits and is what it claims**: the right variant, compatible with your gear, with the warranty you think you're getting.
5. **Confirm the price on the live listing** before calling anything a buy.
6. **Build a page** you can filter, search and share.
7. **Stay with the purchase**: read your cart before checkout, mark what you bought, and keep watching the rest.

It never checks out, pays, messages a seller or signs in. Buying stays with you.

![The buy-list page: a headline, totals, filters and one row per item with its price, how far under its usual price it is, and a verdict](docs/screenshot.png)

## Install

Clone it into your skills folder:

```bash
git clone https://github.com/carsoreo/deal-scout ~/.claude/skills/deal-scout
```

Claude picks it up in the next session. It works best when Claude has a browser tool, since many stores block plain page fetches, but it falls back to web search and marks those prices "not checked live".

## The page

The page is one HTML file with its data inlined, so it opens from disk and can be published anywhere static.

```bash
python scripts/build.py examples/deals.json -o examples/deals.html
```

Open [`examples/deals.html`](examples/deals.html) to see it with sample data. The build needs Python 3.8+ and nothing else. It validates the data first and lists any malformed rows instead of writing a broken page.

Each row shows the price, how far under or over its usual price it is, a range bar from its lowest to highest price, a short note with the evidence, and the verdict. Lists get tabs, verdicts get filter chips, and bought items stay as a dimmed record with a running total. Light and dark themes follow the system.

Data format, in short (full example in [`examples/deals.json`](examples/deals.json), field notes in [`SKILL.md`](SKILL.md)):

```json
{
  "title": "Desk upgrade buy list",
  "headline": "Buy the monitor today. Wait on the keyboard.",
  "lists": [{
    "id": "desk", "name": "Desk upgrade",
    "sections": [{
      "name": "Monitor and mount",
      "items": [{
        "name": "27-inch 1440p OLED monitor, 240 Hz",
        "price": 279.99, "store": "Big-box store", "url": "https://...",
        "verdict": "buy",
        "history": {"low": 279.99, "avg": 341.5, "high": 449.99},
        "checked": "2026-03-14",
        "note": "Lowest price it has ever been."
      }]
    }]
  }]
}
```

## What's in the repo

| Path | What it is |
|---|---|
| `SKILL.md` | The workflow Claude follows |
| `references/sources.md` | Where to look by category, how to read price history, what to do when a site blocks automation |
| `references/pitfalls.md` | Fake-discount patterns and fit checks by category |
| `assets/template.html` | The page template |
| `scripts/build.py` | Validates `deals.json` and builds the page |
| `examples/` | Sample data and the page built from it |
| `tests/` | `python -m unittest discover tests` |

## Where it came from

It was written up after a Black Friday weekend of real shopping: a desk upgrade, a home server and gifts for three people. Most of `references/pitfalls.md` is a list of things that nearly went wrong, such as a "free power supply" bundle that had quietly ended, a refurbished drive with a 90-day guarantee on one site and five years on another, and a wishlist link that pointed at a kids' size.

## Support

If this saved you some time, you can buy me a coffee. It stays free either way.

[![Buy me a coffee](https://img.shields.io/badge/Buy_me_a_coffee-187542?style=for-the-badge&logo=buymeacoffee&logoColor=white)](https://buymeacoffee.com/carsore)

## License

MIT
