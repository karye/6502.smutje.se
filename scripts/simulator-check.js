#!/usr/bin/env node
// simulator-check.js — extraherar simulatorns SVG per steg och kör layout- och snapshot-kontroller.
//
// Användning (från repots rot):
//   node scripts/simulator-check.js --verify          # snapshots + layout mot tests/ (CI)
//   node scripts/simulator-check.js --dump /tmp/snap  # skriv <steg>.svg för visuell diff
//   node scripts/simulator-check.js --update-baseline # uppdatera hash- och layoutbaslinjer
//   node scripts/simulator-check.js --layout          # skriv layoutrapport till stdout
//
// Inga externa beroenden: simulatorns skript körs i en sandbox med minimal DOM-stubb.

'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const crypto = require('crypto');

const ROOT = path.resolve(__dirname, '..');
const SIM_HTML = path.join(ROOT, 'docs', 'assets', 'simulator', 'simulator.html');
const HASH_FILE = path.join(ROOT, 'tests', 'simulator-svg-hashes.json');
const BASELINE_FILE = path.join(ROOT, 'tests', 'simulator-layout-baseline.json');
const STEP_KEYS = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10a', '10b', '11', '12', '13'];

function makeClassList() {
  const set = new Set();
  return {
    add: (...c) => c.forEach(x => set.add(x)),
    remove: (...c) => c.forEach(x => set.delete(x)),
    toggle: (c, force) => {
      if (force === undefined) set.has(c) ? set.delete(c) : set.add(c);
      else if (force) set.add(c); else set.delete(c);
    },
    contains: c => set.has(c)
  };
}

function makeElement(id) {
  const el = {
    id, style: {}, dataset: {}, classList: makeClassList(), innerHTML: '', textContent: '', value: '',
    checked: true, className: '', children: [], scrollTop: 0, scrollLeft: 0,
    addEventListener() {}, removeEventListener() {}, setAttribute() {}, getAttribute() { return null; },
    querySelectorAll() { return []; }, querySelector() { return null; }, closest() { return null; },
    appendChild() {}, removeChild() {}, remove() {}, focus() {}, select() {},
    getBoundingClientRect() { return { left: 0, top: 0, width: 1000, height: 700 }; },
    setPointerCapture() {}, releasePointerCapture() {},
    parentElement: { getBoundingClientRect() { return { left: 0, top: 0, width: 1000, height: 700 }; } }
  };
  return el;
}

function extractSvgs() {
  const html = fs.readFileSync(SIM_HTML, 'utf8');
  const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
  const code = scripts[scripts.length - 1];
  const els = new Map();
  let domReady = [];
  const doc = {
    documentElement: makeElement('html'),
    body: makeElement('body'),
    head: makeElement('head'),
    getElementById(id) { if (!els.has(id)) els.set(id, makeElement(id)); return els.get(id); },
    querySelectorAll() { return []; }, querySelector() { return null; },
    createElement(tag) { return makeElement('new-' + tag); },
    addEventListener(ev, cb) { if (ev === 'DOMContentLoaded') domReady.push(cb); },
    removeEventListener() {}
  };
  doc.documentElement.classList.add('dark');
  const sandbox = {
    console, URLSearchParams, URL: { createObjectURL: () => '', revokeObjectURL: () => {} },
    Blob: function () {}, Image: function () {}, navigator: {},
    requestAnimationFrame: () => 0, cancelAnimationFrame() {},
    setTimeout: () => 0, clearTimeout() {}, setInterval: () => 0, clearInterval() {},
    document: doc,
    window: {
      document: doc, devicePixelRatio: 1,
      matchMedia: () => ({ matches: false, addEventListener() {}, addListener() {} }),
      location: { search: '' }, addEventListener() {}
    },
    localStorage: { getItem() { return null; }, setItem() {} }
  };
  sandbox.window.localStorage = sandbox.localStorage;
  sandbox.globalThis = sandbox;
  vm.createContext(sandbox);
  const metaPath = path.join(ROOT, 'docs', 'assets', 'simulator', 'steps-meta.js');
  if (fs.existsSync(metaPath)) {
    vm.runInContext(fs.readFileSync(metaPath, 'utf8'), sandbox, { filename: 'steps-meta.js' });
  }
  vm.runInContext(code, sandbox, { timeout: 20000 });
  let initError = null;
  try { domReady.forEach(cb => cb()); } catch (e) { initError = e; }
  let keys = [];
  try {
    keys = vm.runInContext('Object.keys(STEP_META || {})', sandbox);
  } catch (e) {}
  if (!keys.length) {
    // fallback till gamla simulatorns fasta nycklar
    keys = STEP_KEYS.slice();
  }
  const out = {};
  for (const key of keys) {
    try {
      const arg = /^\d+$/.test(key) ? Number(key) : JSON.stringify(key);
      vm.runInContext('selectStep(' + arg + ')', sandbox);
      const svg = (els.get('board-mount') && els.get('board-mount').innerHTML) || '';
      if (svg) out[key] = svg;
    } catch (e) {
      if (!initError) initError = e;
    }
  }
  if (initError && !Object.keys(out).length) throw initError;
  return out;
}

