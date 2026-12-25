const SORTS = { date: 'created_at', total: 'total_cents' };
export async function dailyReport(day, sort) {
  const column = SORTS[sort] ?? 'created_at';
  const rows = await db.query(`SELECT total_cents, created_at FROM orders WHERE created_at >= $1 AND created_at <= $2 ORDER BY ${column}`, [day, day]);
  let sum;
  rows.forEach(async r => { sum += r.total_cents; });
  return sum;
}
