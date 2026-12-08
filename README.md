# epadvisorygroup.com

Static site for EP Advisory, served by a Cloudflare Worker. Everything listed in `.assetsignore` (this README, `_build/`, `content/`) stays in the repo but is not published to the website.

## How the site is built

Pages are generated from content files, so adding content never requires redesigning a page.

| To change | Edit | Then |
|---|---|---|
| Case studies | `content/case-studies.json` | `python3 _build/build.py` |
| Insights articles | `content/insights.json` | `python3 _build/build.py` |
| Service tiers, pricing, whether prices show | `content/site.json` | `python3 _build/build.py` |
| Page copy and layout | `_build/build.py` | `python3 _build/build.py` |
| Styles | `styles.css` | nothing, it's used directly |

The build writes every `.html` page and `sitemap.xml` into the repo root. Commit the generated files along with your content change.

## Adding a case study

1. Copy an existing entry in `content/case-studies.json` and give it a new, unique `slug`.
2. Fill in every field. The layout is always the same: industry, challenge, work performed, outcome, key takeaway.
3. Use `"type": "ep"` for EP Advisory engagements. Use `"type": "prior"` for a partner's experience before EP; those entries automatically show a disclosure saying so.
4. Figures describe what was found or done. Never describe them as cash recovered, savings, or tax savings.
5. Set `"featured": true` to show it on the homepage (the first three featured EP case studies appear there).
6. Use `"publish": false` to hide an entry without deleting it.

## Adding Insights

Add an article to `content/insights.json` with `"publish": true`. The Insights page, the nav link, and the footer link appear automatically once one article is published.

## Previewing

Open any `.html` file in a browser, or run `python3 -m http.server` in the repo root and visit http://localhost:8000.
