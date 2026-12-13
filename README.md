# PrintPudding

Free printables website: kids' activities, planners, budget and finance sheets, study planners, 2027 calendars, greeting cards and activity cards.

This repository is the ready-to-host static site. The site root is the repository root, so it can be deployed as is on Cloudflare Pages or GitHub Pages, with no build step.

- `index.html`, `c/`, `p/`: home, collection and printable pages
- `files/`: the printable PDFs
- `img/`: preview images
- `sitemap.xml`, `robots.txt`, `ads.txt`: SEO and ads files (fill in `ads.txt` after AdSense approval)
- `tools/`: Python scripts that generate the PDFs (`make*.py`) and the site (`build.py`, `products.py`, `style.css`)

## Rebuilding

The site name, URL and contact email are at the top of `tools/build.py`. To rebuild:

```
python3 tools/build.py <output-folder> prod
```

`build.py` reads the PDFs from a `printables` folder (`SRC` at the top of the file).
