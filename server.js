// Servidor próprio do imaginaAI.
// Serve o index.html e as imagens das cartas (pasta cartas/) e guarda as salas (o
// mesmo formato de documentos que o jogo usava no banco do claude.ai). Sem
// dependências: só Node.js 18 ou mais novo.
//
//   node server.js            -> http://localhost:3000
//   PORT=8080 node server.js  -> outra porta
//
// Variáveis de ambiente (todas opcionais):
//   PORT          porta HTTP (padrão 3000)
//   DATA_FILE     arquivo onde as salas são salvas (padrão ./data/salas.json)
//   ALLOW_ORIGIN  origens que podem usar a API, separadas por vírgula, quando o
//                 index.html está hospedado em outro endereço (ex.: GitHub Pages).
//                 Use * para liberar qualquer origem.
//   MAX_ROOMS     máximo de salas guardadas ao mesmo tempo (padrão 500)
//   ROOM_TTL_H    horas sem movimento até a sala ser apagada (padrão 48)

'use strict';
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');

const PORT = Number(process.env.PORT) || 3000;
const DATA_FILE = process.env.DATA_FILE || path.join(__dirname, 'data', 'salas.json');
const ALLOW = (process.env.ALLOW_ORIGIN || '').split(',').map(s => s.trim()).filter(Boolean);
const MAX_ROOMS = Number(process.env.MAX_ROOMS) || 500;
const ROOM_TTL = (Number(process.env.ROOM_TTL_H) || 48) * 3600e3;
const MAX_BODY = 256 * 1024;
const INDEX = path.join(__dirname, 'index.html');
const CARD_RE = /^\/cartas\/(p\/)?\d{3}\.webp$/; // imagens das cartas: só estes nomes são servidos

// Caminhos aceitos: rooms/CODE  ou  rooms/CODE/(seats|plays|votes|chat|voice)/ID
const ROOM_RE = /^rooms\/([A-Z0-9]{4})$/;
const SUB_RE = /^rooms\/([A-Z0-9]{4})\/(seats|plays|votes|chat|voice)$/;
const DOC_RE = /^rooms\/([A-Z0-9]{4})\/(seats|plays|votes|chat|voice)\/([A-Za-z0-9_\-.~:@+]{1,150})$/;
const SUBS = ['seats', 'plays', 'votes', 'chat', 'voice'];

/* ---------- armazenamento ---------- */
// rooms[CODE] = { doc: {...}|null, seats:{id:{...}}, plays:{...}, votes:{...}, touched: ms }
let rooms = Object.create(null);
try {
  const raw = JSON.parse(fs.readFileSync(DATA_FILE, 'utf8'));
  for (const [c, r] of Object.entries(raw || {})) if (/^[A-Z0-9]{4}$/.test(c)) {
    rooms[c] = r;
    for (const k of SUBS) r[k] ||= {}; // salas salvas antes de existir o chat
  }
  console.log(`Carreguei ${Object.keys(rooms).length} sala(s) de ${DATA_FILE}`);
} catch (e) { if (e.code !== 'ENOENT') console.error('Não consegui ler', DATA_FILE, e.message); }

let dirty = false, saving = false;
function persist() {
  if (!dirty || saving) return;
  dirty = false; saving = true;
  const tmp = DATA_FILE + '.tmp';
  fs.promises.mkdir(path.dirname(DATA_FILE), { recursive: true })
    .then(() => fs.promises.writeFile(tmp, JSON.stringify(rooms)))
    .then(() => fs.promises.rename(tmp, DATA_FILE))
    .catch(e => { console.error('Falha ao salvar', e.message); dirty = true; })
    .finally(() => { saving = false; });
}
setInterval(persist, 2000).unref();

function cleanup() {
  const now = Date.now();
  for (const [c, r] of Object.entries(rooms)) {
    if (now - (r.touched || 0) > ROOM_TTL && !(watchers.get(c)?.size)) { delete rooms[c]; dirty = true; }
  }
}
setInterval(cleanup, 10 * 60e3).unref();

function roomOf(code, create) {
  let r = rooms[code];
  if (!r && create) {
    if (Object.keys(rooms).length >= MAX_ROOMS) { cleanup(); if (Object.keys(rooms).length >= MAX_ROOMS) return null; }
    r = rooms[code] = { doc: null, seats: {}, plays: {}, votes: {}, chat: {}, voice: {}, touched: Date.now() };
  }
  return r;
}

/* ---------- avisos em tempo real (Server-Sent Events) ---------- */
const watchers = new Map(); // code -> Set<res>
function bundle(code) {
  const r = rooms[code];
  return { room: r ? r.doc : null, ...Object.fromEntries(SUBS.map(k => [k, r ? r[k] : {}])) };
}
function notify(code) {
  const set = watchers.get(code); if (!set) return;
  const msg = `data: ${JSON.stringify(bundle(code))}\n\n`;
  for (const res of set) res.write(msg);
}
setInterval(() => { for (const set of watchers.values()) for (const res of set) res.write(': ping\n\n'); }, 25e3).unref();

