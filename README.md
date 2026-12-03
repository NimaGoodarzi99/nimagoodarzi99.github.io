# Personal website — Nima Goodarzi

A static site for GitHub Pages. The pages are plain HTML, so GitHub Pages needs no build step.
The HTML is generated on your computer from one content file.

**The alternative split-screen version is switched off and not published.** Its layout and styles are
still in the repository; to bring it back, add `split_layout` to `LAYOUTS` in `build.py` and rebuild.
The notes below that mention it apply once it is switched back on.

| Version | Address | Design reference |
| --- | --- | --- |
| Main: Glacier colors, top navigation, five pages | `/` (`index.html`) | `styles-and-themes/website-style-slate-indigo-top-nav.md`, `website-color-themes.md` |
| Alternative: split screen, four color themes, one page | `/split/` (`split/index.html`) | `styles-and-themes/website-layout-split-screen.md`, `website-color-themes.md` |

## Search engines

The pages can be listed by search engines. To hide them again, set `"noindex": true` under `site`
in `content/site.json`, run `python3 build.py`, and push. `sitemap.xml` lists the five pages; update it by
hand if a page is added or the address changes.

The main version's palette is `MAIN_THEME` in `layouts/main.py` (`None` for Glacier, or a name from
`layouts/themes.json` such as `"moss"`). `VARIANTS` in the same file builds extra palettes as previews, for example `/ochre/`.

## Change the words

1. Edit `content/site.json`. It holds every sentence, link, project, publication and number, for both versions.
2. Run `python3 build.py` (Python 3 only, nothing to install).
3. Refresh the browser.

Do not edit the `.html` files by hand: the next build overwrites them.

Light markup inside the content file: `*italic*`, `**bold**`, `` `code` ``, `[text](https://url)`, and
`[text](@publications)` for links inside the site (each layout turns those into its own addresses).
A value of `null` means "not supplied yet" and is left off the page. For example, set `site.cv` to
`assets/Nima-Goodarzi-CV.pdf` and the CV button appears in both versions.

## Change the look

| To change | Edit |
| --- | --- |
| Main version styling | `assets/styles.css`, `assets/site.js` |
| Main version page structure | `layouts/main.py` |
| Alternative version styling | `assets/split.css`, `assets/split.js` |
| Alternative version page structure | `layouts/split.py` |
| Alternative version colors | `layouts/themes.json`, then run `python3 build.py` (writes `assets/split-tokens.css`) |
| Pieces both versions share (citation chart, Pause Index figure) | `layouts/common.py` |

## Files

```
content/site.json      all content, shared by both versions
build.py               builds every page
layouts/               one file per layout, plus shared helpers and the color tokens
assets/                stylesheets, scripts, headshot, favicons
index.html, projects.html, publications.html, experience.html, about.html   main version (generated)
split/index.html       alternative version (generated)
styles-and-themes/     design notes for each style and theme (kept on this computer; not pushed to GitHub)
.nojekyll              tells GitHub Pages to serve the files as they are
```

## Preview

    python3 -m http.server 8000

Then open http://localhost:8000 for the main version and http://localhost:8000/split/ for the alternative.
In the alternative, the colored dots at the bottom of the dark panel switch themes and the round button
switches light and dark. To open a specific combination, add it to the address, for example
`/split/?theme=moss&mode=dark` (themes: `ochre`, `swiss`, `moss`, `glacier`).

## Still open

Search `content/site.json` for `null`: the CV file and the R package repository link are not supplied yet.

## Deploy

Push to GitHub, then Settings → Pages → Source: "Deploy from a branch" → `main` / root.
Both versions are published. If only one should be public, remove the other's pages before pushing.
