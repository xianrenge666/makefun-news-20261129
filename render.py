"""Typeset the dated world-news edition and its geographical index."""

import argparse
import json
from math import dist
from pathlib import Path

from PIL import Image

from canvas import Canvas, INK, ROOT, SCALE, SIZE, SUBTLE
from illustrations import Scene, alaska, focus_art, gaza, spain


MARGIN = 22
RIGHT = SIZE - MARGIN
WIDTH = RIGHT - MARGIN
RULE = "#b9b4a5"
ACCENT = "#a04735"
CREAM = "#fff2dc"
REGIONS = {
    "north": ("N. America", "#325e87"),
    "latin": ("Latin America", "#8a422f"),
    "europe": ("Europe", "#67497a"),
    "africa": ("Africa", "#77520c"),
    "mideast": ("Middle East", "#933d55"),
    "asia": ("Asia", "#17695a"),
    "oceania": ("Oceania", "#315960"),
    "global": ("International", "#465258"),
}


def masthead(c, count):
    c.line((MARGIN, 22, RIGHT, 22), INK, 2.5)
    c.label(MARGIN, 33, "THE WORLD IN ONE IMAGE", INK, 14, 2.1)
    c.text(650, 37, "SUNDAY", 19, "bold")
    c.text(MARGIN - 3, 48, "29 NOV", 71, "display")
    c.text(327, 50, "2026", 67, "display", ACCENT)
    c.text(650, 64, f"{count} stories from around the world", 16, "medium", SUBTLE)
    c.line((626, 34, 626, 101), RULE, 1)
    c.line((MARGIN, 111, RIGHT, 111), INK, 1.4)


def lead(c, story, x, seats, aleutians):
    width, y = 320, 122
    scene = Scene(width, 133, CREAM)
    if story["art"] == "spain":
        spain(scene, seats)
    elif story["art"] == "gaza":
        gaza(scene)
    else:
        alaska(scene, aleutians, story["epicentre"])
    scene.place(c, x, y)
    color = {"spain":ACCENT, "gaza":"#296459", "alaska":"#2f5475"}[story["art"]]
    c.label(x, 264, story["label"], color, 11, .95)
    for i, title in enumerate(story["title"]):
        c.fit(x - 1, 282 + i * 36, title, width + 1, 39, 34, "display")
    if story["art"] == "spain":
        pp, vox, _ = seats["groups"]
        c.fit(x, 354, f"PP+Vox {pp[0] + vox[0]}", 174, 25, 23, "bold", ACCENT)
        c.line((x + 180, 354, x + 180, 374), RULE, 1)
        c.fit(x + 191, 355, f"{seats['majority']} needed", 129, 24, 20, "bold")
        c.text(x, 380, f"PP {pp[0]}  +  Vox {vox[0]} · No coalition deal", 11, "bold", SUBTLE)
    elif story["art"] == "alaska":
        c.text(x, 354, story["deck"][0], 18, "bold", color)
        c.text(x, 377, story["deck"][1], 12, "medium")
    else:
        for i, line in enumerate(story["deck"]):
            c.fit(x, 355 + i * 17, line, width, 14, 13, "medium")
    c.text(x, 397, story["credit"], 10, "medium", SUBTLE)


def focus(c, story, x, y):
    width = 188
    picture = focus_art(story["art"], story.get("detail"))
    picture.image = picture.image.resize((width * SCALE, 44 * SCALE), Image.Resampling.LANCZOS)
    picture.place(c, x, y)
    c.label(x + 1, y + 48, story["label"], ACCENT, 8, .66)
    for i, title in enumerate(story["title"]):
        c.fit(x, y + 59 + i * 17, title, width, 17, 15)
    c.paragraph(x, y + 93, story["deck"], width - 1, 10, 10, 2, 11)
    c.fit(x, y + 116, story["credit"], width, 9, 8, "medium", SUBTLE)


MAP_LEFT, MAP_TOP, MAP_WIDTH, MAP_HEIGHT = 23, 730, 472, 225
LAND_FRAME = (12, 5, 448, 199)


def project(lon, lat):
    left, top, width, height = LAND_FRAME
    return left + (lon + 180) * width / 360, top + (86 - lat) * height / 178


def numbered(c, x, y, number, region, mapped, radius=8):
    color = REGIONS[region][1]
    fill, text_color = (color, CREAM) if mapped else ("#f5f0e5", color)
    c.ellipse((x-radius, y-radius, x+radius, y+radius), fill,
              "#fff7e6" if mapped else color, .8)
    c.text(x, y - 4.1, f"{number:02d}", 8, "bold", text_color, "mt")


