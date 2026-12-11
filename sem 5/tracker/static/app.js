/* Semester V PYQ tracker: everything the page does.
   Data and saved progress arrive inlined in the page (see app.py), so the
   first paint needs no requests. Ticks and flags are sent back to
   /api/progress in small batches. */
'use strict';

const ORDER = ['aads', 'se', 'ml', 'dp'];
const EXAMS_BEGIN = '2026-12-04'; // DU academic calendar 2026-27: theory exams begin Fri 4 Dec 2026

// ------------------------------------------------------------ helpers
const ESC = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ESC[c]);
const fmt = (n) => {
  if (n == null) return '–';
  const r = Math.round(n * 100) / 100;
  return String(r);
};
const fmtInt = (n) => String(Math.round(n));
const fmt1 = (n) => (Math.round(n * 10) / 10).toFixed(1).replace(/\.0$/, '');
const plural = (n, one, many) => `${n} ${n === 1 ? one : many}`;
const domId = (id) => id.replace(/[^a-zA-Z0-9-]+/g, '-');
const shortTitle = (t) => t.split(/[:;(]/)[0].trim();
const span = (ys) => (ys[0] === ys[1] ? String(ys[0]) : `${ys[0]}–${ys[1]}`);
// "1 AADS paper + 16 DAA / Algorithms papers" when some papers come from another course
function paperCount(p) {
  const own = p.papers.filter((x) => !x.kind).length;
  const other = p.papers.length - own;
  if (!other) return plural(p.papers.length, 'paper', 'papers');
  return `${plural(own, `${p.short} paper`, `${p.short} papers`)} + ${other} ${p.others || 'older'} ${other === 1 ? 'paper' : 'papers'}`;
}

const store = {
  get(k, d) {
    try {
      const v = localStorage.getItem(k);
      return v == null ? d : JSON.parse(v);
    } catch {
      return d;
    }
  },
  set(k, v) {
    try {
      localStorage.setItem(k, JSON.stringify(v));
    } catch {
      /* private window or blocked storage: preferences just aren't remembered */
    }
  },
};

function startOfToday() {
  const d = new Date();
  d.setHours(0, 0, 0, 0);
  return d;
}
function dayDiff(iso) {
  const d = new Date(iso + 'T00:00:00');
  return Math.round((d - startOfToday()) / 86400000);
}
function relDay(iso) {
  const n = dayDiff(iso);
  if (n === 0) return 'today';
  if (n === 1) return 'tomorrow';
  if (n > 1) return `in ${n} days`;
  if (n === -1) return 'yesterday';
  return `${-n} days ago`;
}
function niceDate(iso, long) {
  const d = new Date(iso + 'T00:00:00');
  return d.toLocaleDateString('en-IN', long
    ? { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }
    : { weekday: 'short', day: 'numeric', month: 'short' });
}

// ------------------------------------------------------------ text: a small Markdown + TeX renderer
// The question texts use a known subset: paragraphs with line breaks, fenced
// code, pipe tables, bullet / numbered lists, **bold**, *italic* and inline
// $math$. Rendering it here keeps the app offline and dependency-free.
const TEX_SYM = {
  le: '≤', leq: '≤', ge: '≥', geq: '≥', ne: '≠', neq: '≠', times: '×', cdot: '·', to: '→', rightarrow: '→',
  Rightarrow: '⇒', leftarrow: '←', leftrightarrow: '↔', infty: '∞', in: '∈', notin: '∉', subset: '⊂', subseteq: '⊆',
  cup: '∪', cap: '∩', emptyset: '∅', forall: '∀', exists: '∃', partial: '∂', nabla: '∇',
  alpha: 'α', beta: 'β', gamma: 'γ', delta: 'δ', epsilon: 'ε', varepsilon: 'ε', eta: 'η', theta: 'θ', lambda: 'λ',
  mu: 'μ', pi: 'π', rho: 'ρ', sigma: 'σ', tau: 'τ', phi: 'φ', omega: 'ω', Gamma: 'Γ', Delta: 'Δ', Theta: 'Θ',
  Lambda: 'Λ', Sigma: 'Σ', Phi: 'Φ', Omega: 'Ω', langle: '⟨', rangle: '⟩', lceil: '⌈', rceil: '⌉', lfloor: '⌊',
  rfloor: '⌋', wedge: '∧', land: '∧', vee: '∨', lor: '∨', neg: '¬', lnot: '¬', sum: '∑', prod: '∏', approx: '≈',
  pm: '±', ldots: '…', dots: '…', cdots: '⋯', mid: '|', vert: '|', prime: '′',
  '{': '{', '}': '}', '%': '%', $: '$', _: '_', '&': '&', '#': '#', ',': ' ', ';': ' ', ':': ' ',
  '!': '', ' ': ' ', '\\': ' ',
};
const TEX_OP = {
  log: 'log', lg: 'lg', ln: 'ln', max: 'max', min: 'min', exp: 'exp', lim: 'lim', sin: 'sin', cos: 'cos',
  tan: 'tan', arg: 'arg', det: 'det', bmod: 'mod', mod: 'mod', gcd: 'gcd',
};
const TEX_TEXT = new Set(['text', 'textrm', 'mathrm', 'textit', 'mathit', 'textbf', 'mathbf', 'operatorname', 'mbox']);

function tex(s) {
  let i = 0;
  const group = () => {
    // called just after "{": return the raw text up to the matching "}"
    let depth = 1;
    const start = i;
    while (i < s.length && depth) {
      if (s[i] === '\\') { i += 2; continue; }
      if (s[i] === '{') depth++;
      else if (s[i] === '}') depth--;
      i++;
    }
    return s.slice(start, depth ? i : i - 1);
  };
  const skip = () => { while (s[i] === ' ') i++; };
  const atom = () => {
    const c = s[i];
    if (c === '{') { i++; return tex(group()); }
    if (c === '\\') {
      i++;
      const m = /^[A-Za-z]+/.exec(s.slice(i));
      const name = m ? m[0] : s[i];
      if (!name) return '\\';
      i += name.length;
      if (TEX_TEXT.has(name)) {
        skip();
        if (s[i] !== '{') return '';
        i++;
        const raw = group();
        return name.endsWith('bf') ? `<b>${esc(raw)}</b>` : `<span class="up">${esc(raw)}</span>`;
      }
      if (name === 'frac') { skip(); const a = atom(); skip(); const b = atom(); return `${a}/${b}`; }
      if (name === 'sqrt') { skip(); return `√(${atom()})`; }
      if (['left', 'right', 'big', 'Big', 'bigg', 'Bigg', 'displaystyle'].includes(name)) return '';
      if (TEX_OP[name]) return `<span class="op">${TEX_OP[name]}</span>`;
      if (name in TEX_SYM) return esc(TEX_SYM[name]);
      return esc('\\' + name);
    }
    if (/[A-Za-z]/.test(c)) {
      const m = /^[A-Za-z]+/.exec(s.slice(i));
      i += m[0].length;
      return `<i>${m[0]}</i>`;
    }
    i++;
    if (c === '-') return '−';
    if (c === "'") return '′';
    return esc(c);
  };
  let out = '';
  while (i < s.length) {
    const c = s[i];
    if (c === '^' || c === '_') {
      i++;
      skip();
      const tag = c === '^' ? 'sup' : 'sub';
      let inner;
      if (s[i] === '{' || s[i] === '\\') inner = atom();
      else {
        const ch = s[i++] ?? '';
        inner = /[A-Za-z]/.test(ch) ? `<i>${ch}</i>` : esc(ch);
      }
      out += `<${tag}>${inner}</${tag}>`;
      continue;
    }
    out += atom();
  }
  return out;
}

function inline(t) {
  const slots = [];
  const keep = (h) => `\u0001${slots.push(h) - 1}\u0002`;
  t = t.replace(/`([^`\n]+)`/g, (_, c) => keep(`<code>${esc(c)}</code>`));
  t = t.replace(/\$([^$\n]+?)\$/g, (_, c) => keep(`<span class="math">${tex(c)}</span>`));
  t = esc(t);
  t = t.replace(/\*\*(?=\S)([\s\S]*?\S)\*\*/g, '<strong>$1</strong>');
  t = t.replace(/(^|[^\w*\\])\*(?=\S)([^*\n]*?\S)\*(?![\w*])/g, '$1<em>$2</em>');
  t = t.replace(/\[(illegible|cut off)\]/g, '<span class="gap">[$1]</span>');
  t = t.replace(/\\([\\`*_{}[\]()#+\-.!|])/g, '$1');
  return t.replace(/\u0001(\d+)\u0002/g, (_, n) => slots[+n]);
}

