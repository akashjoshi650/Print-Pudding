# PrintPudding

Free printables website: kids' activities, planners, budget and finance sheets, study planners, 2027 calendars, greeting cards and activity cards.

This repository is the ready-to-host static site. The site root is the repository root, so it can be deployed as is on Cloudflare Pages or GitHub Pages, with no build step.

- `index.html`, `c/`, `p/`: home, collection and printable pages
- `files/`: the printable PDFs
- `img/`: preview images
- `sitemap.xml`, `robots.txt`, `ads.txt`: SEO and ads files (fill in `ads.txt` after AdSense approval)
- `tools/`: Python scripts that generate the PDFs (`make*.py`) and the site (`build.py`, `products.py`, `style.css`, `assets/` for icons, fonts and `vercel.json`)

## Rebuilding

The site name, URL and contact email are at the top of `tools/build.py`. To rebuild:

```
python3 tools/build.py <output-folder> prod
```

`build.py` reads the PDFs from a `printables` folder (`SRC` at the top of the file).

## Custom domain

`SITE_URL` in `tools/build.py` is set to the Vercel address for now. Once printpudding.com is connected in Vercel, change it to `https://www.printpudding.com` and rebuild, so the canonical tags, social tags and sitemap use the real domain.
