# chainringlabs.com

The Chain Ring Labs website: a single static page that showcases the
organisation's open-source projects. Served by a Cloudflare Worker at
<https://chainringlabs.com>.

## Layout

- `site/` is what gets published: `index.html`, `styles.css`, `script.js`,
  `404.html` and `assets/` (screenshots, fonts, the chainring mark).
- `site/_headers` sets the response headers (the Content-Security-Policy and the
  other security headers, and how long fonts and screenshots are cached).
  `site/_redirects` maps `/` to `/index.html`. Neither is served as a file.
- `wrangler.jsonc` tells Cloudflare to serve `site/` as static assets.
- `scripts/check.py` checks that every local file the HTML and CSS refer to exists
  and that no page has inline script or style, which the Content-Security-Policy
  would block.
- `.github/workflows/ci.yml` runs the check on pull requests and on `main`.

## Publishing

Cloudflare is connected to this repository. It deploys `site/` on every push to
`main` and gives each pull request its own preview URL, posted on the pull request.
GitHub holds no Cloudflare credential. The domain and its DNS records are managed in
a separate infrastructure repository.

There is no build step and there are no dependencies.

## Working on it

```sh
python3 -m http.server 8473 --bind 127.0.0.1 --directory site   # preview
python3 scripts/check.py                                        # before pushing
```

## Adding or changing a project

Each project is one block in `site/index.html`. Featured projects are
`<article class="feature">`, services are `<article class="service">` and
everything else is an `<article class="card">` in the grid. Screenshots go in
`site/assets/screenshots/`, named `<project>-<view>.png`; featured screenshots
are 1456 × 822.

## Fonts

Archivo and JetBrains Mono are self-hosted from `site/assets/fonts/`, both
under the SIL Open Font License 1.1.

## Third-party requests

One: Cloudflare Web Analytics. Cloudflare adds its beacon script
(`static.cloudflareinsights.com/beacon.min.js`) to each page as it serves it; the
script is not in this repository. It reports page-load timings and sets no cookies.
Everything else, fonts included, is served from this site.

## License

MIT for the site's code. Screenshots belong to their projects.