function splitRow(row) {
  let s = row.trim();
  if (s.startsWith('|')) s = s.slice(1);
  if (s.endsWith('|') && !s.endsWith('\\|')) s = s.slice(0, -1);
  const cells = [];
  let cur = '';
  let math = false;
  let code = false;
  for (let k = 0; k < s.length; k++) {
    const c = s[k];
    if (c === '\\' && s[k + 1] === '|') { cur += '|'; k++; continue; }
    if (c === '`') code = !code;
    else if (c === '$' && !code) math = !math;
    if (c === '|' && !math && !code) { cells.push(cur.trim()); cur = ''; continue; }
    cur += c;
  }
  cells.push(cur.trim());
  return cells;
}

function table(rows) {
  const parsed = rows.map(splitRow);
  const isSep = (r) => r.length > 0 && r.every((c) => /^:?-+:?$/.test(c.replace(/\s+/g, '')));
  let head = null;
  let body = parsed;
  let align = [];
  if (parsed.length > 1 && isSep(parsed[1])) {
    head = parsed[0];
    align = parsed[1].map((c) => {
      const x = c.replace(/\s+/g, '');
      if (x.startsWith(':') && x.endsWith(':')) return 'center';
      return x.endsWith(':') ? 'right' : '';
    });
    body = parsed.slice(2);
  } else if (isSep(parsed[0])) {
    body = parsed.slice(1);
  }
  const cell = (tag, c, k) => `<${tag}${align[k] ? ` style="text-align:${align[k]}"` : ''}>${inline(c)}</${tag}>`;
  return '<div class="tbl"><table>' +
    (head ? `<thead><tr>${head.map((c, k) => cell('th', c, k)).join('')}</tr></thead>` : '') +
    `<tbody>${body.map((r) => `<tr>${r.map((c, k) => cell('td', c, k)).join('')}</tr>`).join('')}</tbody></table></div>`;
}

function listBlock(lines, i, re) {
  const items = [];
  while (i < lines.length) {
    const m = re.exec(lines[i]);
    if (m) { items.push(m[m.length - 1]); i++; continue; }
    if (items.length && /^\s{2,}\S/.test(lines[i])) { items[items.length - 1] += '\n' + lines[i].trim(); i++; continue; }
    break;
  }
  return [items.map((t) => `<li>${t.split('\n').map(inline).join('<br>')}</li>`).join(''), i];
}

function md(src) {
  if (!src || !src.trim()) return '';
  const lines = src.replace(/\r\n?/g, '\n').split('\n');
  let html = '';
  let para = [];
  let i = 0;
  const flush = () => {
    if (para.length) html += `<p>${para.map((l) => inline(l.trim())).join('<br>')}</p>`;
    para = [];
  };
  while (i < lines.length) {
    const line = lines[i];
    if (/^\s*```/.test(line)) {
      flush();
      const buf = [];
      i++;
      while (i < lines.length && !/^\s*```/.test(lines[i])) buf.push(lines[i++]);
      i++;
      html += `<pre><code>${esc(buf.join('\n'))}</code></pre>`;
      continue;
    }
    if (/^\s*\|/.test(line)) {
      flush();
      const rows = [];
      while (i < lines.length && /^\s*\|/.test(lines[i])) rows.push(lines[i++]);
      html += table(rows);
      continue;
    }
    if (/^\s*[-*+]\s+/.test(line)) {
      flush();
      const [lis, next] = listBlock(lines, i, /^\s*[-*+]\s+(.*)$/);
      html += `<ul>${lis}</ul>`;
      i = next;
      continue;
    }
    const om = /^\s*(\d+)[.)]\s+/.exec(line);
    if (om) {
      flush();
      const start = +om[1];
      const [lis, next] = listBlock(lines, i, /^\s*(\d+)[.)]\s+(.*)$/);
      html += `<ol${start !== 1 ? ` start="${start}"` : ''}>${lis}</ol>`;
      i = next;
      continue;
    }
    if (!line.trim()) { flush(); i++; continue; }
    para.push(line);
    i++;
  }
  flush();
  return html;
}

// Node can load this file to test the renderer: node -e "require('./app.js')"
if (typeof module !== 'undefined' && typeof document === 'undefined') {
  module.exports = { md, tex, inline };
} else {
  boot();
}

