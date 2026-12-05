# SIGGRAPH Technical Paper LaTeX Template

[![Open in LetX](https://letx.app/badges/open-in-letx.svg)](https://letx.app/open?template=siggraph-technical-paper)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A SIGGRAPH technical paper on ACM's acmart class in the acmtog format, with the anonymous and review options, the paper ID on every page, and a TikZ figure of the training loop.

Edit and compile it in your browser at **[letx.app](https://letx.app/templates/conferences/siggraph-technical-paper/)**, with no LaTeX install and real-time collaboration. A compile takes a few seconds.

![SIGGRAPH Technical Paper preview](preview.png)

## What is in it
- Document class: `acmart` with `acmtog, anonymous, review`
- Compiler: pdflatex
- Files: `main.bib`, `main.tex`, `preamble.tex`, and 7 section files under `sections/`

## Use it online
**[Open SIGGRAPH Technical Paper in LetX](https://letx.app/open?template=siggraph-technical-paper)**: it becomes a new project you can edit and compile in the browser. It is free. Its page in the gallery is [here](https://letx.app/templates/conferences/siggraph-technical-paper/).

## <a name="compile"></a>Compile locally
```bash
git clone https://github.com/Shahriar-Labs/latex-templates.git
cd latex-templates/conferences/siggraph-technical-paper
latexmk -pdf main.tex
```

## About
Part of the free, open-source [LetX template library](https://letx.app/templates/): conference paper templates for students, researchers and professionals. Built by [Shahriar Labs](https://shahriarlabs.com).

## License
MIT. See [LICENSE](LICENSE).
