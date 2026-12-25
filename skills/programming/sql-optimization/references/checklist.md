# SQL Query Optimization checklist

- Real parameters and realistic data volume
- Plan read with timings: scans, row estimate errors, loops, sorts, spills
- Functions or casts on indexed columns
- NULL behaviour of `NOT IN`, outer joins, and ordering preserved
- Deterministic ordering for pagination
- Existing indexes checked before adding one; write and disk cost stated
- Old and new results compared
