# Where to look, and how to read what you find

Read this before step 2 (finding prices) and step 3 (judging them).

## Contents
- Price history: how to tell a real low
- Sellers by kind
- Niche sources by category
- Secondhand: finding the going rate
- Local
- Sites that block automated browsing
- Search habits that save time

## Price history: how to tell a real low

| Source | Good for | What to read |
|---|---|---|
| camelcamelcamel | Amazon listings | Lowest, highest, current and average, split by "Amazon", "3rd party new" and "3rd party used". Search by product name or open `/product/<ASIN>`. |
| Keepa | Amazon listings | The same history as a chart, with sales-rank and stock gaps. |
| Amazon's "Typical price" line | Amazon listings | Amazon's own recent median. More honest than "List price". |
| PCPartPicker | PC components | Price history per part across several US retailers. |
| diskprices.com | Drives and memory cards | Price per TB across Amazon listings, new and used. |
| Dated deal posts (Slickdeals threads, deal blogs) | Any store | What the item sold for earlier in the year, with the date. |
| Sold listings on marketplaces | Used goods | What buyers actually paid, see "Secondhand" below. |

Rules of thumb:
- A price is a real low when it is at or near the bottom of the last 12 months, or about 15% or more under the average. "5% off its usual price" is the usual price.
- If the *highest ever* price was reached in the weeks before a sale, the discount was manufactured.
- A tracker with only a few weeks of data can't prove a low. Say "lowest tracked" and how long the tracking runs.
- Per-unit prices beat sticker prices: dollars per TB, per pack, per ounce. The bigger size is often cheaper per unit, and sometimes the other way round.

## Sellers by kind

Check at least one from each kind that applies:

1. **Main retailers.** Amazon, Best Buy, Walmart, Target, Newegg, B&H, Costco. Note who actually sells and ships a marketplace listing.
2. **The maker's own store.** Often matches retail, and sometimes runs the only real discount. Look for its **certified refurbished or outlet** page: maker-refurbished stock usually carries a real warranty.
3. **Open-box and resale sections.** Amazon Resale, Best Buy open-box (per store), Newegg open-box, Woot.
4. **Specialist sellers** for the category (next section).
5. **Secondhand marketplaces.** eBay, Mercari, Swappa, Back Market, OfferUp.
6. **Local.** Facebook Marketplace, Craigslist, stores within the user's travel range.

## Niche sources by category

These are starting points. Also search for where enthusiasts of that category say they buy ("best place to buy used <thing>") and check what turns up.

- **Hard drives and SSDs:** recertified-drive resellers such as ServerPartDeals and goHardDrive (compare the reseller's own site with its marketplace listings: same drive, different warranty). diskprices.com to rank by price per TB. Business-PC pulls on eBay for NVMe drives.
- **PC parts:** PCPartPicker, the maker's refurb outlet, Newegg open-box, eBay sold listings for the used rate.
- **Small PCs, laptops, servers:** eBay off-lease sellers, the maker's outlet (Dell Refurbished, Lenovo Outlet, HP Renew), Back Market, university and state surplus stores (usually walk-in only; call or visit), GovDeals (mostly bulk lots, pickup only).
- **Headphones, DACs, amps:** specialist stores' open-box and certified-refurbished sections (Apos Certified, Headphones.com, Bloom Audio), HifiShark to search many used listings at once, Head-Fi classifieds, Reverb.
- **Monitors and peripherals:** the maker's refurbished store, Best Buy open-box at nearby stores, eBay refurbished program listings.
- **Phones and tablets:** Swappa, Back Market, the maker's refurbished store.
- **Limited-drop brands:** the brand's own site and its announcement channels are the only source at retail. Resale usually costs more than retail, so the answer is often "wait for the next drop".
- **Collectibles and trading cards:** check the publisher's retail price first. Retail is frequently sold out and resellers charge well above it, so sold-and-shipped-by-the-retailer listings are the ones worth having.
- **Community deal forums:** Slickdeals, and the buy-and-sell and deals communities on Reddit for the category. Automated browsing is often blocked there. Ask the user to paste a page if they want it covered.

## Secondhand: finding the going rate

- Judge used prices by **sold** listings, never asking prices. On eBay, filter to "Sold items" (search URL parameters `LH_Sold=1&LH_Complete=1`).
- Take the middle of the recent sold range as the going rate. A listing is a deal when it is clearly under that with a trustworthy seller.
- Compare with new: if used is only a little cheaper than a new one with a warranty, new wins.
- Read the seller: feedback count and percentage, return policy, whether photos are of the real item, and what is stated to be included (power adapter, cables, stand).
- For anything with wear or a lifespan, ask for or look for proof: drive health and powered-on hours, battery cycle count, close-up photos of pins and ports.
- Don't recommend used flash storage (memory cards, USB sticks): fakes are common and failures are silent.
- "Make an offer" listings: suggest a concrete figure, usually 8 to 15% under asking, based on the sold range.

## Local

- Ask or infer how far the user will travel, then hold to it. A great in-store price two hours away is not a deal for them; a store 20 minutes away is.
- Search local marketplaces by the product and by the category word people actually use in listings.
- Local listings priced far under the going rate, from new accounts, with vague or copied descriptions, are usually scams. If one looks real, recommend cash on inspection in person only.
- For local pickup of used electronics, give the user a short checklist: what to test or look up before handing over money (serial number on the maker's warranty page, power-on test, every key or port).

## Sites that block automated browsing

Prefer tools in this order: the user's own browser (when they have offered it), a built-in browser, then plain web search and fetch.

- Some sites show a bot check that passes on its own after a few seconds in a real browser. Wait once and re-read. Never solve a CAPTCHA; use another source and mark the price as not checked live.
- Many stores refuse plain fetches but work in a real browser tab. Once a tab is on a site, further pages of the same site can be read from that tab, a few at a time. Pace the requests: firing dozens at once freezes the tab or trips the bot check.
- When several agents share one browser, each opens and uses its own tab and closes it when done.
- If the browser connection drops mid-job, say so, carry on with search, mark everything found that way as not checked live, and re-check once the browser is back.
- When a source can't be reached at all, tell the user which one, and offer the workaround: they paste the page and you read it.

## Search habits that save time

- Put the month and year in deal searches and check each result's date. Last year's sale posts rank high and their prices are gone.
- Search the exact model number as well as the product name; listings differ.
- When a roundup names a price, treat it as a lead and go to the listing.
- Keep a running "price to beat" per item and pass it to any subagent, so it reports only what matches or beats it.
