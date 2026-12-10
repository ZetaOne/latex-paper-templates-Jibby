// screenplay.typ: screenplay layout for the DP movie.
// Standard US screenplay layout: monospace 12 pt, Letter, 1.5 in left margin,
// so one page is about one minute of screen time.
//
// Use in main.typ:
//   #import "screenplay.typ": *
//   #show: screenplay.with(title: "...", author: "...")
//
//   #scene[EXT. RIVERBANK -- DAWN]
//   #action[Mist on the water. A boat, empty.]
//   #dialogue("ASHA", paren: "quietly")[It came back without him.]
//   #transition[CUT TO:]
//   #note("MCKEE-SCN-03")[Value doesn't turn in this scene.]

// Set to false to print a clean script without review notes.
#let show-notes = state("show-notes", true)

#let screenplay(title: "", author: "", draft: "", notes: true, body) = {
  set document(title: title, author: author)
  set page(
    paper: "us-letter",
    margin: (left: 1.5in, right: 1in, top: 1in, bottom: 1in),
    header: context {
      let n = counter(page).get().first()
      if n > 1 { align(right, text(size: 12pt)[#(n - 1).]) }
    },
  )
  set text(font: ("Courier Prime", "Courier New", "DejaVu Sans Mono"), size: 12pt, lang: "en")
  set par(leading: 0.65em, spacing: 1.3em, justify: false)
  show-notes.update(notes)

  // Title page
  page(header: none)[
    #v(3in)
    #align(center)[
      #upper(title) \
      \
      written by \
      \
      #author
    ]
    #v(1fr)
    #if draft != "" [#draft]
  ]
  counter(page).update(1)
  body
}

// INT./EXT. LOCATION -- TIME
#let scene(body) = {
  v(1em, weak: true)
  block(above: 2em, below: 1em, breakable: false, sticky: true, strong(upper(body)))
}

// Action / description
#let action(body) = block(above: 1em, below: 1em, body)

// Character name, optional (parenthetical), then the line.
#let dialogue(name, paren: none, ext: none, body) = block(
  above: 1em, below: 1em, breakable: false,
  {
    pad(left: 2.2in, upper(name) + if ext != none [ (#ext)])
    v(-0.65em)
    if paren != none {
      pad(left: 1.6in, right: 2in)[(#paren)]
      v(-0.65em)
    }
    pad(left: 1in, right: 1.5in, body)
  },
)

// CUT TO:, FADE OUT., etc.
#let transition(body) = block(width: 100%, above: 1em, below: 1em, align(right, upper(body)))

// Review note linked to a rulebook rule ID. Hidden when notes: false.
#let note(rule, body) = context {
  if show-notes.get() {
    block(
      above: 0.6em, below: 0.6em, width: 100%, inset: 6pt, radius: 3pt,
      fill: rgb("#fff3c4"), stroke: (left: 2pt + rgb("#d9a400")),
      text(size: 9pt, font: ("Fira Sans", "DejaVu Sans Mono"))[*#rule* --- #body],
    )
  }
}

// Atmosphere / sound / visual mood. Printed as action in italics.
#let mood(body) = block(above: 1em, below: 1em, emph(body))
