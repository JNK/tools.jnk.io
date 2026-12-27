# tools.jnk.io

The page for the tools made by JNK: Dibby and Diffy. Made for GitHub Pages: a main page and a page per app, in English (`/`) and German (`/de/`).

    python3 build.py                 writes all `index.html` files
    python3 -m http.server 8000      shows them

All texts are in `build.py`, each as a pair of English and German. Don't edit the `index.html` files; the next build replaces them. Commit them together with `build.py`, because GitHub Pages only serves what is there. After a change to `style.css` or `dots.js`, raise the `?v=` in `build.py`.

**New version of an app:** put the zip from its release into `downloads/`, remove the old one, and change `VERSION` at the top of `build.py` and build.

**Screenshots:** `img/<app>-<screen>-<light|dark>.webp`, pictures of the real windows with made-up data. The page shows the one that fits the reader's appearance.

**Pages:** serve the `main` branch from the root folder. `CNAME` holds the domain, whose DNS needs a CNAME record from `tools` to `jnk.github.io`.
