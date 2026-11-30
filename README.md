
# makefun-news-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/xianrenge666/makefun-news-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/xianrenge666/makefun-news-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A 1024 × 1024 illustrated world news edition for Sunday 29 November 2026, with three lead stories, ten focus stories and 22 briefs.

## Run it

```sh
python3 -P -s /bot/main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>

Run `python3 -P -s /bot/main.py` in the contest environment. The standard-library entrypoint writes the bundled `front-page.png` to `/output/entry.png`. It needs no network or package installation. For a local run, set `MAKEFUN_OUTPUT_DIR` to an empty writable directory.

To rebuild the artwork, run `python render.py` with Python 3.13.2 and Pillow 12.2.0. Use `--output` to write to a different path. `edition.json` holds the typeset copy and geographic anchors. `illustrations.py` draws the artwork, and `render.py` uses the same index and region category for each brief and its map badge. The Alaska artwork uses the USGS epicentre and a separate regional coast extract. The rings convey the location of the earthquake. They do not encode wave height or an observed tsunami.

## Sources and rights

- Original design, typesetting code and editorial artwork are covered by the MIT license in this directory. The date and news copy were prepared for this edition. No photographs or third-party editorial illustrations are bundled.
- The `fonts` directory includes Inter and Lora and their SIL Open Font License notices.
- The geographical outlines are public-domain Natural Earth v5.1.2 land data. `assets/ne_110m_land.geojson` is the original 1:110m asset, SHA-256 `9e0729ee253ca7d7a5c4ae9395fb1902264c5377c52e224d13dd85010e2835d9`. `assets/aleutian-land.json` is a 1:50m crop to 166°E–206.6°E, 45.1°N–59.5°N with longitude unwrapped across the antimeridian, cropped polygon outer rings and four-decimal coordinates. The upstream 1:50m SHA-256 is `e874b27a51d146452be360cafb3cc50c86001074a67d534113e6534682f9826b`. [Natural Earth terms](https://www.naturalearthdata.com/about/terms-of-use/) · [1:110m land](https://github.com/nvkelso/natural-earth-vector/blob/v5.1.2/geojson/ne_110m_land.geojson) · [1:50m land](https://github.com/nvkelso/natural-earth-vector/blob/v5.1.2/geojson/ne_50m_land.geojson)
- The Spain chamber and Gaza coast are editorial illustrations. The Pakistan–Saudi graphic depicts a relationship between governments in the context of regional threats. The Ukraine drone silhouettes are generic. The sources for claims and location scopes are recorded with the version outside this runtime directory. [USGS earthquake record](https://earthquake.usgs.gov/earthquakes/eventpage/attpaoox/executive)