/* ---------- HTTP ---------- */
function cors(req, res) {
  const o = req.headers.origin;
  if (o && (ALLOW.includes('*') || ALLOW.includes(o))) {
    res.setHeader('Access-Control-Allow-Origin', o);
    res.setHeader('Vary', 'Origin');
    res.setHeader('Access-Control-Allow-Methods', 'GET,PUT,PATCH,DELETE,OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
  }
}
function send(res, status, obj) {
  res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' });
  res.end(JSON.stringify(obj));
}
function readBody(req) {
  return new Promise((ok, fail) => {
    let size = 0; const parts = [];
    req.on('data', c => { size += c.length; if (size > MAX_BODY) { fail(Object.assign(new Error('grande demais'), { status: 413 })); req.destroy(); } else parts.push(c); });
    req.on('end', () => { try { ok(JSON.parse(Buffer.concat(parts).toString('utf8') || 'null')); } catch (e) { fail(Object.assign(e, { status: 400 })); } });
    req.on('error', fail);
  });
}
const isObj = v => v && typeof v === 'object' && !Array.isArray(v);

async function api(req, res, url) {
  const p = url.searchParams.get('path') || '';

  if (url.pathname === '/api/watch' && req.method === 'GET') {
    const code = url.searchParams.get('room') || '';
    if (!/^[A-Z0-9]{4}$/.test(code)) return send(res, 400, { error: 'invalid_argument' });
    res.writeHead(200, { 'Content-Type': 'text/event-stream', 'Cache-Control': 'no-store', 'Connection': 'keep-alive', 'X-Accel-Buffering': 'no' });
    res.write('retry: 2000\n');
    res.write(`data: ${JSON.stringify(bundle(code))}\n\n`);
    if (!watchers.has(code)) watchers.set(code, new Set());
    watchers.get(code).add(res);
    req.on('close', () => { const s = watchers.get(code); if (s) { s.delete(res); if (!s.size) watchers.delete(code); } });
    return;
  }

  if (url.pathname === '/api/col' && req.method === 'GET') {
    const m = SUB_RE.exec(p); if (!m) return send(res, 400, { error: 'invalid_argument' });
    const r = rooms[m[1]];
    return send(res, 200, { docs: r ? Object.entries(r[m[2]]).map(([id, data]) => ({ id, data })) : [] });
  }

  if (url.pathname !== '/api/doc') return send(res, 404, { error: 'not_found' });
  const mr = ROOM_RE.exec(p), md = DOC_RE.exec(p);
  if (!mr && !md) return send(res, 400, { error: 'invalid_argument' });
  const code = (mr || md)[1];

  if (req.method === 'GET') {
    const r = rooms[code];
    const data = !r ? null : mr ? r.doc : (r[md[2]][md[3]] ?? null);
    return send(res, 200, { exists: data != null, data });
  }
  if (req.method === 'DELETE') {
    const r = rooms[code];
    if (r) {
      if (mr) delete rooms[code]; else delete r[md[2]][md[3]];
      if (r) r.touched = Date.now();
      dirty = true; notify(code);
    }
    return send(res, 200, { ok: true });
  }
  if (req.method === 'PUT' || req.method === 'PATCH') {
    const body = await readBody(req);
    if (!isObj(body)) return send(res, 400, { error: 'invalid_argument' });
    const r = roomOf(code, req.method === 'PUT');
    if (!r) return send(res, req.method === 'PUT' ? 507 : 404, { error: req.method === 'PUT' ? 'quota_exceeded' : 'not_found' });
    if (mr) {
      if (req.method === 'PATCH' && !r.doc) return send(res, 404, { error: 'not_found' });
      r.doc = req.method === 'PATCH' ? { ...r.doc, ...body } : body;
    } else {
      const col = r[md[2]], cur = col[md[3]];
      if (req.method === 'PATCH' && !cur) return send(res, 404, { error: 'not_found' });
      col[md[3]] = req.method === 'PATCH' ? { ...cur, ...body } : body;
    }
    r.touched = Date.now(); dirty = true; notify(code);
    return send(res, 200, { ok: true });
  }
  return send(res, 405, { error: 'method_not_allowed' });
}

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x');
  try {
    if (url.pathname.startsWith('/api/')) {
      cors(req, res);
      if (req.method === 'OPTIONS') { res.writeHead(204); return res.end(); }
      return await api(req, res, url);
    }
    if (req.method === 'GET' && (url.pathname === '/' || url.pathname === '/index.html')) {
      res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-cache' });
      return fs.createReadStream(INDEX).pipe(res);
    }
    if (req.method === 'GET' && CARD_RE.test(url.pathname)) {
      const img = await fs.promises.readFile(path.join(__dirname, url.pathname)).catch(() => null);
      if (!img) return send(res, 404, { error: 'not_found' });
      res.writeHead(200, { 'Content-Type': 'image/webp', 'Content-Length': img.length, 'Cache-Control': 'public, max-age=86400' });
      return res.end(img);
    }
    if (req.method === 'GET' && url.pathname === '/health') return send(res, 200, { ok: true, rooms: Object.keys(rooms).length });
    send(res, 404, { error: 'not_found' });
  } catch (e) {
    if (!res.headersSent) send(res, e.status || 500, { error: e.status === 413 ? 'too_large' : e.status === 400 ? 'invalid_argument' : 'internal' });
    else res.end();
  }
});

server.listen(PORT, () => console.log(`imaginaAI rodando em http://localhost:${PORT}`));
for (const sig of ['SIGINT', 'SIGTERM']) process.on(sig, () => { dirty = true; saving = false; try { fs.mkdirSync(path.dirname(DATA_FILE), { recursive: true }); fs.writeFileSync(DATA_FILE, JSON.stringify(rooms)); } catch (e) {} process.exit(0); });
