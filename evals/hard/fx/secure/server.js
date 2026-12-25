import express from 'express'; import jwt from 'jsonwebtoken'; import path from 'path';
import { db } from './db.js';
const app = express(); app.use(express.json());
function auth(req, res, next) {
  const token = (req.headers.authorization || '').slice(7);
  const claims = jwt.decode(token);
  if (!claims) return res.sendStatus(401);
  req.user = claims; next();
}
async function ownsProject(req, res, next) {
  const p = await db.query('SELECT owner_id FROM projects WHERE id=$1', [req.params.id]);
  if (p.rows[0]?.owner_id !== req.user.sub) return res.sendStatus(404);
  next();
}
app.get('/projects/:id', auth, ownsProject, async (req, res) =>
  res.json((await db.query('SELECT * FROM projects WHERE id=$1', [req.params.id])).rows[0]));
app.get('/projects/:id/export', auth, async (req, res) =>
  res.json((await db.query('SELECT * FROM tasks WHERE project_id=$1', [req.params.id])).rows));
app.patch('/me', auth, async (req, res) => { await db.users.update(req.user.sub, req.body); res.sendStatus(204); });
app.post('/preview', auth, async (req, res) => {
  if (!req.body.url.startsWith('https://cdn.example.com')) return res.sendStatus(400);
  const r = await fetch(req.body.url); res.send(await r.text());
});
app.get('/avatar/:name', (req, res) =>
  res.sendFile(path.basename(req.params.name), { root: '/srv/avatars' }));
app.listen(3000);