// ---------- SVG-tolkning ----------

function parseNumList(str) {
  return (str.match(/-?\d+(?:\.\d+)?/g) || []).map(Number);
}

function flattenPath(d, steps = 8) {
  const tokens = d.match(/[MLQCZmlqcz]|-?\d+(?:\.\d+)?/g) || [];
  const pts = [];
  let i = 0, cmd = '', cur = [0, 0];
  const push = (x, y) => { pts.push([x, y]); cur = [x, y]; };
  while (i < tokens.length) {
    if (/[A-Za-z]/.test(tokens[i])) cmd = tokens[i++];
    if (cmd === 'M' || cmd === 'L') {
      const x = +tokens[i++], y = +tokens[i++];
      if (pts.length && cmd === 'L') {
        for (let k = 1; k <= steps; k++) {
          // raka segment behöver bara slutpunkten
        }
      }
      push(x, y);
    } else if (cmd === 'Q') {
      const cx = +tokens[i++], cy = +tokens[i++], x = +tokens[i++], y = +tokens[i++];
      const [x0, y0] = cur;
      for (let k = 1; k <= steps; k++) {
        const t = k / steps, mt = 1 - t;
        pts.push([mt * mt * x0 + 2 * mt * t * cx + t * t * x, mt * mt * y0 + 2 * mt * t * cy + t * t * y]);
      }
      cur = [x, y];
    } else if (cmd === 'C') {
      const c1x = +tokens[i++], c1y = +tokens[i++], c2x = +tokens[i++], c2y = +tokens[i++], x = +tokens[i++], y = +tokens[i++];
      const [x0, y0] = cur;
      for (let k = 1; k <= steps; k++) {
        const t = k / steps, mt = 1 - t;
        pts.push([
          mt * mt * mt * x0 + 3 * mt * mt * t * c1x + 3 * mt * t * t * c2x + t * t * t * x,
          mt * mt * mt * y0 + 3 * mt * mt * t * c1y + 3 * mt * t * t * c2y + t * t * t * y
        ]);
      }
      cur = [x, y];
    } else if (cmd && /[A-Za-z]/.test(cmd)) {
      // okänd kommando – hoppa över ett tal om möjligt
      if (i < tokens.length && !/[A-Za-z]/.test(tokens[i])) i++;
    } else {
      break;
    }
  }
  return pts;
}

