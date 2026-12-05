#!/usr/bin/env python3
"""Copy research-paper templates from cloned GitHub kits into templates/<id>/ with a meta.json.

    python3 tools/import-kits.py <kits-dir>

<kits-dir> holds the clones (folder names as below). Licences are recorded as each source
states them; "unspecified" means the source ships publisher files without a licence, which is
fine for this private library but not for redistribution.
"""
import json, re, shutil, sys
from pathlib import Path

KITS = Path(sys.argv[1])
OUT = Path(__file__).resolve().parent.parent / 'templates'
SKIP = {'.git', '.github'}

def copy(src: Path, dst: Path, drop=()):
    if dst.exists(): shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=lambda d, names: [n for n in names if n in SKIP or n in drop or n.endswith('.pdf') and n != 'preview.pdf'])

def put(id, src, main, title, category, license, source, origin, engine='pdflatex', drop=(), extra=()):
    dst = OUT / id
    copy(KITS / src, dst, drop)
    for f in extra: shutil.copy(KITS / f, dst / Path(f).name)
    assert (dst / main).exists(), f'{id}: {main} missing'
    meta = dict(id=id, title=title, category=category, main=main, engine=engine,
                license=license, source=source, origin=origin)
    (dst / 'meta.json').write_text(json.dumps(meta, indent=1, ensure_ascii=False) + '\n')
    return id

done = []
# --- shahriar-labs: MIT look-alike templates (styled article class), one folder each -----------
SL = KITS / 'shahriar-labs'
NOT_PAPERS = {'physics-colloquium-talk'}
for group, category in (('conferences', 'Conference paper (look-alike)'), ('journal-articles', 'Journal article (look-alike)')):
    for d in sorted((SL / group).iterdir()):
        if not d.is_dir() or d.name in NOT_PAPERS or not (d / 'main.tex').exists(): continue
        m = json.loads((d / 'metadata.json').read_text())
        uses = set(re.findall(r'\\usepackage(?:\[[^\]]*\])?\{(letx\w+)\}', (d / 'main.tex').read_text() + ((d / 'preamble.tex').read_text() if (d / 'preamble.tex').exists() else '')))
        done.append(put(f'sl-{d.name}', f'shahriar-labs/{group}/{d.name}', 'main.tex', m['name'], category,
                        m.get('license', 'MIT'), f'https://github.com/shahriar-labs/latex-templates/tree/main/{group}/{d.name}',
                        'shahriar-labs (LetX), MIT', engine=m.get('compiler', 'pdflatex'),
                        drop=('metadata.json', 'preview.png'), extra=[f'shahriar-labs/_kits/{u}.sty' for u in uses]))