def map_scene(c, stories, land):
    sea, grid = "#224450", "#37606a"
    s = Scene(MAP_WIDTH, MAP_HEIGHT, sea)
    for lon in range(-180, 181, 30):
        s.line((*project(lon, -90), *project(lon, 84)), grid, .65)
    for lat in range(-90, 90, 30):
        s.line((*project(-180, lat), *project(180, lat)), grid, 1 if lat == 0 else .65)
    for item in land["features"]:
        geom = item["geometry"]
        polygons = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        for outer, *holes in polygons:
            points = [project(lon, lat) for lon, lat in outer]
            s.shape(points, "#b1b4a0")
            s.line(tuple(v for xy in points for v in xy), "#dad4ba", .53)
            for hole in holes:
                s.shape([project(lon, lat) for lon, lat in hole], sea)
    s.text(55, 122, "PACIFIC", 8, "medium", "#87a8a8", "mt")
    s.text(55, 133, "OCEAN", 8, "medium", "#87a8a8", "mt")
    s.text(191, 110, "ATLANTIC", 8, "medium", "#87a8a8", "mt")
    s.text(191, 121, "OCEAN", 8, "medium", "#87a8a8", "mt")
    s.text(314, 141, "INDIAN OCEAN", 8, "medium", "#87a8a8", "mt")
    pins = []
    for number, story in enumerate(stories, 1):
        if story["point"] is None:
            continue
        lon, lat = story["point"]
        assert -180 <= lon <= 180 and -90 <= lat <= 90, story["id"]
        anchor = project(lon, lat)
        dx, dy = story.get("offset", [0, 0])
        marker = (anchor[0] + dx, anchor[1] + dy)
        assert 9 <= marker[0] <= MAP_WIDTH - 9 and 9 <= marker[1] <= MAP_HEIGHT - 22, story["id"]
        pins.append((number, anchor, marker, story["region"]))
    for i, (number, anchor, marker, _) in enumerate(pins):
        for other_number, other_anchor, other_marker, _ in pins[i+1:]:
            assert dist(marker, other_marker) > 17, (number, other_number, "pin collision")
            assert dist(marker, other_anchor) > 9 and dist(other_marker, anchor) > 9, (
                number, other_number, "pin covers another anchor")
        if anchor != marker:
            s.line((*anchor, *marker), "#faf0d2", 2.05)
            s.line((*anchor, *marker), "#283c44", .85)
            s.disk(*anchor, 2.0, "#fff6d9", "#283c44", .65)
    for number, _, marker, region in pins:
        numbered(s, *marker, number, region, True)
    s.text(11, MAP_HEIGHT - 15, "Natural Earth land · latitude–longitude grid", 8, "medium", "#e2e6d7")
    s.place(c, MAP_LEFT, MAP_TOP)
    return len(pins)


def atlas(c, stories, land):
    c.line((MARGIN, 688, RIGHT, 688), INK, 1.7)
    c.text(MARGIN, 697, "WORLD ATLAS", 23, "display")
    c.text(508, 702, "GLOBAL BRIEFS", 16, "bold")
    pin_count = map_scene(c, stories, land)
    c.text(493, 705, f"{pin_count} mapped  /  {len(stories)-pin_count} without a single site", 10, "medium", SUBTLE, "rt")
    x, y = MAP_LEFT, MAP_TOP + MAP_HEIGHT + 10
    for i, (label, color) in enumerate(REGIONS.values()):
        column, row = i % 4, i // 4
        left, top = x + column * 118, y + row * 16
        c.ellipse((left, top + 1, left + 9, top + 10), color)
        c.text(left + 14, top, label, 10, "bold", SUBTLE)
    c.line((751, 729, 751, 992), RULE, .7)
    for i, story in enumerate(stories):
        column, row = divmod(i, 11)
        x, y = 508 + column * 252, 730 + 24 * row
        if row:
            c.line((x, y-2, x + 240, y-2), RULE, .55)
        numbered(c, x + 8, y + 9, i + 1, story["region"], story["point"] is not None, 7.5)
        c.fit(x + 20, y + 1, story["title"], 221, 12, 11, "bold")
        c.fit(x + 20, y + 13, story["deck"], 221, 10, 9, "medium", SUBTLE)
    c.text(502, 994, "Solid numbers link to pins. Outlined numbers cover several places or have no single site.",
           9, "medium", SUBTLE)


def render(edition, land, aleutians, out):
    leads, features, briefs = (edition[key] for key in ("leads", "focus", "briefs"))
    ids = [story["id"] for story in leads + features + briefs]
    assert len(ids) == len(set(ids))
    seats = edition["seats"]
    assert sum(group[0] for group in seats["groups"]) == seats["total"] == 350
    assert seats["majority"] == seats["total"] // 2 + 1
    c = Canvas()
    masthead(c, len(ids))
    for i, story in enumerate(leads):
        lead(c, story, MARGIN + i * 330, edition["seats"], aleutians)
    c.line((MARGIN, 412, RIGHT, 412), INK, 1.4)
    c.label(MARGIN, 418, "IN FOCUS", INK, 13, 1.55)
    for i, story in enumerate(features):
        row, column = divmod(i, 5)
        focus(c, story, MARGIN + column * 198, 436 + row * 126)
    c.line((MARGIN, 1008, RIGHT, 1008), INK, 1)
    atlas(c, briefs, land)
    out.parent.mkdir(parents=True, exist_ok=True)
    c.image.resize((SIZE, SIZE), Image.Resampling.LANCZOS).save(out, format="PNG", optimize=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "front-page.png")
    args = parser.parse_args()
    edition = json.loads((ROOT / "edition.json").read_text(encoding="utf-8"))
    land = json.loads((ROOT / "assets/ne_110m_land.geojson").read_text(encoding="utf-8"))
    coast = json.loads((ROOT / "assets/aleutian-land.json").read_text(encoding="utf-8"))
    render(edition, land, coast, args.output)


if __name__ == "__main__":
    main()
