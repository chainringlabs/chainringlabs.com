# chainringlabs.com

## Overview

Static project-showcase website for the Chain Ring Labs GitHub organisation,
served by a Cloudflare Worker at https://chainringlabs.com.

## Tech Stack

- Language: HTML, CSS, a few lines of JavaScript (no framework, no build step)
- Hosting: Cloudflare Workers static assets. Cloudflare's Git integration deploys
  `site/` from `main` and gives every pull request a preview URL; GitHub Actions
  only runs the checks
- Fonts: Archivo and JetBrains Mono, self-hosted variable woff2

## Commands

- `python3 -m http.server 8473 --bind 127.0.0.1 --directory site` — preview locally
- `python3 scripts/check.py` — check every local reference resolves and no page has
  inline script or style (run before pushing)

## Architecture

- `site/index.html` — the page. Three tiers in priority order: featured
  (`.feature`: TurfOps, Showrunner, WearStream), services (`.service`: slacklistener,
  gmailclassifier), then the `.grid` of `.card`s. Project numbers ("No. 06")
  follow page order; renumber when the order changes and keep the "17 projects"
  count in the hero in step.
- `site/supply-chain.html` — "How it's built": the pipeline behind the ten
  container images. A six-step summary (`.flow`, `.facts`), one `.stage` per
  step with plain language first and the detail under it, a "Check it yourself"
  terminal panel, then the limits. Keep the image count ("ten", "10") in step
  with the repositories that call `docker-publish.yml`, and the `.bases` table
  in step with their Dockerfiles.
- `site/styles.css` — one stylesheet. Colours and fonts are custom properties on
  `:root`. Two width breakpoints: 980px and 680px.
- `site/script.js` — screenshot gallery and terminal panel buttons only.
- `site/assets/` — screenshots, fonts, `chainring.svg`.
- `site/_headers` — response headers: the Content-Security-Policy and other security
  headers on every response, and cache lifetimes for fonts (a year, immutable) and
  screenshots (a day). `site/_redirects` maps `/` to `/index.html`. Cloudflare reads
  both and serves neither.
- `wrangler.jsonc` — the Worker: serve `site/` as static assets, each file at its own
  path only (`html_handling: "none"`, so `/supply-chain.html` keeps its URL), with
  `404.html` for anything else. The domain, DNS and the route to the Worker live in
  a separate, private infrastructure repository, not here.

## Conventions

- No third-party requests, with one exception: Cloudflare Web Analytics. Cloudflare
  injects its beacon (`static.cloudflareinsights.com/beacon.min.js`) into each page at
  the edge, so it is not in the HTML here, and the Content-Security-Policy in
  `site/_headers` allows that script and its reporting endpoint and nothing else. No
  CDN scripts or fonts, and no other analytics.
- No inline script or style (`<script>` without `src`, `<style>`, `style=`, `on*=`):
  the Content-Security-Policy allows them only from files on this site. Loosen the
  policy in `site/_headers` in the same change as anything that needs it.
- Fonts are cached for a year as immutable, so a changed font needs a new file name.
  A replaced screenshot can take a day to reach returning visitors.
- A pull request's preview URL is public as soon as it is pushed, so the personal-data
  rule below applies before merge, not only after.
- Blurbs describe what a project's README says it does. Code panels quote real
  config or commands from that project, never invented output.
- The supply-chain page claims only what the workflows in `chainringlabs/ci`,
  the `renovate-config` preset and the projects' Dockerfiles do. Re-run the
  verify commands and update the captured output and its date when they change.
  `base-images` is a private repository: describe what it does, do not link to
  it, and keep the "What this does not do" section honest.
- Screenshots and terminal panels must not show personal data. Terminal panels
  quote real command output; redact a personal value with a `.redact` bar rather
  than rewriting it.
- `main` is protected by the org ruleset; changes land by pull request.

## Environment Variables

None.
