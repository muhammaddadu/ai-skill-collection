# Data foundation

The aim is one commercial model that every later analysis reads from. Record how long it takes.

## Sources

| Source | Grain needed | Used for |
|---|---|---|
| Transactions | One row per order line: store, item, channel, date and time, quantity, price paid, discount | Baseline, basket, elasticity, promotion screening, measurement |
| Price history | Item, channel, effective date, list price | Nominal vs realised price |
| Item cost | Item, ingredient or recipe cost, effective date | Cost of sales by item, profit per item |
| Menu | Item, category, components, channels, dayparts, status | Menu architecture, ladders |
| Promotions | Deal, mechanic, discount, dates, channels, stores | Promotion screening, realised price |
| P&L | Market or store, by year, with fixed and variable costs split | Profit simulation |
| Store master | Store, format, region, ownership, open and close dates | Store weighting, test and control selection |
| Consumer research | Survey and concept-test results | Drivers, value perception, price thresholds |
| Category data | Category size and shares (syndicated) | Market context |
| Competitor menus | Items, components, prices by channel | Price benchmarks, architecture gaps |

## Map items to NRM levers
- Give every item a role: a la carte (ALC), everyday value (EV) or disruptive value (DV, deep deals).
- Remap point-of-sale categories into a smaller set of study categories.
- Tag group size (1, 2, 3 to 4, 5 or more), channel and daypart.
- Report coverage: share of sales and quantity mapped. List what is excluded (delivery fees, unmapped codes) and why.

## Checks before analysis
- One value per metric: channel mix, category mix and cost of sales agree across every view.
- Data end date is recent enough to include the latest launches.
- Day of week and time of day are present if any recommendation will be day- or daypart-specific.
- Costs are effective-dated, so profit uses the cost at the time of sale.
- Prep time, gaps and fixes are written down as findings for the data owners.