# --- Official / publisher kits ------------------------------------------------------------------
J = 'Journal article (official class)'
C = 'Conference paper (official style)'
official = [
    ('acl', 'acl-org_acl-style-files', 'acl_latex.tex', 'ACL / *ACL conferences (official)', C, 'see repository', 'https://github.com/acl-org/acl-style-files', ('tests', 'acl_lualatex.tex')),
    ('iclr-2026', 'ICLR_Master-Template/iclr2026', 'iclr2026_conference.tex', 'ICLR 2026 conference paper', C, 'see repository', 'https://github.com/ICLR/Master-Template', ()),
    ('iclr-2027', 'ICLR_Master-Template/iclr2027', 'iclr2027_conference.tex', 'ICLR 2027 conference paper', C, 'see repository', 'https://github.com/ICLR/Master-Template', ()),
    ('bmc', 'ashcroftp_latexJournalTemplates/bmc', 'bmc_article.tex', 'BMC / SpringerOpen article (bmcart)', J, 'unspecified (publisher files)', 'https://github.com/ashcroftp/latexJournalTemplates', ()),
    ('genetics', 'ashcroftp_latexJournalTemplates/genetics', 'genetics-template.tex', 'Genetics / GSA journals (gsajnl)', J, 'unspecified (publisher files)', 'https://github.com/ashcroftp/latexJournalTemplates', ()),
    ('mbe', 'ashcroftp_latexJournalTemplates/MBE_LaTex', 'MBE-Sample.tex', 'Molecular Biology and Evolution (OUP)', J, 'unspecified (publisher files)', 'https://github.com/ashcroftp/latexJournalTemplates', ()),
    ('plos', 'ashcroftp_latexJournalTemplates/plos', 'plos_latex_template.tex', 'PLOS journals (official template)', J, 'unspecified (publisher files)', 'https://github.com/ashcroftp/latexJournalTemplates', ()),
    ('pnas', 'ashcroftp_latexJournalTemplates/pnas', 'pnas-template.tex', 'PNAS research article (pnas-new)', J, 'unspecified (publisher files)', 'https://github.com/ashcroftp/latexJournalTemplates', ()),
    ('springer-svjour3', 'ashcroftp_latexJournalTemplates/springer', 'template.tex', 'Springer journals (svjour3)', J, 'unspecified (publisher files)', 'https://github.com/ashcroftp/latexJournalTemplates', ()),
    ('esa', 'YunyiShen_ecology-journals-latex/esa', 'main.tex', 'Ecological Society of America journals (Ecology, Ecosphere)', J, 'see repository', 'https://github.com/YunyiShen/ecology-journals-latex', ()),
]
H = 'hoanganhduc_TeX-Templates'
HS = 'https://github.com/hoanganhduc/TeX-Templates'
MJ = 'Journal article (math / CS)'
official += [
    ('advances-combinatorics', f'{H}/Advances in Combinatorics', 'aic-template.tex', 'Advances in Combinatorics', MJ),
    ('ajc', f'{H}/AJC Template', 'skeletonAJC.tex', 'Australasian Journal of Combinatorics', MJ),
    ('eatcs-bulletin', f'{H}/Bulletin of EATCS', 'template.tex', 'Bulletin of the EATCS', MJ),
    ('dmgt', f'{H}/dmgt', 'sample.tex', 'Discussiones Mathematicae Graph Theory', MJ),
    ('dmtcs', f'{H}/dmtcs-episciences', 'sample-dmtcs-episciences.tex', 'Discrete Mathematics & Theoretical Computer Science', MJ),
    ('elsarticle-num', f'{H}/elsarticle', 'elsarticle-template-num.tex', 'Elsevier journals (elsarticle, numbered refs)', J),
    ('innovations-graph-theory', f'{H}/Innovations in Graph Theory', 'sample.tex', 'Innovations in Graph Theory', MJ),
    ('jgaa', f'{H}/Journal of Graph Algorithms and Applications/template', 'template.tex', 'Journal of Graph Algorithms and Applications', MJ),
    ('lipics', f'{H}/LIPIcs/authors-lipics-v2021', 'lipics-v2021-sample-article.tex', 'LIPIcs proceedings (Dagstuhl)', C),
    ('springer-lncs', f'{H}/Springer LNCS LaTeX2e/llncs2e - v2.24', 'samplepaper.tex', 'Springer LNCS proceedings (llncs 2.24)', C),
    ('springer-svproc', f'{H}/Springer SVProc/templates', 'author.tex', 'Springer proceedings chapter (svproc)', C),
    ('ejc', f'{H}/The Electronic Journal of Combinatorics', 'ejc-sample.tex', 'The Electronic Journal of Combinatorics', MJ),
]
for row in official:
    id, src, main, title, cat = row[:5]
    lic, source, drop = (row[5], row[6], row[7]) if len(row) > 5 else ('unspecified (publisher files)', HS, ())
    done.append(put(f'kit-{id}', src, main, title, cat, lic, source, source.split('github.com/')[-1], drop=drop))

print(f'{len(done)} kit templates written to {OUT}')
