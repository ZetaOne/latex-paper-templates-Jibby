#!/usr/bin/env python3
"""Build one template folder per TeX Live journal/conference class from the class's
official sample document (CTAN). Each folder gets the class runtime files, the sample
.tex and the files it needs (bib, figures), plus meta.json with source and license."""
import json, os, re, shutil, subprocess, sys, tarfile, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MIRROR = os.environ.get('CTAN_MIRROR', 'https://mirrors.ctan.org/systems/texlive/tlnet/archive')
CACHE = os.environ.get('TL_CACHE', '/tmp/otl-tl-cache')
os.makedirs(CACHE, exist_ok=True)
RUNTIME = {'.cls', '.sty', '.bst', '.clo', '.def', '.cfg', '.fd', '.rtx', '.cbx', '.bbx', '.lbx', '.dbx', '.ldf', '.tfm', '.vf', '.pfb', '.enc', '.map', '.otf', '.ttf', '.ist', '.csl'}
ASSET = {'.bib', '.png', '.jpg', '.jpeg', '.pdf', '.eps', '.tex', '.sty', '.cls', '.bst', '.bbl', '.tikz', '.dat', '.csv', '.svg'}
EXTRA = ['aomart', 'rsc', 'ieeeconf', 'tugboat', 'pracjourn', 'cell', 'kluwer', 'ijqc', 'amscls', 'imac']
SKIP = re.compile(r'letter|lettre|brief|cv\b|seasonal|labbook|jwjournal|question-paper|papertex|sffms|q-and-a|hep-cv|confproc|impe|arabdoc|korigamik|rbt-mathnotes|easybook|cqjtuthesis|ksp-thesis|mitthesis|hagenberg|iodhbwm|ugentdocs|univie-ling|langsci|bgteubner|sesamanuel|coursepaper|wsemclassic|economic|ascelike|enslyonreview|jourrr|tlc-article|cnbwp|geradwp|deutschesmuseum', re.I)

def fetch(name):
    dst = os.path.join(CACHE, name)
    if not os.path.exists(dst):
        r = subprocess.run(['curl', '-sSfL', '-o', dst, f'{MIRROR}/{name}'], capture_output=True)
        if r.returncode: return None
    return dst

def extract(arc, into):
    with tarfile.open(arc) as t: t.extractall(into, filter='data')

def score(path, text, classes):
    n = os.path.basename(path).lower()
    code = re.sub(r'(?<!\\)%.*', '', text)
    m = re.search(r'\\documentclass\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}', code)
    if not m or m.group(1).strip() not in classes or '\\begin{document}' not in text: return None
    s = 0
    for k, w in (('sample', 50), ('template', 50), ('example', 40), ('demo', 30), ('paper', 20), ('article', 15), ('test', 5)):
        if k in n: s += w
    if re.search(r'doc|guide|manual|user|readme|instructions', n): s -= 40
    s -= len(text) / 4000  # prefer short samples over full manuals
    return s

cands = json.load(open(os.path.join(HERE, 'paper-candidates.json')))
pkgs = {c['pkg']: c for c in cands if not SKIP.search(c['pkg'])}
for e in EXTRA: pkgs.setdefault(e, {'pkg': e, 'license': '?', 'desc': '', 'topics': []})
only = sys.argv[1:]
made = 0
for name, c in sorted(pkgs.items()):
    if only and name not in only: continue
    out = os.path.join(ROOT, 'templates', f'ctan-{name}')
    if os.path.exists(os.path.join(out, 'meta.json')) and not only: made += 1; continue
    a, d = fetch(f'{name}.tar.xz'), fetch(f'{name}.doc.tar.xz')
    if not a or not d: print(f'- {name}: download failed'); continue
    tmp = tempfile.mkdtemp()
    try:
        extract(a, tmp); extract(d, tmp)
        files = [os.path.join(r, f) for r, _, fs in os.walk(tmp) for f in fs]
        runtime = [f for f in files if '/doc/' not in f and os.path.splitext(f)[1].lower() in RUNTIME]
        classes = {os.path.splitext(os.path.basename(f))[0] for f in runtime if f.endswith('.cls')}
        best, bs = None, -1e9
        for f in files:
            if '/doc/' in f and f.endswith('.tex'):
                try: t = open(f, encoding='utf-8', errors='replace').read()
                except Exception: continue
                s = score(f, t, classes)
                if s is not None and s > bs: best, bs = f, s
        if not best: print(f'- {name}: no sample using its class'); continue
        shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
        for f in runtime: shutil.copy2(f, os.path.join(out, os.path.basename(f)))
        sdir = os.path.dirname(best)
        for r, _, fs in os.walk(sdir):
            for f in fs:
                p = os.path.join(r, f); ext = os.path.splitext(f)[1].lower()
                if ext not in ASSET or os.path.getsize(p) > 3_000_000: continue
                if ext == '.pdf' and os.path.splitext(f)[0].lower() in ({name} | classes | {os.path.splitext(os.path.basename(best))[0]}): continue
                rel = os.path.relpath(p, sdir)
                if rel.count('/') > 2: continue
                dst = os.path.join(out, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
                if not os.path.exists(dst): shutil.copy2(p, dst)
        main = os.path.basename(best)
        text = open(best, encoding='utf-8', errors='replace').read()
        engine = 'xelatex' if re.search(r'\\usepackage(\[[^\]]*\])?\{(fontspec|xeCJK|unicode-math|polyglossia)\}', text) else 'pdflatex'
        meta = {'id': f'ctan-{name}', 'title': c.get('desc') or name, 'package': name, 'classes': sorted(classes), 'main': main, 'engine': engine,
                'license': c.get('license', '?'), 'source': f'https://ctan.org/pkg/{name}', 'origin': 'CTAN / TeX Live', 'topics': c.get('topics', [])}
        json.dump(meta, open(os.path.join(out, 'meta.json'), 'w'), indent=1)
        made += 1
        print(f'+ {name}: {main} ({len(os.listdir(out))} files)')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
print(f'{made} CTAN templates')
