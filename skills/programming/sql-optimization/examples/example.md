# SQL Query Optimization: worked example

An illustrative example with invented details.

**Request:** "This takes 4 seconds: `SELECT * FROM orders WHERE date(created_at) = '2026-03-01'`"

**Change:**
```sql
CREATE INDEX CONCURRENTLY orders_created_at ON orders (created_at);
SELECT * FROM orders
WHERE created_at >= '2026-03-01' AND created_at < '2026-03-02';
```
**Why:** the function hid the column from the index.
**Cost:** every insert maintains one more index.
**Verify:** compare `EXPLAIN (ANALYZE, BUFFERS)` and row counts. Not run here.
