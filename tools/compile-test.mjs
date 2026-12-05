// Compile every template in templates/ with Over-The-Leaf's in-browser TeX Live (busytex),
// record the result in meta.json (compiles, engine) and save a page-1 preview.
//   node tools/compile-test.mjs [app-url] [only-id...]
import { readdirSync, readFileSync, writeFileSync, statSync, existsSync, mkdtempSync, copyFileSync, rmSync, mkdirSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join, relative } from 'node:path';
// Playwright comes from an Over-The-Leaf checkout (OTL_DIR, default ../Over-The-Leaf); the app's dev server must be running.
const OTL = process.env.OTL_DIR || new URL('../../Over-The-Leaf/', import.meta.url).pathname;
const { chromium } = await import(OTL + '/node_modules/playwright-core/index.mjs');
const ROOT = new URL('..', import.meta.url).pathname;
const url = process.argv[2] || 'http://localhost:5199/';
const only = process.argv.slice(3);
const TEXT = /\.(tex|bib|cls|sty|bst|clo|def|cfg|fd|rtx|cbx|bbx|lbx|dbx|ldf|ist|txt|bbl|tikz|dat|csv|svg|map|enc)$/i;
const INDEX = JSON.parse(readFileSync(join(ROOT, 'tools/tl-file-index.json'), 'utf8'));
const CACHE = process.env.TL_CACHE || '/tmp/otl-tl-cache';
const RUNTIME = /\.(sty|cls|clo|def|cfg|fd|rtx|cbx|bbx|lbx|bst|tfm|vf|pfb|enc|map|ldf|cbx|bbx|lbx|dbx|otf|ttf|tex)$/i;
/** Unpack a TeX Live package's runtime files into texmf/<pkg>/ (shared by every template that lists it
 *  in meta.vendored; the app adds those files to the project next to the template's own). */
function vendor(pkg) {
  const dir = join(ROOT, 'texmf', pkg);
  if (existsSync(dir)) return readdirSync(dir).length;
  mkdirSync(dir, { recursive: true });
  const arc = join(CACHE, `${pkg}.tar.xz`);
  if (!existsSync(arc)) execFileSync('curl', ['-sSfL', '-o', arc, `https://mirrors.ctan.org/systems/texlive/tlnet/archive/${pkg}.tar.xz`]);
  const tmp = mkdtempSync(join(tmpdir(), 'tlpkg-'));
  try {
    execFileSync('tar', ['-xJf', arc, '-C', tmp]);
    let n = 0;
    for (const f of walk(tmp)) if (!f.includes('/doc/') && !f.includes('/source/') && !f.includes('/tlpkg/') && RUNTIME.test(f)) { const dst = join(dir, f.split('/').pop()); if (!existsSync(dst)) { copyFileSync(f, dst); n++; } }
    return n;
  } finally { rmSync(tmp, { recursive: true, force: true }); }
}
const walk = (d) => readdirSync(d).flatMap((f) => (statSync(join(d, f)).isDirectory() ? walk(join(d, f)) : [join(d, f)]));
let b, p;
/** (Re)start the browser; a template that crashes it must not take the rest of the run down. */
async function launch() {
  try { await b?.close(); } catch { /* already gone */ }
  b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', headless: true });
  p = await (await b.newContext()).newPage();
  await p.goto(url); await p.waitForSelector('.dash-hero');
  // Use the full TeX Live bundle directly, so results don't depend on automatic escalation.
  await p.evaluate(() => { const s = JSON.parse(localStorage.getItem('otl-settings') || '{}'); s.texPackages = 'extra'; localStorage.setItem('otl-settings', JSON.stringify(s)); });
  await p.reload(); await p.waitForSelector('.dash-hero');
}
await launch();
const SKIP_DONE = process.env.SKIP_DONE === '1';
const ids = readdirSync(join(ROOT, 'templates')).filter((d) => !only.length || only.includes(d))
  .filter((d) => !SKIP_DONE || !('compiles' in JSON.parse(readFileSync(join(ROOT, 'templates', d, 'meta.json'), 'utf8')))).sort();
