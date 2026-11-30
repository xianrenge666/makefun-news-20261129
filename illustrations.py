"""Editorial artwork for the leads and the ten focus stories."""

import random

from PIL import Image, ImageDraw

from canvas import Canvas, SCALE


class Scene(Canvas):
    def __init__(self, width, height, color):
        self.image = Image.new("RGB", (width * SCALE, height * SCALE), color)
        self.draw = ImageDraw.Draw(self.image)

    def place(self, canvas, x, y):
        canvas.image.paste(self.image, (x * SCALE, y * SCALE))

    def disk(self, x, y, radius, fill, outline=None, weight=1):
        self.ellipse((x - radius, y - radius, x + radius, y + radius), fill, outline, weight)


def etch(s, seed, width, height, palette, count):
    randomizer = random.Random(seed)
    for _ in range(count):
        x, y = randomizer.randrange(width), randomizer.randrange(height)
        s.line((x, y, x + randomizer.randrange(1, 5), y), randomizer.choice(palette), .5)


def spain(s, seats):
    # An illustrated chamber backdrop and a rectangular 350-seat tally.
    s.box(0, 0, 320, 133, "#e7b67d")
    for y in range(0, 126, 3):
        shade = 224 - y // 7
        s.box(0, y, 320, 3, (shade, 171 - y // 5, 113 - y // 6))
    s.disk(251, 35, 44, "#f6cc92")
    etch(s, 29, 320, 126, ("#dfab74", "#ecc18d", "#dab07e"), 490)
    s.shape([(111,90),(111,52),(123,52),(123,45),(206,45),(206,53),(235,53),
             (235,44),(255,44),(255,39),(313,39),(313,51),(331,51),(331,94)], "#b1785a")
    s.shape([(0,83),(0,57),(28,57),(28,52),(68,52),(68,60),(108,60),(108,91)], "#b17b5d")
    s.shape([(61,53),(157,10),(253,53)], "#734b46")
    s.shape([(74,49),(157,15),(238,49)], "#edc397")
    s.line((92,45,157,20,221,45), "#a87664", 1.2)
    s.box(67, 49, 182, 7, "#594144")
    s.box(74, 56, 167, 30, "#98674f")
    s.box(137, 61, 41, 25, "#533c40")
    for x in (81, 104, 127, 181, 204, 227):
        s.box(x - 2, 56, 14, 3, "#d5a77f")
        s.shape([(x,59),(x+10,59),(x+9,82),(x+1,82)], "#e7bf93")
        s.line((x+3,61,x+3,80), "#f7d9af", 1)
        s.box(x - 2, 81, 14, 4, "#5d4444")
    for x, direction in ((62, 1), (252, -1)):
        s.box(x - 7, 77, 15, 8, "#714c45")
        s.shape([(x-8*direction,77),(x-6*direction,73),(x+2*direction,71),
                 (x+6*direction,68),(x+8*direction,70),(x+7*direction,75),
                 (x+3*direction,77)], "#d3a16f")
    s.shape([(0,94),(75,85),(241,85),(320,94),(320,133),(0,133)], "#352f38")
    for y in (91, 95, 101, 109, 119, 131):
        s.line((0,y,320,y), "#584656", .75)

    # Two adjacent fields of ticks so each visible tile represents one seat.
    colors = ("#f6c17c", "#f48e78", "#79858d")
    cursor = 0
    for (amount, _), color in zip(seats["groups"], colors):
        for i in range(cursor, cursor + amount):
            column, row = divmod(i, 7)
            x, y = 30 + column * 5.15, 92 + row * 4.15
            s.box(x, y, 4.25, 3.65, color)
        cursor += amount
    s.text(30, 122, "350 LOWER-HOUSE SEATS · EACH TILE IS ONE SEAT", 7, "bold", "#f6dcc0")
    column, row = divmod(seats["majority"] - 1, 7)
    x, y = 30 + column * 5.15, 92 + row * 4.15
    s.line((x-1,y-1,x+5,y-1,x+5,y+4.5,x-1,y+4.5,x-1,y-1), "#fff2cf", .85)
    s.line((x+2,y-1,x+2,y-6,x+7,y-9), "#fff2cf", .8)
    s.text(x+10, y-12, str(seats["majority"]), 7, "bold", "#fff2cf")


def gaza(s):
    # A conceptual view from the coast. The decision is shown as paperwork.
    s.box(0, 0, 320, 133, "#9fbab2")
    for y in range(0, 72, 3):
        step = y // 3
        s.box(0, y, 320, 3, (144 + step * 2, 174 + step, 171 + step))
    s.disk(85, 35, 33, "#edd7a0")
    s.shape([(0,74),(58,70),(105,70),(157,76),(212,69),(320,64),(320,133),(0,133)], "#45756e")
    s.shape([(0,104),(47,94),(83,94),(122,101),(173,98),(240,82),(320,79),(320,133),(0,133)], "#28605e")
    s.shape([(0,125),(95,114),(151,112),(197,102),(238,95),(320,91),(320,133),(0,133)], "#e0ac7b")
    for x, y, w in [(8,80,41),(27,88,34),(65,77,42),(86,94,57),(103,83,30),(3,104,39),
                    (53,108,70),(11,120,61),(124,105,35),(80,115,51)]:
        s.line((x,y,x+w,y-2), "#83a999", .85)
    skyline = [(101,72),(101,58),(113,58),(113,50),(129,50),(129,60),(138,60),
               (138,41),(153,41),(153,48),(163,48),(163,61),(177,61),(177,51),
               (188,51),(188,57),(204,57),(204,72)]
    s.shape(skyline, "#4c6962")
    s.line((146,36,146,42), "#4c6962", 1)
    for x, y in [(117,55),(144,45),(148,53),(155,55),(181,56),(194,64)]:
        s.box(x, y, 2.5, 3, "#c8b596")
    etch(s, 17, 320, 133, ("#77a395", "#8bae9d", "#d2c995"), 210)
    s.shape([(162,115),(218,23),(299,36),(316,124),(212,133)], "#af805f")
    s.shape([(149,109),(205,17),(286,29),(305,117),(202,130)], "#f5e7ce")
    s.line((164,106,209,25,281,36,296,111,204,123,164,106), "#c9af90", 1.1)
    s.line((206,42,269,48), "#557d73", 2.2)
    for i, width in enumerate((54,61,48,31)):
        s.line((200-i*3,51+i*9,200-i*3+width,56+i*9), "#a8907b", 1.3)
    s.disk(256,91,19,"#f1d6b8","#994f45",1.5)
    s.disk(256,91,15,None,"#994f45",.75)
    s.line((250,91,254,95,263,86), "#994f45", 2.3)
    s.text(11, 117, "EDITORIAL ILLUSTRATION", 8, "bold", "#fdf5dd")


def alaska(s, coast, epicentre):
    # Seismic rings indicate the epicentre symbolically, with no wave heights.
    def point(lon, lat):
        return (lon - 166) * 7.9, (59.5 - lat) * 9.3

    ex, ey = point(*epicentre)
    s.box(0, 0, 320, 133, "#203b54")
    for y in range(0, 135, 3):
        s.box(0, y, 320, 3, (25 + y // 12, 49 + y // 6, 76 + y // 7))
    for r in (26, 39, 53, 68, 87, 109, 138, 168):
        s.ellipse((ex-r,ey-r*.62,ex+r,ey+r*.62),None,"#456b83",.85)
    for y in range(16, 120, 22):
        s.line((5,y,315,y), "#365a71", .6)
    etch(s, 77, 320, 133, ("#4b7188", "#3b5c73", "#75939f"), 320)
    for ring in coast:
        xy = [point(lon, lat) for lon, lat in ring]
        s.shape(xy, "#a6b9ae")
        s.line(tuple(v for pair in xy for v in pair), "#c8cdb9", .65)
    s.disk(ex,ey,6,"#f6a881","#ffd9ad",1.2)
    s.ellipse((ex-12,ey-8,ex+12,ey+8),None,"#ffe1b5",1)
    s.line((ex,ey+9,ex,ey+22,ex+10,ey+29),"#ffe1b5",1)
    s.label(ex+13, ey+26, "EPICENTRE", "#ffe1b5", 8, .45)
    s.text(306, 18, "M7.4", 46, "display", "#fff0d1", "rt")
    s.label(14, 113, "ALEUTIAN ISLANDS · USGS LOCATION", "#dce8dc", 8, .5)


def focus_art(key, detail):
    palette = {
        "ukraine": ("#25424f", "#e3a877", "#819a93"),
        "oil": ("#eed3a7", "#6d513e", "#b17950"),
        "space": ("#253c55", "#f3dbab", "#6aa3a8"),
        "ecuador": ("#d9c5a8", "#664359", "#84a7a3"),
        "sudan": ("#e8cca8", "#634741", "#ab7054"),
        "saudi": ("#b6cabb", "#344f57", "#688a83"),
        "taiwan": ("#bad1c6", "#285f5c", "#58927c"),
        "peru": ("#96b4b8", "#234f63", "#e6ce9c"),
        "swiss": ("#ead7bd", "#703d53", "#b17783"),
        "crete": ("#28586a", "#f2dbac", "#7eaaa7"),
    }
    background, ink, accent = palette[key]
    s = Scene(188, 48, background)
    if key == "ukraine":
        for x, y in [(15,10),(36,23),(65,12),(87,26)]:
            s.line((x-11,y+5,x-4,y+2,x,y,x+4,y+1,x+11,y+4),ink,1.7)
            s.line((x-8,y+10,x-5,y+8),accent,.8)
        s.shape([(0,38),(28,34),(57,38),(80,35),(109,39),(145,33),(188,36),(188,48),(0,48)],accent)
        s.text(173, 7, detail, 18, "bold", "#fff1cf", "rt")
        s.text(173, 26, "DRONES · KYIV SAYS", 7, "bold", "#fff1cf", "rt")
    elif key == "oil":
        for x, y in ((15,7),(37,15),(54,22)):
            s.line((x,y,x,y+33,x+18,y+33,x+18,y+9,x,y),ink,1.35)
            s.line((x,y+9,x+18,y+9),ink,1)
            s.box(x+2,y+21,14,6,accent)
        s.text(172, 12, detail, 18, "bold", ink,"rt")
    elif key == "space":
        s.ellipse((90,31,220,117),accent,"#b5c8b6",1)
        s.line((18,32,70,16,106,13,166,15),"#60858d",1)
        for x,y in ((17,11),(42,8),(82,30),(120,8),(157,5),(177,18)):
            s.disk(x,y,.9,ink)
        s.shape([(48,20),(67,9),(82,14),(82,21),(67,30)],ink)
        s.shape([(50,15),(38,7),(30,9),(39,20)],accent)
        s.shape([(66,28),(76,38),(68,42),(58,32)],accent)
        s.shape([(107,19),(115,8),(127,11),(132,16),(130,24),(117,27)],"#e3a883")
        s.line((87,20,101,18),"#f3dbab",.9)
    elif key == "ecuador":
        s.shape([(0,35),(44,23),(88,29),(104,25),(188,32),(188,48),(0,48)],accent)
        for x in (15,41,80,132,156):
            s.line((x,4,x-5,13),"#6b9293",1)
        s.shape([(51,24),(80,15),(105,20),(105,40),(51,43)],ink)
        s.shape([(57,23),(82,16),(100,20),(77,27)],"#b68e87")
        s.shape([(73,8),(95,2),(102,15),(79,22)],"#fcf0d5")
        s.line((78,11,83,14,91,7),ink,1.2)
        s.text(174, 13, detail, 13, "bold", ink, "rt")
    elif key == "sudan":
        s.disk(57,16,21,"#efddb3")
        s.shape([(0,38),(28,29),(68,32),(94,35),(123,30),(188,34),(188,48),(0,48)],accent)
        for x,y in ((13,30),(53,34),(83,33)):
            s.shape([(x,y),(x+13,y-9),(x+24,y),(x+22,y+10),(x+1,y+10)],ink)
            s.box(x+9,y+3,4,8,background)
        s.text(173, 10, detail, 18, "bold", ink, "rt")
    elif key == "saudi":
        s.shape([(64,0),(114,0),(106,15),(117,28),(109,48),(69,48),(78,30),(62,13)],"#739b90")
        s.line((69,0,81,12,87,34,78,47),"#e3e6c5",1)
        for x, y in ((67,6),(87,30),(106,39)):
            s.disk(x,y,3,ink,"#d3ded0",.7)
        s.text(10, 15, "PAK", 13,"bold",ink)
        s.text(174, 15, "SAUDI", 13,"bold",ink,"rt")
        s.line((44,22,63,22),ink,1.4)
        s.line((117,22,130,22),ink,1.4)
    elif key == "taiwan":
        for row, (amount, name, color) in enumerate(zip(detail, ("KMT", "DPP", "IND"),
                                                        ("#325e87", "#276b53", "#716150"))):
            y = 4 + row * 14
            s.text(8, y, name, 10, "bold", ink)
            for tick in range(amount):
                s.box(38+tick*10, y+1, 7.5, 8, color)
            s.text(175, y, str(amount), 10, "bold", ink, "rt")
    elif key == "peru":
        s.shape([(0,34),(32,27),(56,33),(98,26),(124,32),(156,24),(188,28),(188,48),(0,48)],ink)
        for x in range(8, 188, 14):
            s.line((x,3+(x%7),x-5,12+(x%7)),"#376980",.9)
        for x,y in ((18,27),(43,21),(66,25)):
            s.shape([(x-3,y),(x+8,y-8),(x+20,y),(x+19,y+9),(x+1,y+9)],accent)
            s.box(x+8,y+2,4,8,ink)
        for y in (36,43):
            s.line((0,y,45,y-2,87,y+1,119,y,153,y-2,188,y),"#88b2b5",1)
        s.text(174, 13, "PIURA", 16, "bold", ink, "rt")
    elif key == "swiss":
        s.box(10, 10, 29, 29, ink)
        s.box(17,22,15,5,"#fff1d5")
        s.box(22,17,5,15,"#fff1d5")
        s.box(49, 34, 125, 4, "#d4b4b9")
        s.box(49, 34, 125 * detail / 100, 4, ink)
        s.line((111.5,31,111.5,40),accent,1)
        s.text(174, 10, f"{detail:.1f}% YES", 16, "bold", ink, "rt")
    elif key == "crete":
        for y in (23,33,43):
            s.line((0,y,19,y-3,47,y,74,y-2,100,y,124,y-4,152,y-2,188,y),accent,1)
        s.shape([(13,26),(72,24),(63,35),(24,37)],ink)
        s.shape([(23,24),(29,15),(52,14),(61,24)],"#d38e6e")
        s.box(34,17,13,5,background)
        s.line((49,15,49,8),ink,1.2)
        s.text(174, 10, detail, 17, "bold", ink, "rt")
    return s
