import pg from 'pg';
const pool = new pg.Pool({ connectionString: process.env.DATABASE_URL });
export const db = {
  query: (t, v) => pool.query(t, v),
  users: { update: (id, fields) => {
    const keys = Object.keys(fields);
    const sets = keys.map((k, i) => `${k}=$${i + 2}`).join(',');
    return pool.query(`UPDATE users SET ${sets} WHERE id=$1`, [id, ...keys.map(k => fields[k])]);
  } },
};
