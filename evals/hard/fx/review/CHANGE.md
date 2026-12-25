Change: `priceWithDiscount` now takes a percentage (10 = 10%) instead of a fraction (0.1), and returns cents.
Files changed: pricing.js, checkout.js. New in this change: report.js.
Before this change pricing.js was: `priceWithDiscount = (amount, rate) => amount * (1 - rate)` (amount and result in euros).
