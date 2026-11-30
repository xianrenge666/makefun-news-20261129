"""Supersampled type and drawing primitives retained from the first edition."""

from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
SIZE = 1024
SCALE = 2
PAPER = "#f5f0e5"
INK = "#172b32"
SUBTLE = "#475a5d"

FACES = {
    "display": "Lora-700.ttf",
    "regular": "Inter-400.ttf",
    "medium": "Inter-600.ttf",
    "bold": "Inter-700.ttf",
}


@lru_cache
def face(style, size):
    return ImageFont.truetype(str(ROOT / "fonts" / FACES[style]), size * SCALE)


class Canvas:
    def __init__(self):
        self.image = Image.new("RGB", (SIZE * SCALE, SIZE * SCALE), PAPER)
        self.draw = ImageDraw.Draw(self.image)

    def box(self, x, y, w, h, fill):
        self.draw.rectangle(tuple(round(p * SCALE) for p in (x, y, x + w - 0.5, y + h - 0.5)), fill=fill)

    def line(self, coords, color, weight=1):
        self.draw.line(
            tuple(round(v * SCALE) for v in coords), fill=color, width=max(1, round(weight * SCALE)),
            joint="curve",
        )

    def shape(self, points, color):
        self.draw.polygon([(round(x * SCALE), round(y * SCALE)) for x, y in points], fill=color)

    def ellipse(self, coords, fill=None, outline=None, weight=1):
        self.draw.ellipse(tuple(round(p * SCALE) for p in coords), fill=fill, outline=outline,
                          width=max(1, round(weight * SCALE)))

    def arc(self, coords, start, end, color, weight=1):
        self.draw.arc(tuple(round(p * SCALE) for p in coords), start, end, fill=color,
                      width=max(1, round(weight * SCALE)))

    def width(self, text, size, style):
        return self.draw.textlength(text, font=face(style, size)) / SCALE

    def text(self, x, y, text, size, style="regular", color=INK, anchor="lt"):
        self.draw.text((round(x * SCALE), round(y * SCALE)), text, font=face(style, size),
                       fill=color, anchor=anchor)

    def label(self, x, y, text, color=SUBTLE, size=12, tracking=1.45):
        for char in text:
            self.text(x, y, char, size, "bold", color)
            x += self.width(char, size, "bold") + tracking

    def fit(self, x, y, text, width, preferred, minimum, style="bold", color=INK):
        for size in range(preferred, minimum - 1, -1):
            if self.width(text, size, style) <= width:
                self.text(x, y, text, size, style, color)
                return
        raise ValueError(f"Text exceeds its measure at {minimum}px: {text!r}")

    def wrapped(self, text, width, size, style):
        lines = []
        current = ""
        for word in text.split():
            merged = f"{current} {word}" if current else word
            if current and self.width(merged, size, style) > width:
                lines.append(current)
                current = word
            else:
                current = merged
        if current:
            lines.append(current)
        return lines

    def paragraph(self, x, y, text, width, preferred, minimum, max_lines, leading, style="regular", color=INK):
        for size in range(preferred, minimum - 1, -1):
            lines = self.wrapped(text, width, size, style)
            if len(lines) <= max_lines and all(self.width(line, size, style) <= width for line in lines):
                for i, line in enumerate(lines):
                    self.text(x, y + i * leading, line, size, style, color)
                return len(lines)
        raise ValueError(f"Paragraph exceeds its measure at {minimum}px: {text!r}")

