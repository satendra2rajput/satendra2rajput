# SVG generator

`python3 scripts/build.py` rewrites every file in `../assets/`.

* Text, numbers and links live in `build.py` (EXP, PROJECTS, SECTIONS, ROW1/ROW2 ...), kept in sync with the portfolio site data.
* `svgkit.py` is the small engine: it schedules several named cursors (Satendra, Angular, Spring Boot …) that drag out boxes, type text and scan in images, and writes it all as CSS keyframes — no JavaScript, so GitHub renders it.
* Needs `pip install pillow` (only to measure text widths). For identical measuring on every machine, drop `Inter-Regular/Medium/SemiBold/Bold/ExtraBold.otf` into `scripts/fonts/`.
* `portrait.webp` is the photo embedded in the hero.

Output is static by default (no cursors, no animation): fonts are embedded (Inter subset), so it looks the same everywhere. Set `ANIMATE = True` at the top of `svgkit.py` to get the original self-building animation back. Light / dark follow `prefers-color-scheme`.
