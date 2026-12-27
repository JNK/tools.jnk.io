# tools.jnk.io

The page for the tools made by JNK: Dibby and Diffy. Plain HTML and CSS without a build step, made for GitHub Pages.

    python3 -m http.server 8000

**New version of an app:** put the zip from its release into `downloads/`, remove the old one, and replace the old version everywhere in `index.html` (download links, the list of tools, the table of the app, the footer).

**Screenshots:** `img/<app>-<screen>-<light|dark>.webp`, pictures of the real windows with made-up data. The page shows the one that fits the reader's appearance.

**Pages:** serve the `main` branch from the root folder. `CNAME` holds the domain, whose DNS needs a CNAME record from `tools` to `jnk.github.io`.