let ok = 0;
for (const id of ids) {
  const dir = join(ROOT, 'templates', id);
  const meta = JSON.parse(readFileSync(join(dir, 'meta.json'), 'utf8'));
  const files = {};
  for (const f of walk(dir)) { const rel = relative(dir, f); if (rel === 'meta.json') continue; files[rel] = { b: readFileSync(f).toString('base64'), text: TEXT.test(rel) }; }
  const engines = [meta.engine || 'pdflatex', ...['pdflatex', 'xelatex', 'lualatex'].filter((e) => e !== (meta.engine || 'pdflatex'))];
  let res = null;
  const vendored = new Set(meta.vendored || []);
  for (let round = 0; round < 8; round++) {
  for (const pkg of vendored) for (const f of readdirSync(join(ROOT, 'texmf', pkg))) if (!(f in files)) files[f] = { b: readFileSync(join(ROOT, 'texmf', pkg, f)).toString('base64'), text: TEXT.test(f) };
  let missing = null;
  for (const engine of engines) {
    res = await p.evaluate(async ({ files, main, engine }) => {
      const { compile } = await import('/src/compiler.ts'); const { firstPagePng } = await import('/src/pdfview.ts');
      const f = {};
      for (const [k, v] of Object.entries(files)) {
        const bytes = Uint8Array.from(atob(v.b), (c) => c.charCodeAt(0));
        // Text files as strings when they are valid UTF-8 (the app stores them that way); otherwise raw bytes.
        try { f[k] = v.text ? new TextDecoder('utf-8', { fatal: true }).decode(bytes) : bytes; } catch { f[k] = bytes; }
      }
      const out = await Promise.race([compile({ files: f, mainFile: main, engine }), new Promise((r) => setTimeout(() => r({ success: false, diagnostics: [{ severity: 'error', message: 'timeout' }] }), 240000))]);
      if (!out.success) return { ok: false, err: (out.diagnostics || []).filter((d) => d.severity === 'error').slice(0, 2).map((d) => `${d.file || ''}:${d.line || ''} ${d.message}`).join(' | ') };
      const png = await firstPagePng(out.pdf, 400);
      return { ok: true, png: typeof png === 'string' ? png : null };
    }, { files, main: meta.main, engine }).catch((e) => ({ ok: false, err: String(e).slice(0, 200) }));
    if (/has been closed|Target crashed|context was destroyed/.test(res.err || '')) { console.log(`     ! ${id}: browser crashed on ${engine}, restarting`); await launch(); continue; }
    if (res.ok) { meta.engine = engine; break; }
    const m = /File `([^']+)' not found/.exec(res.err || '') || /I can't find file `([^']+)'/.exec(res.err || '') || /Font \\[^=]+=([\w-]+)\S* .*not loadable/.exec(res.err || '');
    if (m && !missing) missing = /not loadable/.test(res.err) ? `${m[1]}.tfm` : m[1];
  }
  // Languages and biblatex styles fail with their own messages instead of "File not found".
  const BABEL = { brazil: 'portuges', brazilian: 'portuges', portuguese: 'portuges', ngerman: 'german', austrian: 'german', francais: 'french', frenchb: 'french', USenglish: 'english', american: 'english', british: 'english', UKenglish: 'english' };
  const lang = /babel Error: Unknown option '([\w-]+)'/.exec(res.err || '');
  const bstyle = /biblatex Error: Style '([\w-]+)' not found/.exec(res.err || '');
  if (!res.ok && !missing && (lang || bstyle)) {
    const pkg = lang ? `babel-${BABEL[lang[1]] || lang[1]}` : (INDEX[`${bstyle[1]}.bbx`] || `biblatex-${bstyle[1]}`);
    if (!vendored.has(pkg)) { try { console.log(`     + ${id}: vendored ${pkg} (${vendor(pkg)} files)`); vendored.add(pkg); continue; } catch { /* no such package */ } }
  }
  if (res.ok || !missing) break;
  const file = /\./.test(missing) ? missing : `${missing}.sty`;
  const pkg = INDEX[file];
  if (!pkg || vendored.has(pkg)) break;
  const n = vendor(pkg);
  vendored.add(pkg);
  console.log(`     + ${id}: vendored TeX Live package ${pkg} (${n} files) for ${file}`);
  }
  if (vendored.size) meta.vendored = [...vendored];
  meta.compiles = !!res.ok;
  if (!res.ok) meta.compileError = res.err; else delete meta.compileError;
  if (res.ok && res.png) { writeFileSync(join(ROOT, 'previews', `${id}.png`), Buffer.from(res.png.replace(/^data:image\/png;base64,/, ''), 'base64')); ok++; }
  writeFileSync(join(dir, 'meta.json'), JSON.stringify(meta, null, 1));
  console.log(`${res.ok ? 'OK  ' : 'FAIL'} ${id.padEnd(34)} ${res.ok ? meta.engine : res.err}`);
}
console.log(`${ok}/${ids.length} compile`);
await b.close();
