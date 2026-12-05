# Personal research-paper template library

Private collection of journal and conference LaTeX templates, used by
[Over-The-Leaf](https://zetaone.github.io/Over-The-Leaf/)'s **My library** tab
(Settings → GitHub → *Template library repository*).

**200 templates, 169 compile in the browser** (Over-The-Leaf's WebAssembly TeX Live, tested by `tools/compile-test.mjs`).

| Category | Templates |
|---|---|
| Conference paper (look-alike) | 67 |
| Conference paper (official style) | 6 |
| Journal / conference class (CTAN) | 78 |
| Journal article (look-alike) | 33 |
| Journal article (math / CS) | 8 |
| Journal article (official class) | 8 |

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
| ✅ | Macros for Manuscript Preparation for AAS Journals | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/aastex) |
| ❌ | LaTeX class for formatting academic papers in ABNT standards | Journal / conference class (CTAN) | xelatex | pd | [link](https://ctan.org/pkg/abntexto) |
| ❌ | LaTeX class for formatting academic papers in UECE standards | Journal / conference class (CTAN) | xelatex | pd | [link](https://ctan.org/pkg/abntexto-uece) |
| ✅ | Support for American Chemical Society journal submissions | Journal / conference class (CTAN) | pdflatex | lppl1.3c other-free | [link](https://ctan.org/pkg/achemso) |
| ❌ | Class for typesetting publications of ACM | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/acmart) |
| ✅ | Class for ACM conference proceedings | Journal / conference class (CTAN) | pdflatex | lppl1 | [link](https://ctan.org/pkg/acmconf) |
| ✅ | Typeset AIAA conference papers | Journal / conference class (CTAN) | pdflatex | lppl | [link](https://ctan.org/pkg/aiaa) |
| ✅ | amscls | Journal / conference class (CTAN) | pdflatex | ? | [link](https://ctan.org/pkg/amscls) |
| ✅ | aomart | Journal / conference class (CTAN) | pdflatex | ? | [link](https://ctan.org/pkg/aomart) |
| ✅ | American Psychological Association format | Journal / conference class (CTAN) | pdflatex | lppl | [link](https://ctan.org/pkg/apa) |
| ✅ | Format documents in APA style (6th edition) | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/apa6) |
| ✅ | Format documents in APA style (7th edition) | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/apa7) |
| ✅ | LaTeX class for articles published in INGENIERIA review | Journal / conference class (CTAN) | xelatex | lppl1.2 | [link](https://ctan.org/pkg/articleingud) |
| ✅ | A LaTeX template for ASME conference papers | Journal / conference class (CTAN) | pdflatex | mit | [link](https://ctan.org/pkg/asmeconf) |
| ✅ | A template for ASME journal papers | Journal / conference class (CTAN) | pdflatex | mit | [link](https://ctan.org/pkg/asmejour) |
| ✅ | Support for submissions to the "Beilstein Journal of Nanotechnology" | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/beilstein) |
| ✅ | Typeset papers conforming to the stylesheet of the Cascadilla Proceedings Project | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/cascadilla) |
| ❌ | A class for submissions to the "Commentarii informaticae didacticae" (CID) | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/cidarticle) |
| ❌ | LaTeX document class for CJE articles | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/cje) |
| ✅ | Article class for The Canadian Journal of Statistics | Journal / conference class (CTAN) | pdflatex | lppl1.3c cc-by-sa-4 | [link](https://ctan.org/pkg/cjs-rcs-article) |
| ✅ | Class for the journal Computational Complexity | Journal / conference class (CTAN) | pdflatex | lppl1.2 | [link](https://ctan.org/pkg/computational-complexity) |
| ✅ | LaTeX class for articles submitted to the CSTUG Bulletin (Zpravodaj) | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/csbulletin) |
| ✅ | LaTeX journal article class and example template for Delvierre | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/delvierre) |
| ❌ | Document class for the journal of DANTE | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/dtk) |
| ❌ | Write your articles in a simple and clear way | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/einfart) |
| ✅ | Class for EJP and ECP | Journal / conference class (CTAN) | pdflatex | lppl1.2 | [link](https://ctan.org/pkg/ejpecp) |
| ✅ | A LaTeX document class for the Journal of Electrical Bioimpedance | Journal / conference class (CTAN) | pdflatex | lppl | [link](https://ctan.org/pkg/elbioimp) |
| ❌ | An Elegant LaTeX Template for Working Papers | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/elegantpaper) |
| ✅ | Elsevier updated LaTeX templates | Journal / conference class (CTAN) | xelatex | lppl1.3c | [link](https://ctan.org/pkg/els-cas-templates) |
| ✅ | Class for articles for submission to Elsevier journals | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/elsarticle) |
| ✅ | A LaTeX package for preparing manuscripts for the journal EMISA | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/emisa) |
| ❌ | Produce output similar to that of APJ | Journal / conference class (CTAN) | pdflatex | lppl | [link](https://ctan.org/pkg/emulateapj) |
| ✅ | A class to typeset La Gaceta de la RSME | Journal / conference class (CTAN) | pdflatex | lppl | [link](https://ctan.org/pkg/gaceta) |
| ✅ | Template for the GAMM Archive for Students | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/gammas) |
| ❌ | Bundle of classes for "La Gazette des Mathematiciens" | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/gzt) |
| ✅ | A document class for IACR journal publications | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/iacrj) |
| ✅ | Write documents for the IARIA publications | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/iaria) |
| ❌ | Write documents for the IARIA publications | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/iaria-lite) |
| ❌ | Class for typesetting articles for the ICSV conference | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/icsv) |
| ✅ | Document class for IEEE Transactions journals and conferences | Journal / conference class (CTAN) | xelatex | lppl1.3 | [link](https://ctan.org/pkg/ieeetran) |
| ✅ | LaTeX Class for the Israel Journal of Mathematics | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/ijmart) |
| ❌ | LaTeX document class for the International Journal of Student Research in Archaeology | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/ijsra) |
| ❌ | Typeset IMS conference proceedings | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/imsproc) |
| ❌ | A mathematical paper template | Journal / conference class (CTAN) | pdflatex | gpl3 | [link](https://ctan.org/pkg/inkpaper) |
| ❌ | A LaTeX class to publish article to ISCRAM conferences | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/iscram) |
| ✅ | A class for submissions to the proceedings of conferences on JACoW.org | Journal / conference class (CTAN) | lualatex | lppl1.3c | [link](https://ctan.org/pkg/jacow) |
| ✅ | Class files for the Journal of Machine Learning Research | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/jmlr) |
| ✅ | Document Class for Journal of the Physical Society of Japan | Journal / conference class (CTAN) | pdflatex | lppl | [link](https://ctan.org/pkg/jpsj) |
| ✅ | kluwer | Journal / conference class (CTAN) | pdflatex | ? | [link](https://ctan.org/pkg/kluwer) |
| ❌ | Document class and bibliography style for Lecture Notes in Computer Science (LNCS) | Journal / conference class (CTAN) | pdflatex | cc-by-4 | [link](https://ctan.org/pkg/llncs) |
| ✅ | Official class for the "Lecture Notes in Informatics" | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/lni) |
| ✅ | Class for "Logic and Philosophy of Science" | Journal / conference class (CTAN) | pdflatex | lppl | [link](https://ctan.org/pkg/lps) |
| ❌ | Class for the french journal "MATAPLI" | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/matapli) |
| ✅ | LaTeX class for MLA papers | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/mlacls) |
| ✅ | Monthly Notices of the Royal Astronomical Society | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/mnras) |
| ✅ | Prepare papers for the journal Nature | Journal / conference class (CTAN) | pdflatex | lppl1 | [link](https://ctan.org/pkg/nature) |
| ❌ | Write letters, facsimiles, and memos | Journal / conference class (CTAN) | pdflatex | gpl | [link](https://ctan.org/pkg/newlfm) |
| ❌ | Support for the journal "North-Western European Journal of Mathematics" | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/nwejm) |
| ✅ | A general template for journals published by Oxford University Press (OUP) | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/oup-authoring-template) |
| ✅ | Versions of article class, tuned for scholarly publications | Journal / conference class (CTAN) | pdflatex | gpl | [link](https://ctan.org/pkg/paper) |
| ✅ | Typesetting articles for "Philosophers' Imprint" | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/philosophersimprint) |
| ✅ | Document class and bibliography style for the journal Philosophy of Physics | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/philphys) |
| ✅ | A template for PRTEC conference papers | Journal / conference class (CTAN) | pdflatex | mit | [link](https://ctan.org/pkg/prtec) |
| ✅ | Macros for 'Progress of Theoretical Physics' | Journal / conference class (CTAN) | pdflatex | lppl | [link](https://ctan.org/pkg/ptptex) |
| ✅ | Document class for submissions to the Quantum journal | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/quantumarticle) |
| ❌ | A template for the journal RAS Techniques and Instruments | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/rasti-journal) |
| ✅ | Typeset articles for the journal Res Philosophica | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/resphilosophica) |
| ✅ | Styles for various Physics Journals | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/revtex) |
| ❌ | Styles for various Physics Journals (old version) | Journal / conference class (CTAN) | pdflatex | lppl | [link](https://ctan.org/pkg/revtex4) |
| ✅ | Styles for various Physics Journals | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/revtex4-1) |
| ✅ | Format papers for the annual meeting of EEGS | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/sageep) |
| ❌ | A LaTeX class for SBL style articles and papers | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/sblarticle) |
| ✅ | Seminar proceedings | Journal / conference class (CTAN) | pdflatex | lppl1.3 | [link](https://ctan.org/pkg/semproc) |
| ❌ | A LaTeX class for the Smart Factory and Energy Efficence magazine of the Tecnologico | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/sfee) |
| ❌ | Classes for Societe mathematique de France publications | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/smflatex) |
| ❌ | Support for formatting SPIE Proceedings manuscripts | Journal / conference class (CTAN) | pdflatex | lppl | [link](https://ctan.org/pkg/spie) |
| ✅ | SAS(R) user group conference proceedings document class | Journal / conference class (CTAN) | pdflatex | lppl | [link](https://ctan.org/pkg/sugconf) |
| ❌ | LaTeX templates for University of Graz Library Publishing Services | Journal / conference class (CTAN) | pdflatex | lppl1.3c | [link](https://ctan.org/pkg/unigrazpub) |
| ✅ | ACL / *ACL conferences (official) | Conference paper (official style) | pdflatex | see repository | [link](https://github.com/acl-org/acl-style-files) |
| ✅ | Advances in Combinatorics | Journal article (math / CS) | pdflatex | unspecified (publisher files) | [link](https://github.com/hoanganhduc/TeX-Templates) |
| ✅ | Australasian Journal of Combinatorics | Journal article (math / CS) | pdflatex | unspecified (publisher files) | [link](https://github.com/hoanganhduc/TeX-Templates) |
| ✅ | BMC / SpringerOpen article (bmcart) | Journal article (official class) | pdflatex | unspecified (publisher files) | [link](https://github.com/ashcroftp/latexJournalTemplates) |
| ✅ | Discussiones Mathematicae Graph Theory | Journal article (math / CS) | pdflatex | unspecified (publisher files) | [link](https://github.com/hoanganhduc/TeX-Templates) |
| ✅ | Discrete Mathematics & Theoretical Computer Science | Journal article (math / CS) | pdflatex | unspecified (publisher files) | [link](https://github.com/hoanganhduc/TeX-Templates) |
| ✅ | Bulletin of the EATCS | Journal article (math / CS) | pdflatex | unspecified (publisher files) | [link](https://github.com/hoanganhduc/TeX-Templates) |
| ✅ | The Electronic Journal of Combinatorics | Journal article (math / CS) | pdflatex | unspecified (publisher files) | [link](https://github.com/hoanganhduc/TeX-Templates) |
| ✅ | Elsevier journals (elsarticle, numbered refs) | Journal article (official class) | pdflatex | unspecified (publisher files) | [link](https://github.com/hoanganhduc/TeX-Templates) |
| ✅ | Ecological Society of America journals (Ecology, Ecosphere) | Journal article (official class) | pdflatex | see repository | [link](https://github.com/YunyiShen/ecology-journals-latex) |
| ✅ | Genetics / GSA journals (gsajnl) | Journal article (official class) | pdflatex | unspecified (publisher files) | [link](https://github.com/ashcroftp/latexJournalTemplates) |
| ✅ | ICLR 2026 conference paper | Conference paper (official style) | pdflatex | see repository | [link](https://github.com/ICLR/Master-Template) |
| ✅ | ICLR 2027 conference paper | Conference paper (official style) | pdflatex | see repository | [link](https://github.com/ICLR/Master-Template) |
| ❌ | Innovations in Graph Theory | Journal article (math / CS) | pdflatex | unspecified (publisher files) | [link](https://github.com/hoanganhduc/TeX-Templates) |
| ❌ | Journal of Graph Algorithms and Applications | Journal article (math / CS) | pdflatex | unspecified (publisher files) | [link](https://github.com/hoanganhduc/TeX-Templates) |
| ✅ | LIPIcs proceedings (Dagstuhl) | Conference paper (official style) | pdflatex | unspecified (publisher files) | [link](https://github.com/hoanganhduc/TeX-Templates) |
| ❌ | Molecular Biology and Evolution (OUP) | Journal article (official class) | pdflatex | unspecified (publisher files) | [link](https://github.com/ashcroftp/latexJournalTemplates) |
| ✅ | PLOS journals (official template) | Journal article (official class) | pdflatex | unspecified (publisher files) | [link](https://github.com/ashcroftp/latexJournalTemplates) |
| ✅ | PNAS research article (pnas-new) | Journal article (official class) | pdflatex | unspecified (publisher files) | [link](https://github.com/ashcroftp/latexJournalTemplates) |
| ✅ | Springer LNCS proceedings (llncs 2.24) | Conference paper (official style) | pdflatex | unspecified (publisher files) | [link](https://github.com/hoanganhduc/TeX-Templates) |
| ✅ | Springer journals (svjour3) | Journal article (official class) | pdflatex | unspecified (publisher files) | [link](https://github.com/ashcroftp/latexJournalTemplates) |
| ✅ | Springer proceedings chapter (svproc) | Conference paper (official style) | pdflatex | unspecified (publisher files) | [link](https://github.com/hoanganhduc/TeX-Templates) |
| ✅ | AAAI 2026 Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/aaai-2026-submission-paper) |
| ❌ | AASTeX Astronomy Paper | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/aastex-apj-paper) |
| ✅ | ACL 2026 Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/acl-2026-submission-paper) |
| ✅ | ACL Workshop Short Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/acl-workshop-short-paper) |
| ✅ | ACM CCS Submission Template | Conference paper (look-alike) | xelatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/acm-ccs-submission-template) |
| ✅ | AIAA Conference Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/aiaa-conference-paper) |
| ✅ | AISTATS Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/aistats-submission-paper) |
| ✅ | ASE Technical Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/ase-technical-paper) |
| ✅ | Asiacrypt / IACR Submission Template | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/asiacrypt-iacr-submission-template) |
| ✅ | ASPLOS Research Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/asplos-research-paper) |
| ✅ | BioMed Central (BMC) Bioinformatics Template | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/biomed-central-bioinformatics-template) |
| ✅ | BMVC Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/bmvc-submission-paper) |
| ✅ | Cell Reports Template | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/cell-reports-template) |
| ✅ | CHI Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/chi-submission-paper) |
| ✅ | CIKM Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/cikm-submission-paper) |
| ✅ | Clinical Case Report | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/clinical-case-report) |
| ✅ | COLING Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/coling-submission-paper) |
| ✅ | COLM Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/colm-submission-paper) |
| ✅ | Conference Abstract | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/conference-abstract) |
| ✅ | Crypto / IACR Submission Template | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/crypto-iacr-submission-template) |
| ✅ | CVPR Paper (Stylized) | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/cvpr-stylized-paper) |
| ✅ | CVPR Workshop Camera-Ready Template | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/cvpr-workshop-camera-ready-template) |
| ✅ | DAC Design Automation Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/dac-design-automation-paper) |
| ✅ | ECCV 2026 Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/eccv-2026-submission-paper) |
| ✅ | Elegant arXiv Preprint | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/elegant-arxiv-preprint) |
| ✅ | EMNLP 2026 Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/emnlp-2026-submission-paper) |
| ✅ | EMNLP Workshop Research Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/emnlp-workshop-research-paper) |
| ✅ | Eurocrypt / IACR Cryptology Conference Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/eurocrypt-iacr-cryptology-conference-paper) |
| ✅ | Extended Abstract | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/extended-abstract) |
| ✅ | Frontiers in Immunology Template | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/frontiers-in-immunology-template) |
| ✅ | Frontiers in Neuroscience Template | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/frontiers-in-neuroscience-template) |
| ✅ | FSE Research Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/fse-research-paper) |
| ✅ | HPCA Architecture Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/hpca-architecture-paper) |
| ✅ | ICASSP Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/icassp-submission-paper) |
| ✅ | ICCV 2026 Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/iccv-2026-submission-paper) |
| ✅ | ICLR 2026 Submission Paper | Conference paper (look-alike) | xelatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/iclr-2026-submission-paper) |
| ✅ | ICLR Workshop Poster Abstract | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/iclr-workshop-poster-abstract) |
| ✅ | ICML Paper (Stylized) | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/icml-stylized-paper) |
| ✅ | ICML Workshop Submission Template | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/icml-workshop-submission-template) |
| ✅ | ICRA Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/icra-submission-paper) |
| ✅ | ICSE Technical Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/icse-technical-paper) |
| ✅ | IEEE Access Journal Template | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/ieee-access-journal-template) |
| ✅ | IEEE S&P (Oakland) Submission Template | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/ieee-s-p-submission-template) |
| ✅ | IJCAI 2026 Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/ijcai-2026-submission-paper) |
| ✅ | Internet Measurement Conference Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/internet-measurement-conference-paper) |
| ✅ | INTERSPEECH Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/interspeech-submission-paper) |
| ✅ | IOP Publishing Journal of Physics Template | Journal article (look-alike) | xelatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/iop-publishing-journal-of-physics-template) |
| ✅ | IROS Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/iros-submission-paper) |
| ✅ | ISCA Architecture Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/isca-architecture-paper) |
| ✅ | Journal Cover Letter | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/journal-cover-letter) |
| ✅ | KDD Research Track Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/kdd-research-track-paper) |
| ✅ | Literature Review Article | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/literature-review-article) |
| ✅ | MDPI Applied Sciences Journal Template | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/mdpi-applied-sciences-journal-template) |
| ✅ | MDPI Sensors Journal Paper | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/mdpi-sensors-journal-paper) |
| ✅ | Meta-Analysis Report | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/meta-analysis-report) |
| ✅ | MICCAI Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/miccai-submission-paper) |
| ✅ | MICRO Architecture Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/micro-architecture-paper) |
| ✅ | MNRAS Journal Paper | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/mnras-paper) |
| ✅ | MobiCom Research Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/mobicom-research-paper) |
| ✅ | NAACL 2026 Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/naacl-2026-submission-paper) |
| ✅ | NDSS Symposium Submission Template | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/ndss-symposium-submission-template) |
| ✅ | NeurIPS Paper (Stylized) | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/neurips-stylized-paper) |
| ✅ | NeurIPS Workshop Extended Abstract | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/neurips-workshop-extended-abstract) |
| ✅ | NSDI Technical Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/nsdi-technical-paper) |
| ✅ | OOPSLA Research Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/oopsla-research-paper) |
| ✅ | OSDI Technical Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/osdi-technical-paper) |
| ✅ | Oxford Bioinformatics Journal Template | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/oxford-bioinformatics-journal-template) |
| ✅ | PLDI Research Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/pldi-research-paper) |
| ✅ | PLOS Computational Biology Template | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/plos-computational-biology-template) |
| ✅ | PLOS One Research Article | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/plos-one-research-article) |
| ✅ | POPL Research Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/popl-research-paper) |
| ✅ | PRISMA Systematic Review | Journal article (look-alike) | xelatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/prisma-systematic-review) |
| ✅ | RecSys Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/recsys-submission-paper) |
| ✅ | Registered Report (Stage 1) | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/registered-report-stage-one) |
| ✅ | Replication Study Report | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/replication-study-report) |
| ✅ | Response to Reviewers | Journal article (look-alike) | xelatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/response-to-reviewers) |
| ✅ | REVTeX 4.2 Physics Paper | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/revtex-aps-paper) |
| ✅ | Robotics Science and Systems Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/robotics-science-and-systems-paper) |
| ✅ | RSC Physical Chemistry Chemical Physics (PCCP) Template | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/rsc-physical-chemistry-chemical-physics-template) |
| ✅ | Scoping Review Protocol | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/scoping-review-protocol) |
| ✅ | SenSys Research Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/sensys-research-paper) |
| ✅ | Short Communication Manuscript | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/short-communication-manuscript) |
| ✅ | SIGGRAPH Poster Abstract Template | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/siggraph-poster-abstract-template) |
| ✅ | SIGGRAPH Technical Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/siggraph-technical-paper) |
| ✅ | SIGIR Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/sigir-submission-paper) |
| ✅ | SIGMOD Research Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/sigmod-research-paper) |
| ✅ | SOSP Technical Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/sosp-technical-paper) |
| ✅ | Springer Nature Scientific Reports Template | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/springer-nature-scientific-reports-template) |
| ✅ | Systematic Review Manuscript | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/systematic-review-manuscript) |
| ✅ | Taylor & Francis Journal Article Template | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/taylor-francis-journal-article-template) |
| ✅ | TCC (Theory of Cryptography Conference) Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/tcc-paper) |
| ✅ | UAI Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/uai-submission-paper) |
| ✅ | USENIX ATC Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/usenix-atc-paper) |
| ✅ | USENIX Security Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/usenix-security-paper) |
| ✅ | USENIX Security Workshop Extended Abstract | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/usenix-security-workshop-extended-abstract) |
| ✅ | VLDB Research Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/vldb-research-paper) |
| ✅ | WACV 2026 Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/wacv-2026-submission-paper) |
| ✅ | Wiley Ecology Letters Template | Journal article (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/journal-articles/wiley-ecology-letters-template) |
| ✅ | WSDM Submission Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/wsdm-submission-paper) |
| ✅ | WWW Conference Paper | Conference paper (look-alike) | pdflatex | MIT | [link](https://github.com/shahriar-labs/latex-templates/tree/main/conferences/www-conference-paper) |
