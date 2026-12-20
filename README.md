# Jaya Games website

Static site for Jaya Games, an independent publisher of Jayadev Haddadi's board games. Plain HTML and CSS, no build step. Served by GitHub Pages from the `main` branch root: https://jayadevhaddadi.github.io/jaya-games/

## Layout
- `index.html` home page with game cards and about/contact
- `games/<game>.html` one page per game
- `style.css` shared styles (light and dark via `prefers-color-scheme`)
- `img/` web-sized images (webp, under 300 KB each; `<slug>-banner.webp` is the card image)
- `files/` downloads (print-and-play PDFs)
- `favicon.svg`, `.nojekyll`

## Update
1. Home page: edit the GAMES list in `build.py` and run `python3 build.py` (it writes `index.html`). Game pages: copy `games/riverbend.html`.
2. Keep images under about 300 KB (webp).
3. Commit and push to `main`; Pages rebuilds in about a minute.
