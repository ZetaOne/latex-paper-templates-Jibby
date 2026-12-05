# OSDI Technical Paper LaTeX Template

[![Open in LetX](https://letx.app/badges/open-in-letx.svg)](https://letx.app/open?template=osdi-technical-paper)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An OSDI-style systems paper in two columns in newtx Times with Design, Experiments and Results sections, on the article class.

Edit and compile it in your browser at **[letx.app](https://letx.app/templates/conferences/osdi-technical-paper/)**, with no LaTeX install and real-time collaboration. A compile takes a few seconds.

![OSDI Technical Paper preview](preview.png)

## What is in it
- Document class: `article` with `10pt, twocolumn`
- Compiler: pdflatex
- Files: `main.tex`, `preamble.tex`, `refs.bib`, and 7 section files under `sections/`

## Use it online
**[Open OSDI Technical Paper in LetX](https://letx.app/open?template=osdi-technical-paper)**: it becomes a new project you can edit and compile in the browser. It is free. Its page in the gallery is [here](https://letx.app/templates/conferences/osdi-technical-paper/).

## <a name="compile"></a>Compile locally
```bash
git clone https://github.com/Shahriar-Labs/latex-templates.git
cd latex-templates/conferences/osdi-technical-paper
latexmk -pdf main.tex
```

## About
Part of the free, open-source [LetX template library](https://letx.app/templates/): conference paper templates for students, researchers and professionals. Built by [Shahriar Labs](https://shahriarlabs.com).

## License
MIT. See [LICENSE](LICENSE).