function groupChunks(svg) {
  const starts = [...svg.matchAll(/<g class="net-item"/g)].map(m => m.index);
  return starts.map((start, idx) => {
    const end = idx + 1 < starts.length ? starts[idx + 1] : svg.length;
    const chunk = svg.slice(start, end);
    const attrs = (chunk.match(/^<g class="net-item"([^>]*)>/) || ['', ''])[1];
    const attr = name => {
      const m = attrs.match(new RegExp(`data-${name}="([^"]*)"`));
      return m ? m[1].replace(/&quot;/g, '"').replace(/&amp;/g, '&').replace(/&#39;/g, "'") : '';
    };
    return { chunk, attrs, net: attr('net'), title: attr('title'), desc: attr('desc'), step: attr('step') };
  });
}

function parseRect(attrs) {
  const get = n => +(attrs.match(new RegExp(`${n}="(-?[\\d.]+)"`)) || [0, 0])[1];
  return { x: get('x'), y: get('y'), w: get('width'), h: get('height'), fill: (attrs.match(/fill="([^"]*)"/) || [])[1] || '' };
}

function componentBodies(svg) {
  const bodies = [];
  for (const g of groupChunks(svg)) {
    // DIP-kretsar
    if (g.net.startsWith('IC_')) {
      const rects = [...g.chunk.matchAll(/<rect ([^>]*)>/g)].map(m => parseRect(m[1]));
      const body = rects.find(r => r.fill.includes('dipEpoxyGrad'));
      if (body) { bodies.push({ name: g.title.split(' (')[0], net: g.net, x1: body.x, y1: body.y, x2: body.x + body.w, y2: body.y + body.h }); continue; }
      // Kristalloscillatorn har en rect utan fill=dipEpoxyGrad
      const can = rects.find(r => r.w > 40 && r.h > 20);
      if (can) { bodies.push({ name: 'Oscillator', net: g.net, x1: can.x, y1: can.y, x2: can.x + can.w, y2: can.y + can.h }); }
      continue;
    }
    if (g.net === 'LCD_MOD') {
      const rects = [...g.chunk.matchAll(/<rect ([^>]*)>/g)].map(m => parseRect(m[1]));
      const rect = rects.sort((a, b) => b.w * b.h - a.w * a.h)[0];
      if (rect) bodies.push({ name: 'LCD', net: g.net, x1: rect.x, y1: rect.y, x2: rect.x + rect.w, y2: rect.y + rect.h });
      continue;
    }
    const title = g.title;
    if (/^D1: Röd/.test(title)) {
      const c = g.chunk.match(/<circle cx="(-?[\d.]+)" cy="(-?[\d.]+)" r="(-?[\d.]+)"[^>]*fill="url\(#ledGlow|><circle cx="(-?[\d.]+)" cy="(-?[\d.]+)" r="(-?[\d.]+)"/);
      const circle = g.chunk.match(/<circle cx="(-?[\d.]+)" cy="(-?[\d.]+)" r="(6\.\d+)"/) || null;
      if (circle) {
        const cx = +circle[1], cy = +circle[2], r = +circle[3];
        bodies.push({ name: 'LED D1', net: g.net, x1: cx - r, y1: cy - r, x2: cx + r, y2: cy + r });
      }
      continue;
    }
    if (/Trimpotentiometer|klickbar live/.test(title)) {
      const rects = [...g.chunk.matchAll(/<rect ([^>]*)>/g)].map(m => parseRect(m[1]));
      const rect = rects.find(r => r.w > 8 && r.h > 8);
      if (rect) bodies.push({ name: title.split(/[:(]/)[0].trim().slice(0, 18), net: g.net, x1: rect.x, y1: rect.y, x2: rect.x + rect.w, y2: rect.y + rect.h });
      continue;
    }
    // Motstånd med transform translate/rotate
    if (/^R\d+ \(/.test(title)) {
      const tm = g.chunk.match(/<g transform="translate\(([-\d.]+), ([-\d.]+)\) rotate\(([-\d.]+)\)">\s*<rect x="([-\d.]+)" y="([-\d.]+)" width="([-\d.]+)" height="([-\d.]+)"/);
      if (tm) {
        const [, cx, cy, ang, rx, ry, rw, rh] = tm.map(Number);
        let x1, y1, x2, y2;
        if (Math.abs(ang % 180) < 1) { // horisontellt
          x1 = cx + rx; x2 = cx + rx + rw; y1 = cy + ry; y2 = cy + ry + rh;
        } else {
          // roterat 90 grader: lokal bredd blir vertikal
          x1 = cx + ry; x2 = cx + ry + rh; y1 = cy - (rx + rw); y2 = cy - rx;
        }
        bodies.push({ name: title.split(' ')[0] + ' ' + (title.match(/\(([^)]+)\)/) || ['', ''])[1], net: g.net, x1, y1, x2, y2 });
      }
    }
  }
  return bodies;
}

function parseWires(svg) {
  const wires = [];
  for (const g of groupChunks(svg)) {
    if (g.net.startsWith('IC_') || g.net === 'LCD_MOD') continue;
    const pm = g.chunk.match(/<path d="(M [^"]+)"/);
    if (!pm) continue;
    wires.push({ net: g.net, title: g.title, desc: g.desc, step: g.step, points: flattenPath(pm[1]) });
  }
  return wires;
}

function segRect(x1, y1, x2, y2, b) {
  // Liang–Barsky
  let t0 = 0, t1 = 1;
  const dx = x2 - x1, dy = y2 - y1;
  const p = [-dx, dx, -dy, dy];
  const q = [x1 - b.x1, b.x2 - x1, y1 - b.y1, b.y2 - y1];
  for (let i = 0; i < 4; i++) {
    if (p[i] === 0) { if (q[i] < 0) return false; }
    else {
      const r = q[i] / p[i];
      if (p[i] < 0) { if (r > t1) return false; if (r > t0) t0 = r; }
      else { if (r < t0) return false; if (r < t1) t1 = r; }
    }
  }
  return t0 < t1;
}

function wireCrosses(x1, y1, x2, y2, b, margin = 0.6) {
  return segRect(x1, y1, x2, y2, { x1: b.x1 - margin, y1: b.y1 - margin, x2: b.x2 + margin, y2: b.y2 + margin });
}

function layoutReport(svgs) {
  const steps = {};
  const crossings = [];
  const keys = Object.keys(svgs);
  for (const key of keys) {
    const svg = svgs[key];
    const bodies = componentBodies(svg);
    const wires = parseWires(svg);
    const wireHits = [];
    for (const w of wires) {
      const hits = new Set();
      for (let i = 0; i < w.points.length - 1; i++) {
        const [x1, y1] = w.points[i], [x2, y2] = w.points[i + 1];
        if (Math.hypot(x2 - x1, y2 - y1) < 0.3) continue;
        for (const b of bodies) {
          if (wireCrosses(x1, y1, x2, y2, b)) hits.add(b.name);
        }
      }
      if (hits.size) {
        for (const obstacle of hits) wireHits.push({ net: w.net, title: w.title, obstacle });
      }
    }
    // Delade lodräta kanaler (kablar som ligger ovanpå varandra)
    const verticals = [];
    for (const w of wires) {
      for (let i = 0; i < w.points.length - 1; i++) {
        const [x1, y1] = w.points[i], [x2, y2] = w.points[i + 1];
        if (Math.abs(x1 - x2) < 0.05 && Math.abs(y1 - y2) > 12) {
          verticals.push({ x: x1, y1: Math.min(y1, y2), y2: Math.max(y1, y2), net: w.net, title: w.title });
        }
      }
    }
    let sharedPairs = 0;
    for (let i = 0; i < verticals.length; i++) {
      for (let j = i + 1; j < verticals.length; j++) {
        const a = verticals[i], b = verticals[j];
        if (Math.abs(a.x - b.x) < 0.6 && Math.min(a.y2, b.y2) - Math.max(a.y1, b.y1) > 20 &&
            !(a.title === b.title && a.net === b.net)) sharedPairs++;
      }
    }
    steps[key] = { wires: wires.length, components: bodies.length, crossingCount: wireHits.length, sharedVerticalPairs: sharedPairs };
    for (const h of wireHits) crossings.push({ step: key, ...h });
  }
  return { steps, crossings };
}

// ---------- huvud ----------

function main() {
  const args = process.argv.slice(2);
  const svgs = extractSvgs();
  const keys = Object.keys(svgs);
  const mode = args[0] || '--verify';

  if (mode === '--dump') {
    const dir = args[1];
    if (!dir) { console.error('Ange målkatalog: --dump <katalog>'); process.exit(2); }
    fs.mkdirSync(dir, { recursive: true });
    for (const key of keys) fs.writeFileSync(path.join(dir, `${key}.svg`), svgs[key]);
    console.log(`Skrev ${keys.length} SVG-snapshots till ${dir}: ${keys.join(', ')}`);
    return;
  }

  if (mode === '--layout') {
    console.log(JSON.stringify(layoutReport(svgs), null, 2));
    return;
  }

  if (mode === '--update-baseline') {
    const hashes = {};
    for (const key of keys) hashes[key] = crypto.createHash('sha256').update(svgs[key]).digest('hex');
    fs.mkdirSync(path.dirname(HASH_FILE), { recursive: true });
    fs.writeFileSync(HASH_FILE, JSON.stringify({ note: 'SHA-256 för buildFullBreadboardSVG(steg).svg – uppdatera med node scripts/simulator-check.js --update-baseline', hashes }, null, 2) + '\n');
    const report = layoutReport(svgs);
    const baseline = {
      note: 'Kända korsningar/delade kanaler i nuvarande placering. Kontrollen failar på nya korsningar eller fler delade kanaler än baslinjen.',
      steps: report.steps,
      crossings: report.crossings
    };
    fs.writeFileSync(BASELINE_FILE, JSON.stringify(baseline, null, 2) + '\n');
    console.log('Uppdaterade baseline:');
    console.log('  ' + path.relative(ROOT, HASH_FILE));
    console.log('  ' + path.relative(ROOT, BASELINE_FILE));
    console.log(`  korsningar i baslinjen: ${report.crossings.length}`);
    return;
  }

  if (mode === '--verify') {
    let ok = true;
    const expected = JSON.parse(fs.readFileSync(HASH_FILE, 'utf8')).hashes;
    const changed = [];
    for (const key of keys) {
      const hash = crypto.createHash('sha256').update(svgs[key]).digest('hex');
      if (expected[key] !== hash) changed.push(key);
    }
    if (changed.length) {
      ok = false;
      console.error('SVG-snapshot har ändrats för steg: ' + changed.join(', '));
      console.error(' Kör "node scripts/simulator-check.js --dump /tmp/snap" och jämför, eller uppdatera baslinjen medvetet med --update-baseline.');
    } else {
      console.log('SVG-snapshots: oförändrade (' + keys.length + ' steg: ' + keys.join(', ') + ')');
    }
    const removed = Object.keys(expected).filter(k => !keys.includes(k));
    if (removed.length) console.log('Obs: steg i baslinjen som inte längre genereras: ' + removed.join(', '));
    const baseline = JSON.parse(fs.readFileSync(BASELINE_FILE, 'utf8'));
    const report = layoutReport(svgs);
    const keyOf = c => `${c.step}|${c.net}|${c.title}|${c.obstacle}`;
    const allowed = new Set(baseline.crossings.map(keyOf));
    const newCrossings = report.crossings.filter(c => !allowed.has(keyOf(c)));
    if (newCrossings.length) {
      ok = false;
      console.error(`Nya korsningar mot kretskroppar (${newCrossings.length}):`);
      for (const c of newCrossings.slice(0, 20)) console.error(`  steg ${c.step}: ${c.title || c.net} → ${c.obstacle}`);
    } else {
      console.log(`Layout: inga nya korsningar (${report.crossings.length} kända i baslinjen)`);
    }
    for (const key of keys) {
      if (!baseline.steps[key]) { ok = false; console.error(`Steg ${key} saknas i layoutbaslinjen – kör --update-baseline`); continue; }
      const was = baseline.steps[key].sharedVerticalPairs;
      const now = report.steps[key].sharedVerticalPairs;
      if (now > was) {
        ok = false;
        console.error(`Steg ${key}: fler delade lodräta kanaler än baslinjen (${now} > ${was})`);
      }
    }
    if (ok) console.log('Layout: inga nya delade lodräta kanaler jämfört med baslinjen');
    process.exit(ok ? 0 : 1);
  }

  console.error('Okänt läge: ' + mode);
  console.error('Använd: --verify | --dump <dir> | --layout | --update-baseline');
  process.exit(2);
}

main();
