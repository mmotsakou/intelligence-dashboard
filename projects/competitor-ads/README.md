# Energy competitor ads tracker

Weekly dashboard of the ads that ΔΕΗ, Enerwave and ΗΡΩΝ run in Greece on Meta, Google Ads and TikTok, read from the public ad libraries.

| Path | What it holds |
|---|---|
| `site/` | The dashboard: one static page, its fonts, data and ad images |
| `site/data/*.csv` | Weekly counts, Google formats, featured creatives and notes |
| `site/img/<week>/` | Ad images for that week |
| `site/_headers` | Cloudflare headers: keeps the site out of search engines |
| `tests/` | Data checks to run after each update |

Client: Protergia. Styling: Kinesso black and pink.

## Run locally

    python -m http.server -d projects/competitor-ads/site

## Branding

- Logos: put the files in `site/img/brand/` and set `agencyLogo` and `clientLogo` in `BRAND`, near the top of the script in `site/index.html`. Until then the page shows the name KINESSO and a Protergia placeholder.
- Pink: `--pink` in the same file is an approximation. Replace it with the official Kinesso value.

## Deploy

Static files, no build step. On Cloudflare Pages: production branch `main`, build command empty, output directory `projects/competitor-ads/site`. Full steps, including restricting access: [`PUBLISH.md`](../../PUBLISH.md). The site redeploys on every push to `main`.

## Weekly update

**There is no automatic refresh yet.** The first week (14 Dec 2026) was collected in a browser session run by Claude.

Meta's terms allow programmatic access only through its APIs unless it gives written permission. Do not script the Meta Ad Library website: collect by hand or use the Ad Library API.

1. Append nine rows to `counts.csv` (three competitors, three platforms) with the Monday as `week`. Use `~` in `label` where the library rounds.
2. Append the week's rows to `formats.csv`, `creatives.csv` and `insights.csv`, and put images in `site/img/<week>/`.
3. Run `pip install pytest && pytest projects/competitor-ads`, then commit.

From the second week on, the bar panel becomes a trend line.

## Reading the numbers

Counts are numbers of ads, not spend or reach, and each library counts differently, so compare competitors within a platform only. Reseller and partner pages are excluded on Meta and TikTok. Featured creatives are a hand-picked selection.
