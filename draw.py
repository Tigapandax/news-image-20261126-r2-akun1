"""Paint the Thursday 26 November 2026 evening edition as entry.png.

Build-time only: run this file once to paint the poster. The entry
itself is shipped by ``main.py``, which only copies the finished
image into the harness output directory.

The page is a light-paper evening edition: a masthead, one big
feature panel on the Cairo tanker blaze beside a stacked Gulf
column, a full-width Europe band on the collapsed budget summit,
four short columns, an "also today" strip and a credit line.
Stories are data below; the ``EveningPage`` class turns them
into ink.
"""

from __future__ import annotations

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
EDGE = 34
GAP = 16

PAPER = (250, 246, 236)
PANEL = (255, 253, 247)
PANEL_DARK = (31, 41, 58)
INK = (24, 30, 42)
SOFT = (74, 82, 100)
RED = (172, 32, 40)
TEAL = (18, 96, 92)
GOLD = (176, 132, 52)
RULE = (198, 186, 162)
FAINT = (120, 112, 96)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"

FEATURE = {
    "kicker": "LEAD  •  CAIRO, EGYPT",
    "headline": "Tanker blaze on Cairo ring road kills 31",
    "body": ("A fuel tanker overturned and exploded on the capital's "
             "ring road, charring 27 vehicles. Prosecutors ordered "
             "the 21-year-old driver held; Egypt's health minister "
             "visited the injured in hospital."),
    "fact": "31 DEAD  •  27 VEHICLES BURNED",
}

GULF = [
    ("GULF  •  KUWAIT",
     "Iran denies Kuwait drone strike",
     "Tehran denies any role in the attack that killed two Italian "
     "technicians."),
    ("GULF  •  SAUDI ARABIA",
     "Houthis hit Aramco refinery in Jazan",
     "One Nepali worker killed; the coalition hit back at 50 Houthi "
     "targets."),
]

BAND = {
    "kicker": "EUROPE  •  BRUSSELS",
    "headline": "EU budget summit ends a day early with no deal",
    "body": ("Leaders broke off after one day instead of two, with no "
             "agreement on the 2028–2034 budget and no decision on a "
             "€45 billion loan for Ukraine until December."),
}

MINIS = [
    ("NEW ZEALAND",
     "Hung parliament in Wellington",
     "Final count leaves Luxon's coalition on 65 of 130 seats — "
     "one short of a majority."),
    ("UNITED STATES",
     "Thanksgiving storm cuts power",
     "More than 980,000 homes dark; the Macy's parade is postponed "
     "for the first time in 100 years."),
    ("GAZA",
     "Day's toll in Gaza rises to 10",
     "Five strikes and a shooting kill ten despite a year-old "
     "ceasefire; a Hamas official among the dead."),
    ("ARGENTINA",
     "Milei wins central-bank vote",
     "Deputies vote 141–0 to bar the central bank from printing "
     "money to fund government spending."),
]

STRIP = ("Dow tops 50,000 for the first time  •  AFP hit by a cyberattack, "
         "client platform offline  •  China launches Shenzhou-24 with a "
         "Pakistani astronaut  •  Guinea-Bissau junta pushes elections to "
         "2028  •  Congo Ebola cases pass 12,000  •  Bogor mine flood: 13 "
         "dead, 13 missing  •  UK net migration falls to 77,000")

CREDIT = "Painted by an AI agent from public news wires  •  26 November 2026"


