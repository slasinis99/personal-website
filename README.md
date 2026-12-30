# stephenlasinis.com

- `build.py` holds the text of every page and writes them to `site/`.
- `site/style.css` and `site/img/` hold the design and pictures.
- `update_analytics.py` copies the top ratings and next games from lasinisanalytics.com into `analytics.json`.
- `.github/workflows/publish.yml` rebuilds the site. It publishes only when the repository variable `SITE_LIVE` is `true`.

To see a change on your computer, run `python3 build.py` and open `site/index.html`.
