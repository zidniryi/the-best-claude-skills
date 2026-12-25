Finance rules: report revenue per calendar month in EUR, Europe/Berlin time (UTC+1 in these months).
Revenue = paid orders minus refunds, refunds counted in the month the refund happened.
Internal test accounts use the domain @acme-test.com and never count.
orders.csv amounts: rows with source=web are in euros, source=app are in cents.
Convert USD with the rate for the order's month in fx.csv.
