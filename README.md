# tools.jnk.io

The page for Dibby and Diffy. Plain HTML and CSS without a build step, made for GitHub Pages.

    python3 -m http.server 8000

**New version of an app:** put the zip from its release into `downloads/`, remove the old one, and change the file name and version in `index.html` (search for the old version: twice in links, twice in text).

**Pages:** serve the `main` branch from the root folder. `CNAME` holds the domain, whose DNS needs a CNAME record from `tools` to `jnk.github.io`.

The scenes `img/moon-*.svg` and `img/mars-*.svg` come from `tools/scenes.py`, which uses the drawing code in the Dibby repository. The screenshots show made-up data.
