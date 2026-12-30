# stephenlasinis.com

- `build.py` holds the text of every page and writes them to `site/`.
- `site/style.css` and `site/img/` hold the design and pictures.
- `update_analytics.py` copies the top ratings and next games from lasinisanalytics.com into `analytics.json`.
- `worker.js` runs on Cloudflare. It fills in current ratings when someone visits Home or Projects.
- `wrangler.jsonc` holds the Cloudflare settings.

After editing `build.py`, run `python3 build.py` and commit the changed files in `site/`.
