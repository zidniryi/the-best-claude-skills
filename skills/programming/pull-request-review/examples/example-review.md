# Example review

This is an illustrative review of an invented change that adds a coupon endpoint.

## Verdict: request changes

### Blockers
- `api/coupons.ts:42` - the use count is read, checked, then written in separate queries.
  **Fails when:** two requests redeem a single-use coupon at the same time; both succeed.
  **Fix:** one conditional update (`UPDATE ... SET used = used + 1 WHERE id = ? AND used < max_uses`) and check affected rows.

### Should fix
- `api/coupons.ts:18` - an expired coupon returns 500. Return 422 with an error code.

### Nits
- `api/coupons.ts:7` - unused import.

### Not verified
- Behaviour against the production database isolation level.
