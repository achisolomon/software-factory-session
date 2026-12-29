# Software Factory: session slides

Slides for the TechGym session by Adi, Achi and Shani.

**[View the slides](https://achisolomon.github.io/software-factory-session/)** (early draft)

The deck is one Markdown file, built with [Marp](https://marp.app/).

| File | What it is |
|---|---|
| `slides.md` | The slides. Speaker notes are the HTML comments under each slide |
| `theme.css` | Colors, type and layout |
| `diagrams/` | The diagram and the script that draws it |
| `ideas.md` | Angles, room exercises and what to cut, for each section |
| `SOURCES.md` | Where the facts come from, and what is still unread |

## Edit and present

```bash
npm install
```

```bash
npm run dev
```

Open the address it prints and pick `slides.md`. It reloads as you save. Press `p` for presenter view with notes.

## Export

```bash
npm run build
```

This writes `dist/index.html`, `dist/slides.pdf` and `dist/slides.pptx`. The PDF and PPTX need Chrome, Edge or Firefox installed. PPTX slides are images, so edit the text in `slides.md`.

To redraw the diagram, run `python3 -I diagrams/grid_diagram.py diagrams`.

## Publishing

Every push to `main` builds the slides and publishes them to GitHub Pages. Speaker notes are included in the published page, so keep private remarks out of `slides.md`.