// ------------------------------------------------------------ app
function boot() {
  const BOOT = JSON.parse(document.getElementById('boot').textContent);
  const SUBJ = BOOT.subjects;
  const PROG = BOOT.progress || {};
  PROG.questions = PROG.questions || {};
  PROG.exams = PROG.exams || {};
  const app = document.getElementById('app');

  const ICON = {
    chev: '<svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>',
    tick: '<svg viewBox="0 0 28 28" aria-hidden="true"><path d="M5.5 15.5l5.5 5.5L23 7.5"/></svg>',
    flag: '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path class="fill" d="M5 4h12.5l-2.6 4.2 2.6 4.3H5z"/><path d="M5 21V3.5"/></svg>',
    search: '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.3-4.3"/></svg>',
    resort: '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4v16M7 20l-3-3M7 20l3-3M17 20V4M17 4l-3 3M17 4l3 3"/></svg>',
    sun: '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg>',
    moon: '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>',
  };

  // ---------------------------------------------------------- data prep
  for (const slug of ORDER) {
    const p = SUBJ[slug];
    p.topicById = new Map(p.topics.map((t) => [t.id, t]));
    p.itemsByTopic = new Map(p.topics.map((t) => [t.id, []]));
    p.itemById = new Map();
    p.unitById = new Map(p.units.map((u) => [u.id, u]));
    p.paperYears = new Set(p.papers.map((x) => x.year));
    p.current = p.papers.filter((x) => x.current);
    p.yearRange = [];
    for (let y = p.years[0]; y <= p.years[1]; y++) p.yearRange.push(y);
    for (const it of p.items) {
      it.weight = it.asks.reduce((s, a) => s + (a.est || 0), 0);
      it.search = [it.stem, it.text, it.figure, it.qtype,
        ...it.asks.map((a) => `${p.papers[a.p].kind} ${p.papers[a.p].year} q${a.label} ${p.papers[a.p].sr} ${a.text || ''}`)]
        .join(' ').toLowerCase();
      p.itemsByTopic.get(it.topic).push(it);
      p.itemById.set(it.id, it);
    }
  }

  const entry = (key) => PROG.questions[key];
  const isDone = (it) => it.asks.some((a) => entry(a.key)?.done);
  const isFlag = (it) => it.asks.some((a) => entry(a.key)?.flag);
  const doneToday = (it, t0) => it.asks.some((a) => {
    const e = entry(a.key);
    return e?.done && e.at && new Date(e.at) >= t0;
  });

  function coverStats(p) {
    const t0 = startOfToday();
    const c = { marks: 0, got: 0, n: 0, done: 0, flag: 0, today: 0 };
    for (const it of p.items) {
      if (p.topicById.get(it.topic).outside) continue;
      c.n++;
      c.marks += it.weight;
      if (isDone(it)) { c.done++; c.got += it.weight; }
      if (isFlag(it)) c.flag++;
      if (doneToday(it, t0)) c.today++;
    }
    c.pct = c.marks ? Math.round((100 * c.got) / c.marks) : 0;
    return c;
  }

  function topicStats(p, t) {
    const items = p.itemsByTopic.get(t.id);
    const s = { items: items.length, marks: 0, asked: 0, done: 0, left: 0, cur: 0, curAsks: [], perYear: new Map() };
    const papers = new Set();
    for (const it of items) {
      s.marks += it.weight;
      s.asked += it.asks.length;
      if (isDone(it)) s.done++;
      else s.left += it.weight;
      for (const a of it.asks) {
        const pp = p.papers[a.p];
        papers.add(a.p);
        const y = s.perYear.get(pp.year) || { n: 0, m: 0 };
        y.n++;
        y.m += a.est || 0;
        s.perYear.set(pp.year, y);
        if (pp.current) { s.cur += a.est || 0; s.curAsks.push(a); }
      }
    }
    s.papers = papers.size;
    s.share = s.items ? s.done / s.items : 0;
    s.payoff = s.items ? s.marks / s.items : 0;
    return s;
  }

  // ---------------------------------------------------------- saving
  const saveEl = document.getElementById('save');
  const pending = { questions: {}, exams: {} };
  let timer = null;
  let inflight = false;
  let savedTimer = null;
  let rev = 0; // bumped on every local change, so a slower fetch can't undo it

  function status(state, msg) {
    clearTimeout(savedTimer);
    saveEl.dataset.state = state;
    saveEl.textContent = msg;
    if (state === 'saved') savedTimer = setTimeout(() => { saveEl.dataset.state = 'idle'; }, 2500);
  }
  function addPending(qs, exams) {
    for (const [k, v] of Object.entries(qs || {})) pending.questions[k] = { ...pending.questions[k], ...v };
    Object.assign(pending.exams, exams || {});
  }
  function hasPending() {
    return Object.keys(pending.questions).length > 0 || Object.keys(pending.exams).length > 0;
  }
  function takePending() {
    const body = { questions: pending.questions, exams: pending.exams };
    pending.questions = {};
    pending.exams = {};
    return body;
  }
  function queue(qs, exams) {
    rev++;
    addPending(qs, exams);
    status('saving', 'Saving…');
    clearTimeout(timer);
    timer = setTimeout(flush, 250);
  }
  async function flush() {
    if (inflight) { timer = setTimeout(flush, 250); return; }
    if (!hasPending()) return;
    const body = takePending();
    inflight = true;
    try {
      const r = await fetch('/api/progress', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
      });
      if (!r.ok) {
        const j = await r.json().catch(() => ({}));
        throw new Error(j.error || `server answered ${r.status}`);
      }
      // the reply is the merged file: it also carries ticks made on other devices
      const j = await r.json().catch(() => null);
      if (j && !hasPending()) adopt(j.progress);
      status(hasPending() ? 'saving' : 'saved', hasPending() ? 'Saving…' : 'Saved');
    } catch (e) {
      // keep the change (newer edits win) and try again shortly
      const later = takePending();
      addPending(body.questions, body.exams);
      addPending(later.questions, later.exams);
      status('error', 'Not saved: is app.py still running? Retrying…');
      timer = setTimeout(flush, 4000);
    } finally {
      inflight = false;
    }
  }
  window.addEventListener('pagehide', () => {
    if (!hasPending()) return;
    const blob = new Blob([JSON.stringify(takePending())], { type: 'application/json' });
    navigator.sendBeacon('/api/progress', blob);
  });

  // ---------------------------------------------------------- sync with other devices
  // A phone and the laptop each hold their own copy of the progress. When this page
  // comes back into view, and every 15 s while it is on screen, fetch the saved file
  // and redraw whatever another device changed. Local edits win: a fetch that began
  // before the latest local change is dropped.
  let repaint = () => {};
  let pulling = false;
  const sig = (q, ex) => JSON.stringify([
    Object.keys(q).sort().map((k) => `${k}:${q[k].done ? 1 : 0}${q[k].flag ? 1 : 0}`),
    Object.keys(ex).sort().map((k) => `${k}:${ex[k]}`),
  ]);
  function adopt(saved) {
    if (!saved || typeof saved !== 'object') return;
    const q = saved.questions || {};
    const ex = saved.exams || {};
    const changed = sig(q, ex) !== sig(PROG.questions, PROG.exams);
    const old = PROG.questions;
    PROG.questions = q;
    PROG.exams = ex;
    if (changed) {
      repaint(old);
      navPct();
    }
  }
  async function pull() {
    if (pulling || inflight || hasPending() || document.hidden) return;
    const a = document.activeElement;
    if (a?.matches('input[type=date]') && a.validity.badInput) return; // a date half typed in
    pulling = true;
    const at = rev;
    try {
      const r = await fetch('/api/progress', { cache: 'no-store' });
      if (r.ok) {
        const saved = await r.json();
        if (at === rev && !inflight && !hasPending()) adopt(saved);
      }
    } catch { /* laptop asleep or out of range: keep what is on screen */ }
    finally { pulling = false; }
  }
  document.addEventListener('visibilitychange', pull);
  window.addEventListener('focus', pull);
  window.addEventListener('pageshow', (e) => { if (e.persisted) pull(); });
  setInterval(pull, 15000);

  function setQuestion(it, field, val) {
    const stamp = new Date().toISOString();
    const ch = {};
    for (const a of it.asks) {
      const e = { ...(PROG.questions[a.key] || {}) };
      e[field] = val;
      if (field === 'done' && val) e.at = stamp;
      if (e.done || e.flag) PROG.questions[a.key] = e;
      else delete PROG.questions[a.key];
      ch[a.key] = { [field]: val };
    }
    queue(ch);
  }

  // ---------------------------------------------------------- chrome: nav + theme
  function navPct() {
    for (const a of document.querySelectorAll('.tab')) {
      const r = a.dataset.r;
      if (r === BOOT.route) a.setAttribute('aria-current', 'page');
      const small = a.querySelector('small');
      if (small && SUBJ[r]) small.textContent = `${coverStats(SUBJ[r]).pct}%`;
    }
  }
  const themeBtn = document.getElementById('theme');
  const effectiveTheme = () => document.documentElement.dataset.theme ||
    (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  function paintThemeBtn() {
    const dark = effectiveTheme() === 'dark';
    themeBtn.innerHTML = dark ? ICON.sun : ICON.moon;
    themeBtn.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
    themeBtn.title = themeBtn.getAttribute('aria-label');
  }
  themeBtn.addEventListener('click', () => {
    const next = effectiveTheme() === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = next;
    try { localStorage.setItem('pyq:theme', next); } catch { /* not remembered */ }
    paintThemeBtn();
  });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', paintThemeBtn);
  paintThemeBtn();
  navPct();

  if (BOOT.route === 'overview') {
    renderOverview();
    repaint = () => {
      const slug = document.activeElement?.dataset.slug;
      renderOverview();
      if (slug) app.querySelector(`input[data-slug="${slug}"]`)?.focus();
    };
  } else {
    renderSubject(BOOT.route);
  }

  // ---------------------------------------------------------- overview (datesheet)
  function renderOverview() {
    document.title = 'Datesheet · Sem V PYQ Tracker';
    const rows = ORDER.map((slug) => ({ slug, p: SUBJ[slug], c: coverStats(SUBJ[slug]), exam: PROG.exams[slug] || '' }));
    rows.sort((a, b) => (a.exam || '9999').localeCompare(b.exam || '9999') || ORDER.indexOf(a.slug) - ORDER.indexOf(b.slug));
    const avg = Math.round(rows.reduce((s, r) => s + r.c.pct, 0) / rows.length);
    const begin = dayDiff(EXAMS_BEGIN);
    const beginRel = begin >= 0 ? ` (${relDay(EXAMS_BEGIN)})` : '';
    const totalPapers = rows.reduce((s, r) => s + r.p.papers.length, 0);
    const totalQs = rows.reduce((s, r) => s + r.p.items.length, 0);

    const rowHTML = (r) => {
      const { slug, p, c, exam } = r;
      const left = p.topics.filter((t) => !t.outside)
        .map((t) => ({ t, s: topicStats(p, t) }))
        .filter((x) => x.s.left > 0)
        .sort((a, b) => b.s.left - a.s.left || a.t.order - b.t.order)
        .slice(0, 3);
      const when = exam
        ? `<span class="rel${dayDiff(exam) <= 2 && dayDiff(exam) >= 0 ? ' soon' : ''}">${esc(relDay(exam))}</span>`
        : '<span class="rel muted">no date yet</span>';
      return `<tr>
        <td class="c-date" data-label="Exam date">
          <input type="date" value="${esc(exam)}" data-slug="${slug}" aria-label="Exam date for ${esc(p.title)}">
          ${when}
        </td>
        <td class="c-paper" data-label="Paper">
          <a class="pname" href="/${slug}">${esc(p.title)}</a>
          <span class="pline">${esc(p.line)} · ${esc(paperCount(p))}, ${span(p.years)}</span>
        </td>
        <td class="c-cover" data-label="Marks covered">
          <span class="mrow"><span class="meter" aria-hidden="true"><i style="width:${c.pct}%"></i></span><b>${c.pct}%</b></span>
        </td>
        <td class="c-num" data-label="Ticked"><b>${c.done}</b><span class="of">/${c.n}</span></td>
        <td class="c-num" data-label="Flagged">${c.flag ? `<b>${c.flag}</b>` : '<span class="muted">0</span>'}</td>
        <td class="c-next" data-label="Most marks left">
          ${left.length ? `<ol class="next">${left.map((x) => `<li><a href="/${slug}#t-${domId(x.t.id)}">${esc(shortTitle(x.t.title))}</a> <span class="muted">${fmtInt(x.s.left)}</span></li>`).join('')}</ol>` : '<span class="muted">Everything ticked</span>'}
        </td>
      </tr>`;
    };

    app.innerHTML = `
      <section class="head">
        <h1>Semester V datesheet</h1>
        <p class="sub">Theory exams begin ${esc(niceDate(EXAMS_BEGIN, true))}${esc(beginRel)}, per the DU academic calendar. Add each paper's date from your datesheet and this list puts the nearest one first.</p>
        <div class="cover">
          <p class="cover-line"><strong class="big">${avg}%</strong> of the marks asked in past papers is covered</p>
          <p class="cover-sub">averaged over your four papers, so each exam counts the same</p>
        </div>
      </section>
      <table class="sheet">
        <thead><tr><th>Exam date</th><th>Paper</th><th>Marks covered</th><th>Ticked</th><th>Flagged</th><th>Most marks left</th></tr></thead>
        <tbody>${rows.map(rowHTML).join('')}</tbody>
      </table>
      <p class="foot">${totalQs} questions from ${totalPapers} question papers, each checked against the scan. Repeats are merged, so a question asked three times is one tick worth three askings of marks. Theory of Computation is left out.</p>`;

    app.querySelectorAll('input[type=date]').forEach((inp) => {
      inp.addEventListener('change', () => {
        const slug = inp.dataset.slug;
        const v = inp.value || null;
        if (v) PROG.exams[slug] = v;
        else delete PROG.exams[slug];
        queue({}, { [slug]: v });
        renderOverview();
        const again = app.querySelector(`input[data-slug="${slug}"]`);
        if (again) again.focus();
      });
    });
  }

  // ---------------------------------------------------------- subject page
  function renderSubject(slug) {
    const p = SUBJ[slug];
    document.title = `${p.short} · Sem V PYQ Tracker`;
    const SORTS = [
      { id: 'marks', label: 'Most rewarding', key: (s) => s.marks,
        help: 'Total marks of every past question on the topic. A repeat counts each time it was asked.' },
      { id: 'asked', label: 'Most asked', key: (s) => s.asked,
        help: 'How many times a question on the topic has been asked, counting every part.' },
      { id: 'papers', label: 'In most papers', key: (s) => s.papers,
        help: `How many of the ${p.papers.length} papers asked at least one question on the topic.` },
      { id: 'payoff', label: 'Best payoff', key: (s) => s.payoff,
        help: 'Marks per question you learn: topics where a few questions keep coming back.' },
      { id: 'current', label: `${p.current[0]?.year ?? 2025} ${p.current.length > 1 ? 'papers' : 'paper'}`, key: (s) => s.cur,
        help: `Marks on the ${p.current.length > 1 ? `${p.current.length} papers` : 'paper'} set on your current syllabus (${p.current.map((x) => 'Sr. ' + x.sr).join(', ')}).` },
      { id: 'left', label: 'Most marks left', key: (s) => s.left, live: true,
        help: 'Marks of the questions you have not ticked yet.' },
      { id: 'least', label: 'Least done', key: (s) => -s.share, live: true,
        help: 'Topics with the smallest share of questions ticked come first.' },
      { id: 'syllabus', label: 'Syllabus order', key: null,
        help: 'Units and topics in the order of the DU syllabus.' },
    ];
    const SHOWS = [['all', 'All'], ['todo', 'To do'], ['flagged', 'Flagged'], ['done', 'Done']];
    const sortById = (id) => SORTS.find((s) => s.id === id) || SORTS[0];

    const saved = store.get(`pyq:ui:${slug}`, {});
    const ui = {
      sort: sortById(saved.sort).id,
      show: SHOWS.some(([k]) => k === saved.show) ? saved.show : 'all',
      open: new Set(Array.isArray(saved.open) ? saved.open : []),
      outside: !!saved.outside,
      q: '',
    };
    const saveUI = () => store.set(`pyq:ui:${slug}`, { sort: ui.sort, show: ui.show, open: [...ui.open], outside: ui.outside });

    const outsideCount = p.items.filter((it) => p.topicById.get(it.topic).outside).length;
    const examHTML = () => {
      const exam = PROG.exams[slug];
      return exam ? `exam ${esc(niceDate(exam))}, ${esc(relDay(exam))}` : '<a href="/">add your exam date</a>';
    };

    app.innerHTML = `
      <section class="head">
        <h1>${esc(p.title)}</h1>
        <p class="sub">${esc(p.line)} · ${esc(paperCount(p))}, ${span(p.years)} · <span id="examtext">${examHTML()}</span></p>
        <p class="meta"><span class="meta-k">Exam pattern</span> ${esc(p.pattern)}</p>
        <p class="meta">${esc(p.note)}</p>
        <details class="papers">
          <summary>${p.papers.length === 1 ? 'The paper' : `The ${p.papers.length} papers`} behind this page</summary>
          <ul>${p.papers.map((x) => `<li><a href="${x.pdf}" target="_blank" rel="noopener">${x.kind ? `<span class="crs">${esc(x.kind)}</span> ` : ''}<b>${x.year}</b>${x.sr ? ` · Sr. ${esc(x.sr)}` : ''}${x.set ? ` (set ${esc(x.set)})` : ''}</a> <span class="muted">${esc(x.name)} · ${esc(x.about)}${x.coverage !== 'full' ? ` · only its questions on the ${esc(p.short)} syllabus` : ''}${x.current ? ' · current paper' : ''}</span></li>`).join('')}</ul>
        </details>
        <div class="cover" id="cover"></div>
      </section>
      <div class="toolbar" id="toolbar">
        <div class="pills" role="group" aria-label="Sort topics">
          <span class="tlabel">Sort</span>
          ${SORTS.map((s) => `<button type="button" class="pill" data-sort="${s.id}" aria-pressed="${s.id === ui.sort}">${esc(s.label)}</button>`).join('')}
        </div>
        <div class="trow">
          <div class="seg" role="group" aria-label="Show questions">
            ${SHOWS.map(([k, l]) => `<button type="button" data-show="${k}" aria-pressed="${k === ui.show}">${l}</button>`).join('')}
          </div>
          <label class="search">${ICON.search}<input type="search" id="q" placeholder="Search questions, years, Q numbers" autocomplete="off" aria-label="Search questions"></label>
          ${outsideCount ? `<label class="chk"><input type="checkbox" id="outside"${ui.outside ? ' checked' : ''}> Outside syllabus (${outsideCount})</label>` : ''}
          <span class="tspace"></span>
          <button type="button" class="ghost" id="resort" hidden>${ICON.resort}Re-sort</button>
          <button type="button" class="ghost" id="expand">Expand all</button>
        </div>
      </div>
      <div class="legend" id="legend"></div>
      <div class="topics" id="topics"></div>
      <p class="foot">Marks in brackets are as printed on the paper. <b>~</b> marks an estimate where one mark was printed for a group of parts. Blue chips are papers set on your current syllabus; every chip opens that page of the PDF.</p>`;

    const coverEl = document.getElementById('cover');
    const topicsEl = document.getElementById('topics');
    const legendEl = document.getElementById('legend');
    const resortBtn = document.getElementById('resort');
    const expandBtn = document.getElementById('expand');

    // ---------------- cover: coverage sentence + unit-split meter
    function renderCover() {
      const c = coverStats(p);
      const units = p.units.map((u) => {
        let m = 0;
        let g = 0;
        for (const it of p.items) {
          const t = p.topicById.get(it.topic);
          if (t.outside || t.unit !== u.id) continue;
          m += it.weight;
          if (isDone(it)) g += it.weight;
        }
        return { u, m, g, pct: m ? Math.round((100 * g) / m) : 0 };
      }).filter((x) => x.m > 0);
      coverEl.innerHTML = `
        <p class="cover-line"><strong class="big">${c.pct}%</strong> of the marks asked in past papers is covered</p>
        <p class="cover-sub">${c.done} of ${c.n} questions ticked · ${plural(c.flag, 'flagged', 'flagged')} to revise · ${c.today} ticked today</p>
        <div class="umeter" role="img" aria-label="${esc('Marks covered by unit: ' + units.map((x) => `Unit ${x.u.id.slice(1)} ${x.pct}%`).join(', '))}">
          ${units.map((x) => `<div class="useg" style="flex-grow:${x.m.toFixed(2)}" title="${esc(`Unit ${x.u.id.slice(1)} · ${x.u.title}: ${x.pct}% of ${fmtInt(x.m)} marks covered`)}">
            <span class="utrack"><i style="width:${x.pct}%"></i></span>
            <span class="ulab">U${x.u.id.slice(1)} <b>${x.pct}%</b> <span class="uname">${esc(x.u.title)}</span></span>
          </div>`).join('')}
        </div>`;
    }

    // ---------------- topics
    function orderedTopics() {
      const st = new Map(p.topics.map((t) => [t.id, topicStats(p, t)]));
      const sort = sortById(ui.sort);
      let main = p.topics.filter((t) => !t.outside);
      const out = ui.outside ? p.topics.filter((t) => t.outside) : [];
      if (sort.key) {
        const asked = main.filter((t) => st.get(t.id).items > 0);
        const empty = main.filter((t) => st.get(t.id).items === 0);
        asked.sort((a, b) => {
          const sa = st.get(a.id);
          const sb = st.get(b.id);
          return sort.key(sb) - sort.key(sa) || sb.marks - sa.marks || a.order - b.order;
        });
        main = [...asked, ...empty];
      }
      return { list: [...main, ...out], st };
    }

    function visibleItems(t, terms) {
      let items = p.itemsByTopic.get(t.id);
      if (ui.show === 'todo') items = items.filter((it) => !isDone(it));
      else if (ui.show === 'flagged') items = items.filter(isFlag);
      else if (ui.show === 'done') items = items.filter(isDone);
      if (terms.length) items = items.filter((it) => terms.every((w) => it.search.includes(w)));
      return items;
    }

    function yearsHTML(s) {
      const cells = p.yearRange.map((y) => {
        const v = s.perYear.get(y);
        if (v) return `<i class="y-on" title="${y}: asked ${v.n}× (${fmt(v.m)} marks)"></i>`;
        if (p.paperYears.has(y)) return `<i class="y-off" title="${y}: not asked"></i>`;
        return `<i class="y-na" title="${y}: no paper in the set"></i>`;
      }).join('');
      const ys = [...s.perYear.keys()].sort();
      return `<span class="years" role="img" aria-label="${esc(ys.length ? 'Asked in ' + ys.join(', ') : 'Never asked')}">${cells}</span>`;
    }

    function statsHTML(t, s) {
      const parts = [];
      if (t.outside) parts.push('<span class="out">Outside current syllabus</span>');
      else if (ui.sort !== 'syllabus') parts.push(`<span>Unit ${t.unit.slice(1)}</span>`);
      parts.push(`<span data-k="marks"><b>${fmtInt(s.marks)}</b> marks</span>`);
      parts.push(`<span data-k="asked">asked <b>${s.asked}</b>×</span>`);
      parts.push(`<span data-k="papers">in <b>${s.papers}</b>/${p.papers.length} papers</span>`);
      if (ui.sort === 'payoff') parts.push(`<span data-k="payoff"><b>${fmt1(s.payoff)}</b> marks per question</span>`);
      if (ui.sort === 'left') parts.push(`<span data-k="left"><b>${fmtInt(s.left)}</b> marks left</span>`);
      if (s.curAsks.length) {
        const multi = p.current.length > 1;
        const labels = s.curAsks.map((a) => (multi ? `${p.papers[a.p].sr} ` : '') + 'Q' + a.label.replace('-OR', ' (OR)'));
        parts.push(`<span data-k="cur">${p.current[0].year}: <b>${esc(labels.join(', '))}</b></span>`);
      } else if (ui.sort === 'current' && !t.outside) {
        parts.push(`<span data-k="cur">not on the ${p.current[0]?.year ?? 2025} ${p.current.length > 1 ? 'papers' : 'paper'}</span>`);
      }
      return parts.join('<span class="sep" aria-hidden="true">·</span>');
    }

    const progHTML = (s) => {
      const pct = s.items ? Math.round((100 * s.done) / s.items) : 0;
      return `<span class="bar" aria-hidden="true"><i style="width:${pct}%"></i></span><span class="frac" data-k="done"><b>${s.done}</b>/${s.items}</span>`;
    };

    function marksText(it) {
      const vals = it.asks.map((a) => (a.marks != null ? a.marks : a.est));
      const approx = it.asks.every((a) => a.marks == null);
      const lo = Math.min(...vals);
      const hi = Math.max(...vals);
      return `(${approx ? '~' : ''}${lo === hi ? fmt(lo) : `${fmt(lo)}–${fmt(hi)}`})`;
    }

    function askChip(a) {
      const pp = p.papers[a.p];
      const m = a.marks != null ? fmt(a.marks) : `~${fmt(a.est)}`;
      const label = 'Q' + a.label.replace('-OR', ' (OR)');
      const tip = [pp.name, pp.about, pp.sr ? `Sr. No. ${pp.sr}${pp.set ? ` · set ${pp.set}` : ''}` : '',
        a.section ? `Section ${a.section}` : '', a.choice, `opens PDF page ${a.page}`].filter(Boolean).join(' · ');
      return `<a class="ask${pp.current ? ' cur' : ''}" href="${pp.pdf}#page=${a.page}" target="_blank" rel="noopener" title="${esc(tip)}">${pp.kind ? `<span class="crs">${esc(pp.kind)}</span>` : ''}<b>${pp.year}</b>${pp.sr ? `<span class="sr">${esc(pp.sr)}</span>` : ''}<span>${esc(label)}</span><span class="am">(${m})</span></a>`;
    }

    function stemHTML(stem) {
      if (!stem || !stem.trim()) return '';
      if (stem.length <= 260) return `<div class="stem md">${md(stem)}</div>`;
      const lead = stem.replace(/\s+/g, ' ').replace(/[|*`$]/g, '').slice(0, 120).trim();
      return `<details class="stem long"><summary><span class="lead">${esc(lead)}…</span><span class="open-lab">Show the full setup</span><span class="close-lab">Hide the setup</span></summary><div class="md">${md(stem)}</div></details>`;
    }

    function figHTML(figure, images, label) {
      let h = '';
      if (figure && figure.trim()) {
        h += `<details class="fig"><summary>Figure, described in words</summary><div class="md">${md(figure)}</div></details>`;
      }
      if (images && images.length) {
        h += `<div class="imgs">${images.map((src) => `<a href="${src}" target="_blank" rel="noopener"><img src="${src}" alt="Figure for ${esc(label)}"></a>`).join('')}</div>`;
      }
      return h;
    }

    function moreHTML(it) {
      const notes = it.asks.filter((a) => a.notes);
      const alts = it.asks.filter((a) => a.text);
      if (!notes.length && !alts.length) return ['', ''];
      const lab = [alts.length ? plural(alts.length, 'other wording', 'other wordings') : '', notes.length ? 'notes' : '']
        .filter(Boolean).join(' · ');
      const who = (a) => `${p.papers[a.p].year}${p.papers[a.p].sr ? ' · Sr. ' + p.papers[a.p].sr : ''} · Q${a.label}`;
      const body = (notes.length ? `<ul class="notes">${notes.map((a) => `<li><b>${esc(who(a))}</b> ${esc(a.notes.join(' '))}</li>`).join('')}</ul>` : '') +
        alts.map((a) => `<div class="alt"><p class="alt-h">As worded in ${esc(who(a))}</p>${stemHTML(a.stem)}<div class="md">${md(a.text)}</div>${figHTML(a.figure, a.images, 'Q' + a.label)}</div>`).join('');
      return [`<button type="button" class="morebtn" aria-expanded="false">${esc(lab)}</button>`, `<div class="more" hidden>${body}</div>`];
    }

    function itemHTML(it) {
      const d = isDone(it);
      const f = isFlag(it);
      const [moreBtn, moreBox] = moreHTML(it);
      const name = (it.text || it.stem).replace(/\s+/g, ' ').replace(/[|*`$]/g, '').slice(0, 70);
      return `<li class="q${d ? ' done' : ''}${f ? ' flagged' : ''}" data-item="${esc(it.id)}">
        <div class="qmargin">
          <label class="tick"><input type="checkbox"${d ? ' checked' : ''} aria-label="${esc('Done: ' + name)}">${ICON.tick}</label>
          <span class="mflag" title="Flagged to revise">${ICON.flag}</span>
        </div>
        <div class="qmain">
          ${stemHTML(it.stem)}
          <div class="qtext md">${md(it.text)}</div>
          ${figHTML(it.figure, it.images, 'Q' + it.asks[0].label)}
          <div class="asks">${it.asks.map(askChip).join('')}</div>
          <div class="qtools">
            <button type="button" class="flagbtn" aria-pressed="${f}">${ICON.flag}<span>Revise</span></button>
            <span class="qtype">${esc(it.qtype)}${it.related ? ' · related to the syllabus topic' : ''}</span>
            ${moreBtn}
          </div>
          ${moreBox}
        </div>
        <div class="qmarks"><span class="m">${marksText(it)}</span>${it.asks.length > 1 ? `<span class="x">asked ${it.asks.length}×</span>` : ''}</div>
      </li>`;
    }

    const itemsHTML = (vis) => (vis.length
      ? `<ol class="qs">${vis.map(itemHTML).join('')}</ol>`
      : '<p class="none">No questions here with this filter.</p>');

    const terms = () => ui.q.toLowerCase().split(/\s+/).filter(Boolean);

    function topicHTML(t, s, rank, vis, searching) {
      const open = searching || ui.open.has(t.id);
      const id = domId(t.id);
      return `<section class="topic${t.outside ? ' outside' : ''}${s.items && s.done === s.items ? ' complete' : ''}" id="t-${id}" data-topic="${esc(t.id)}">
        <h2 class="th"><button type="button" class="tbtn" aria-expanded="${open}" aria-controls="b-${id}">
          <span class="rank">${rank || ''}</span>
          <span class="tmain"><span class="ttitle">${esc(t.title)}</span><span class="tstats">${statsHTML(t, s)}</span></span>
          <span class="tside">${yearsHTML(s)}<span class="tprog">${progHTML(s)}</span></span>
          ${ICON.chev}
        </button></h2>
        <div class="tbody" id="b-${id}"${open ? '' : ' hidden'}>${open ? itemsHTML(vis) : ''}</div>
      </section>`;
    }

    function emptyTopicHTML(t) {
      return `<section class="topic empty" id="t-${domId(t.id)}" data-topic="${esc(t.id)}">
        <div class="th"><span class="rank"></span><span class="tmain"><span class="ttitle">${esc(t.title)}</span><span class="tstats">${ui.sort !== 'syllabus' ? `Unit ${t.unit.slice(1)} · ` : ''}not asked in any paper yet, still on the syllabus</span></span></div>
      </section>`;
    }

    function renderTopics() {
      const sort = sortById(ui.sort);
      const tms = terms();
      const filtering = ui.show !== 'all' || tms.length > 0;
      const { list, st } = orderedTopics();
      const rankOf = new Map();
      if (sort.key) {
        let r = 0;
        for (const t of list) if (!t.outside && st.get(t.id).items) rankOf.set(t.id, ++r);
      }
      const html = [];
      let shown = 0;
      let lastUnit = null;
      for (const t of list) {
        const s = st.get(t.id);
        if (!s.items) {
          if (filtering) continue;
        } else if (filtering && !visibleItems(t, tms).length) continue;
        if (!sort.key && !t.outside && t.unit !== lastUnit) {
          const u = p.unitById.get(t.unit);
          html.push(`<h3 class="unit-h"><span>Unit ${t.unit.slice(1)}</span> ${esc(u ? u.title : '')}</h3>`);
          lastUnit = t.unit;
        }
        if (t.outside && lastUnit !== 'X') {
          html.push('<h3 class="unit-h"><span>Outside</span> the current syllabus, from older papers</h3>');
          lastUnit = 'X';
        }
        html.push(s.items ? topicHTML(t, s, rankOf.get(t.id), visibleItems(t, tms), tms.length > 0) : emptyTopicHTML(t));
        shown++;
      }
      topicsEl.dataset.sort = ui.sort;
      topicsEl.innerHTML = shown ? html.join('') : `<p class="none big-none">Nothing matches${tms.length ? ` “${esc(ui.q)}”` : ''} with the ${esc(SHOWS.find(([k]) => k === ui.show)[1])} filter.</p>`;
      const total = list.filter((t) => !t.outside).length;
      const yr = `<span class="ylegend"><span class="years" aria-hidden="true"><i class="y-on"></i><i class="y-off"></i><i class="y-na"></i></span> each mark is a year, ${p.years[0]} to ${p.years[1]}: asked, not asked, no paper that year</span>`;
      legendEl.innerHTML = `<span>${esc(sort.help)}${filtering ? ` Showing ${shown} of ${total} topics.` : ''}</span>${yr}`;
      resortBtn.hidden = true;
      paintExpand();
    }

    function patchTopic(tid) {
      const sec = topicsEl.querySelector(`.topic[data-topic="${CSS.escape(tid)}"]`);
      if (!sec) return;
      const t = p.topicById.get(tid);
      const s = topicStats(p, t);
      sec.querySelector('.tstats').innerHTML = statsHTML(t, s);
      sec.querySelector('.tprog').innerHTML = progHTML(s);
      sec.classList.toggle('complete', s.items > 0 && s.done === s.items);
    }

    function paintExpand() {
      const secs = [...topicsEl.querySelectorAll('.tbtn')];
      const anyClosed = secs.some((b) => b.getAttribute('aria-expanded') !== 'true');
      expandBtn.textContent = anyClosed ? 'Expand all' : 'Collapse all';
      expandBtn.hidden = secs.length === 0;
    }

    function markStale() {
      if (sortById(ui.sort).live || ui.show !== 'all') resortBtn.hidden = false;
    }

    function openTopic(sec, open) {
      const t = p.topicById.get(sec.dataset.topic);
      const btn = sec.querySelector('.tbtn');
      const body = sec.querySelector('.tbody');
      if (!btn) return;
      btn.setAttribute('aria-expanded', String(open));
      body.hidden = !open;
      if (open) {
        if (!body.firstElementChild) body.innerHTML = itemsHTML(visibleItems(t, terms()));
        ui.open.add(t.id);
      } else {
        ui.open.delete(t.id);
      }
    }

    // ---------------- events
    topicsEl.addEventListener('click', (e) => {
      const tb = e.target.closest('.tbtn');
      if (tb) {
        const sec = tb.closest('.topic');
        openTopic(sec, tb.getAttribute('aria-expanded') !== 'true');
        saveUI();
        paintExpand();
        return;
      }
      const fb = e.target.closest('.flagbtn');
      if (fb) {
        const li = fb.closest('.q');
        const it = p.itemById.get(li.dataset.item);
        const val = fb.getAttribute('aria-pressed') !== 'true';
        setQuestion(it, 'flag', val);
        fb.setAttribute('aria-pressed', String(val));
        li.classList.toggle('flagged', val);
        renderCover();
        if (ui.show === 'flagged') markStale();
        return;
      }
      const mb = e.target.closest('.morebtn');
      if (mb) {
        const box = mb.closest('.qmain').querySelector('.more');
        const open = mb.getAttribute('aria-expanded') !== 'true';
        mb.setAttribute('aria-expanded', String(open));
        box.hidden = !open;
      }
    });
    topicsEl.addEventListener('change', (e) => {
      if (!e.target.matches('.tick input')) return;
      const li = e.target.closest('.q');
      const it = p.itemById.get(li.dataset.item);
      const val = e.target.checked;
      setQuestion(it, 'done', val);
      li.classList.toggle('done', val);
      patchTopic(it.topic);
      renderCover();
      navPct();
      markStale();
    });

    const toolbar = document.getElementById('toolbar');
    toolbar.addEventListener('click', (e) => {
      const pill = e.target.closest('.pill');
      if (pill) {
        ui.sort = pill.dataset.sort;
        toolbar.querySelectorAll('.pill').forEach((b) => b.setAttribute('aria-pressed', String(b === pill)));
        saveUI();
        renderTopics();
        return;
      }
      const sh = e.target.closest('[data-show]');
      if (sh) {
        ui.show = sh.dataset.show;
        toolbar.querySelectorAll('[data-show]').forEach((b) => b.setAttribute('aria-pressed', String(b === sh)));
        saveUI();
        renderTopics();
      }
    });
    resortBtn.addEventListener('click', () => renderTopics());
    expandBtn.addEventListener('click', () => {
      const secs = [...topicsEl.querySelectorAll('.topic')].filter((s) => s.querySelector('.tbtn'));
      const anyClosed = secs.some((s) => s.querySelector('.tbtn').getAttribute('aria-expanded') !== 'true');
      secs.forEach((s) => openTopic(s, anyClosed));
      saveUI();
      paintExpand();
    });
    const outsideBox = document.getElementById('outside');
    if (outsideBox) {
      outsideBox.addEventListener('change', () => {
        ui.outside = outsideBox.checked;
        saveUI();
        renderTopics();
      });
    }
    let qTimer = null;
    document.getElementById('q').addEventListener('input', (e) => {
      clearTimeout(qTimer);
      qTimer = setTimeout(() => {
        ui.q = e.target.value.trim();
        renderTopics();
      }, 140);
    });

    // another device saved: redraw only the questions it changed, in place. A live
    // sort or filter gets the Re-sort button, the same as after a tick here.
    repaint = (old) => {
      document.getElementById('examtext').innerHTML = examHTML();
      const was = (it, f) => it.asks.some((a) => old[a.key]?.[f]);
      const changed = p.items.filter((it) => was(it, 'done') !== isDone(it) || was(it, 'flag') !== isFlag(it));
      if (!changed.length) return;
      for (const it of changed) {
        const li = topicsEl.querySelector(`.q[data-item="${CSS.escape(it.id)}"]`);
        if (!li) continue; // its topic is closed and draws fresh when opened
        const d = isDone(it);
        const f = isFlag(it);
        li.classList.toggle('done', d);
        li.classList.toggle('flagged', f);
        li.querySelector('.tick input').checked = d;
        li.querySelector('.flagbtn').setAttribute('aria-pressed', String(f));
      }
      for (const tid of new Set(changed.map((it) => it.topic))) patchTopic(tid);
      renderCover();
      markStale();
    };

    renderCover();
    renderTopics();

    // deep link from the datesheet: /se#t-se-u6-whitebox
    const hash = decodeURIComponent(location.hash.slice(1));
    if (hash) {
      const sec = document.getElementById(hash);
      if (sec && sec.querySelector('.tbtn')) {
        openTopic(sec, true);
        saveUI();
        paintExpand();
        sec.scrollIntoView({ block: 'start' });
      }
    }
  }
}
