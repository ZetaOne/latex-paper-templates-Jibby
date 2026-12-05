#!/usr/bin/env python3
"""Write library.json (the catalogue Over-The-Leaf's "My library" tab reads), pack each vendored
TeX Live package in texmf/<pkg>/ as texmf/<pkg>.tar.gz, and regenerate README.md.

    python3 tools/build-library.py
"""
import io, json, os, tarfile, gzip
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / 'templates'
entries, vendored = [], set()
for d in sorted(T.iterdir()):
    if not (d / 'meta.json').exists(): continue
    m = json.loads((d / 'meta.json').read_text())
    files = sorted(str(p.relative_to(d)) for p in d.rglob('*') if p.is_file() and p.name != 'meta.json')
    cat = m.get('category') or ('Journal / conference class (CTAN)' if m['id'].startswith('ctan-') else 'Other')
    e = dict(id=m['id'], title=m['title'], category=cat, engine=m.get('engine', 'pdflatex'), main=m['main'],
             license=m.get('license', 'unspecified'), source=m.get('source', ''), origin=m.get('origin', ''),
             compiles=m.get('compiles'), files=files)
    if m.get('vendored'): e['vendored'] = m['vendored']; vendored.update(m['vendored'])
    if m.get('compileError'): e['compileError'] = m['compileError'][:300]
    if (ROOT / 'previews' / f"{m['id']}.png").exists(): e['preview'] = f"previews/{m['id']}.png"
    entries.append(e)

for pkg in sorted(vendored):
    src = ROOT / 'texmf' / pkg
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
        for f in sorted(src.iterdir()):
            info = t.gettarinfo(str(f), arcname=f.name); info.uid = info.gid = 0; info.uname = info.gname = ''; info.mtime = 0
            with open(f, 'rb') as fh: t.addfile(info, fh)
    (ROOT / 'texmf' / f'{pkg}.tar.gz').write_bytes(gzip.compress(buf.getvalue(), mtime=0))

(ROOT / 'library.json').write_text(json.dumps({'version': 1, 'generated': date.today().isoformat(), 'templates': entries}, indent=1, ensure_ascii=False) + '\n')

ok = [e for e in entries if e['compiles']]
cats = Counter(e['category'] for e in entries)
rows = '\n'.join(f"| {'✅' if e['compiles'] else ('❌' if e['compiles'] is False else '·')} | {e['title'].replace('|', '/')} | {e['category']} | {e['engine']} | {e['license']} | [link]({e['source']}) |" for e in entries)
(ROOT / 'README.md').write_text(f"""# Personal research-paper template library

Private collection of journal and conference LaTeX templates, used by
[Over-The-Leaf](https://zetaone.github.io/Over-The-Leaf/)'s **My library** tab
(Settings → GitHub → *Template library repository*).

**{len(entries)} templates, {len(ok)} compile in the browser** (Over-The-Leaf's WebAssembly TeX Live, tested by `tools/compile-test.mjs`).

| Category | Templates |
|---|---|
""" + '\n'.join(f'| {c} | {n} |' for c, n in sorted(cats.items())) + f"""

## Licences — mixed, keep this repository private

Every template keeps the licence of its source (column below; also in each `templates/<id>/meta.json`).
CTAN classes are mostly LPPL; shahriar-labs look-alikes are MIT; several publisher kits ship
without any licence ("unspecified"): fine for personal use, not for redistribution.

## Layout

- `templates/<id>/` — the template's files and `meta.json` (title, category, main file, engine, licence, source, compile result)
- `texmf/<pkg>.tar.gz` — TeX Live packages missing from the WebAssembly bundle, shared by the templates that list them in `vendored`
- `previews/<id>.png` — first page, rendered by the compile test
- `library.json` — the catalogue (generated)
- `tools/` — `import-ctan.py` (TeX Live classes' sample papers), `import-kits.py` (GitHub kits), `compile-test.mjs`, `build-library.py`

## Templates

| Builds | Title | Category | Engine | Licence | Source |
|---|---|---|---|---|---|
{rows}
""")
print(f'library.json: {len(entries)} templates ({len(ok)} compile), {len(vendored)} vendored packages')
