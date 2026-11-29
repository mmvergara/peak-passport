# AGENTS.md

PEAK Passport Maker: a single-page, dependency-free site (plain HTML, CSS and JavaScript in `public/`), deployed to Cloudflare Pages at https://peak-passport.pages.dev on every push to `main`.

## SEO assets

The homepage is the only indexed page, so its metadata and the files below carry all of the site's search and social presence. Each asset is a snapshot of content that lives elsewhere; when that content changes, the asset goes stale.

| Asset | Depends on |
| --- | --- |
| `public/og-image.jpg` (social preview, also the JSON-LD `image`/`screenshot` and the sitemap image) | passport drawing in `public/main.js`, `public/logo.svg`, brand colors, headline and tagline in `tools/seo-assets/og.html`, `tools/seo-assets/sample-scout.png`, site URL |
| `og:image:alt` / `twitter:image:alt` in `public/index.html` | what `og-image.jpg` shows |
| `public/favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` | the logo |
| `<title>`, meta description, `og:*` / `twitter:*` text, JSON-LD `description` and `featureList` in `public/index.html` | what the app does |
| Guide section in `public/index.html` (how-to steps, ascent sash list, biome stamp list, questions) | app behavior; the sash and stamp lists mirror `SASH` and `BIOMES` in `public/main.js` |
| `public/llms.txt` | features, sashes, stamps, story layouts |
| `public/sitemap.xml` `<lastmod>` | date of the last meaningful homepage content change |
| `showcase2.png` (README screenshot) | the app UI |

`public/robots.txt`, `public/404.html` and `public/site.webmanifest` rarely need changes. Keep `404.html` in place: without it Cloudflare Pages answers every unknown path, including `/robots.txt` and `/sitemap.xml`, with the homepage and a 200 status.

### When content an asset depends on changes

Finish the requested change, then ask the user whether they want the affected assets regenerated. Name each stale asset and the change that made it stale (for example: "The new Ascent 9 sash isn't in `og-image.jpg`, the guide's sash list or `llms.txt`. Regenerate them?"). Regenerate only the ones the user approves.

### When the logo changes

Update every logo-dependent asset in the same change, without asking:

1. Redraw `public/favicon.svg` as the new mark simplified for small sizes (it is a hand-made variant of `logo.svg`, with a cream `#fff6df` disc behind a blue `#5b93dc` mark).
2. Run the generator, which rebuilds `og-image.jpg` and every raster icon from `logo.svg` and `favicon.svg`.
3. Look at each regenerated image before committing.

`404.html` and the README reference `logo.svg` directly and update themselves.

### Regenerating images

```sh
uvx playwright install chromium   # first run only
uv run tools/seo-assets/build.py
```

The script serves `public/`, has the real app draw a sample passport, composes `og-image.jpg` from `tools/seo-assets/og.html`, and renders the icons. Edit `og.html` to change the preview's layout or copy, and `SAMPLE` in `build.py` to change the sample passport.

### Checking SEO changes

After editing `public/index.html`, confirm there is one `<h1>`, the canonical URL is `https://peak-passport.pages.dev/`, the JSON-LD block parses as JSON, and `og:image` points to an absolute URL that exists. Every claim in the guide and the questions must match what `public/main.js` actually does.