def _face(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def serif_b(size: int) -> ImageFont.FreeTypeFont:
    return _face("DejaVuSerif-Bold.ttf", size)


def sans(size: int) -> ImageFont.FreeTypeFont:
    return _face("DejaVuSans.ttf", size)


def sans_b(size: int) -> ImageFont.FreeTypeFont:
    return _face("DejaVuSans-Bold.ttf", size)


class EveningPage:
    """Paints the whole evening edition, top to bottom."""

    def __init__(self) -> None:
        self.img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
        self.pen = ImageDraw.Draw(self.img)
        self.y = 0

    def _wrap(self, text: str, font: ImageFont.FreeTypeFont,
              width: int) -> list[str]:
        lines: list[str] = []
        cur = ""
        for word in text.split():
            trial = f"{cur} {word}".strip()
            if self.pen.textlength(trial, font=font) <= width or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

    def _block(self, x: int, y: int, text: str,
               font: ImageFont.FreeTypeFont, fill: tuple[int, int, int],
               width: int, leading: int) -> int:
        for line in self._wrap(text, font, width):
            self.pen.text((x, y), line, font=font, fill=fill)
            y += leading
        return y

    def _hline(self, y: int, fill: tuple[int, int, int],
               width: int = 2) -> None:
        self.pen.line([(EDGE, y), (PAGE_W - EDGE, y)], fill=fill,
                      width=width)

    def masthead(self) -> None:
        y = 26
        self._hline(y, GOLD, 4)
        y += 16
        title = "THE WORLD — EVENING EDITION"
        font = serif_b(44)
        w = int(self.pen.textlength(title, font=font))
        self.pen.text(((PAGE_W - w) // 2, y), title, font=font, fill=INK)
        y += 58
        date = "THURSDAY, 26 NOVEMBER 2026  •  ONE DAY, ONE PLANET"
        dfont = sans(18)
        dw = int(self.pen.textlength(date, font=dfont))
        self.pen.text(((PAGE_W - dw) // 2, y), date, font=dfont, fill=RED)
        y += 32
        self._hline(y, GOLD, 2)
        self.y = y + 16

    def feature_row(self) -> None:
        """Big Cairo feature left, two Gulf panels stacked right."""
        top = self.y
        height = 296
        feat_w = 588
        side_x = EDGE + feat_w + GAP
        side_w = PAGE_W - EDGE - side_x
        # Feature panel.
        self.pen.rounded_rectangle(
            [EDGE, top, EDGE + feat_w, top + height], radius=10,
            fill=PANEL, outline=RULE, width=1)
        x = EDGE + 24
        inner = feat_w - 48
        cy = top + 20
        self.pen.text((x, cy), FEATURE["kicker"], font=sans_b(15),
                      fill=RED)
        cy += 28
        cy = self._block(x, cy, FEATURE["headline"], serif_b(33), INK,
                         inner, 40)
        cy = self._block(x, cy + 8, FEATURE["body"], sans(19), SOFT,
                         inner, 26)
        self.pen.text((x, top + height - 34), FEATURE["fact"],
                      font=sans_b(16), fill=TEAL)
        # Gulf stack: two panels.
        half = (height - GAP) // 2
        for i, (kicker, head, body) in enumerate(GULF):
            gy = top + i * (half + GAP)
            self.pen.rounded_rectangle(
                [side_x, gy, side_x + side_w, gy + half], radius=10,
                fill=PANEL_DARK)
            gx = side_x + 20
            ginner = side_w - 40
            gy2 = gy + 16
            self.pen.text((gx, gy2), kicker, font=sans_b(13),
                          fill=(232, 178, 92))
            gy2 += 24
            gy2 = self._block(gx, gy2, head, serif_b(20),
                              (250, 248, 243), ginner, 25)
            self._block(gx, gy2 + 4, body, sans(14),
                        (205, 210, 220), ginner, 19)
        self.y = top + height

    def europe_band(self) -> None:
        """Full-width band on the collapsed EU budget summit."""
        top = self.y + GAP
        height = 118
        self.pen.rounded_rectangle(
            [EDGE, top, PAGE_W - EDGE, top + height], radius=10,
            fill=TEAL)
        x = EDGE + 24
        inner = PAGE_W - 2 * EDGE - 48
        cy = top + 16
        self.pen.text((x, cy), BAND["kicker"], font=sans_b(14),
                      fill=(232, 222, 190))
        cy += 24
        cy = self._block(x, cy, BAND["headline"], serif_b(26),
                         (255, 253, 247), inner, 32)
        self._block(x, cy + 2, BAND["body"], sans(16),
                    (214, 228, 224), inner, 21)
        self.y = top + height

    def mini_row(self) -> None:
        """Four short columns across the page."""
        top = self.y + GAP
        height = 176
        col_w = (PAGE_W - 2 * EDGE - 3 * GAP) // 4
        for i, (kicker, head, body) in enumerate(MINIS):
            x0 = EDGE + i * (col_w + GAP)
            self.pen.rounded_rectangle(
                [x0, top, x0 + col_w, top + height], radius=8,
                fill=PANEL, outline=RULE, width=1)
            x = x0 + 16
            inner = col_w - 32
            cy = top + 14
            self.pen.text((x, cy), kicker, font=sans_b(13), fill=RED)
            cy += 22
            cy = self._block(x, cy, head, serif_b(18), INK, inner, 23)
            self._block(x, cy + 4, body, sans(14), SOFT, inner, 19)
        self.y = top + height

    def strip(self) -> None:
        """Gold-outlined strip with the day's remaining headlines."""
        top = self.y + GAP
        height = 110
        self.pen.rounded_rectangle(
            [EDGE, top, PAGE_W - EDGE, top + height], radius=8,
            outline=GOLD, width=2)
        label = "ALSO TODAY  —  "
        font = sans_b(16)
        x = EDGE + 18
        self.pen.text((x, top + 14), label, font=font, fill=GOLD)
        x += int(self.pen.textlength(label, font=font))
        self._block(x, top + 14, STRIP, sans(16), INK,
                    PAGE_W - EDGE - 18 - x, 21)
        self.y = top + height

    def credit(self) -> None:
        font = sans(14)
        w = int(self.pen.textlength(CREDIT, font=font))
        self.pen.text(((PAGE_W - w) // 2, self.y + 16), CREDIT,
                      font=font, fill=FAINT)

    def render(self) -> Image.Image:
        self.masthead()
        self.feature_row()
        self.europe_band()
        self.mini_row()
        self.strip()
        self.credit()
        return self.img


def paint() -> Path:
    """Paint the poster beside this file; return its path."""
    poster = EveningPage().render()
    out_path = Path(__file__).resolve().parent / "entry.png"
    poster.save(out_path, format="PNG", optimize=True)
    size = out_path.stat().st_size
    print(f"poster saved: {out_path} "
          f"({poster.width}x{poster.height}, {size} bytes)")
    return out_path


if __name__ == "__main__":
    paint()
