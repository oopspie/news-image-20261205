#!/usr/bin/env python3
"""Draw the 5 December 2026 front page: 30 verified stories, winner-style layout.

Layout (1024x1024, newspaper front page):
  masthead + date, UTC timeline strip, numbers bar, 3 illustrated leads,
  10 picture stories in two rows, world map + 17 briefs, DATE CHECK footer.
All text is drawn from the STORIES data below; nothing is copied from the kit.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 46)
NAVY = (31, 52, 100)
NAVY_D = (24, 38, 74)
RED = (185, 28, 28)
RED_L = (214, 48, 49)
GOLD = (212, 160, 60)
TEAL = (15, 118, 110)
GRAY = (90, 90, 100)
LINE = (31, 52, 100)
SEA = (214, 228, 235)
LAND = (232, 222, 196)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, width, fill=INK, spacing=2, max_lines=None):
    x, y = xy
    lines = wrap(draw, text, fnt, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def tag(draw, x, y, text, fill=TEAL):
    """Small outlined tag like CONFIRMED - AP."""
    f = font(SANS_B, 8)
    tw = draw.textlength(text, font=f)
    pad = 4
    draw.rounded_rectangle([x, y, x + tw + pad * 2, y + 13], radius=2,
                           outline=fill, width=1)
    draw.text((x + pad, y + 2), text, font=f, fill=fill)
    return x + tw + pad * 2 + 4


# ---------------------------------------------------------------- data
LEADS = [
    dict(n=1, region="STRAIT OF HORMUZ", place="US - IRAN", tag="CONFIRMED - AP",
         art="jet",
         head="US jet down off Iran;\npilot rescued",
         body="An F-16 went down near the Strait of Hormuz on Friday. "
              "The pilot was picked up by a US drone boat off Oman."),
    dict(n=2, region="FUJIAN - CHINA", place="CHINA", tag="CONFIRMED - CCTV",
         art="tunnel",
         head="Truck fire in tunnel\nkills 26 in China",
         body="A truck carrying plastic goods caught fire inside a "
              "highway tunnel in Fujian. At least 26 people were killed."),
    dict(n=3, region="REKO DIQ - PAKISTAN", place="PAKISTAN", tag="CONFIRMED - REUTERS",
         art="mine",
         head="Militants seize 30\nhostages at mine",
         body="Baloch separatists stormed the Reko Diq copper-gold "
              "mine early on Saturday, taking over 20 workers hostage."),
]

PICS = [
    dict(n=4, region="WASHINGTON", place="US - POLITICS", tag="CONFIRMED - AP", art="house",
         head="Trump names Waltz\npress secretary",
         body="UN ambassador Mike Waltz takes the podium on 1 January."),
    dict(n=5, region="FARASAN", place="YEMEN - SAUDI", tag="REPORTED - PRESS", art="missile",
         head="Houthis hit Saudi\npier with missile",
         body="A ballistic missile struck a floating pier at Farasan Port."),
    dict(n=6, region="MARKETS", place="CRYPTO", tag="CONFIRMED - DATA", art="chart",
         head="Bitcoin crashes\nto $42,000",
         body="$400bn of crypto value wiped out in two days."),
    dict(n=7, region="WALL STREET", place="US - TECH", tag="CONFIRMED - SEC", art="chip",
         head="Nvidia delays filing\nas Huang probed",
         body="Quarterly filing postponed amid an inquiry into the CEO."),
    dict(n=8, region="FLORIDA", place="US - RUSSIA", tag="CONFIRMED - AP", art="summit",
         head="Putin to skip\nFlorida G20",
         body="Trump says Russia will send a top official instead."),
    dict(n=9, region="BRUSSELS", place="INDIA - EU", tag="CONFIRMED - PRESS", art="flags",
         head="India-EU trade deal\nin about 10 days",
         body="PM Modi to travel for the historic signing."),
    dict(n=10, region="TUNISIA", place="MEDITERRANEAN", tag="CONFIRMED - AP", art="boat",
         head="23 migrants dead\noff Tunisia",
         body="Four children among the dead, coast guard says."),
    dict(n=11, region="FORT HOOD", place="US - JUSTICE", tag="CONFIRMED - AP", art="gavel",
         head="Fort Hood shooter\nfaces execution",
         body="Nidal Hasan is scheduled to be put to death on Saturday."),
    dict(n=12, region="TOKYO", place="JAPAN", tag="CONFIRMED - AFP", art="rings",
         head="Japan recognises\nsame-sex marriage",
         body="Court recognises marriages conducted overseas."),
    dict(n=13, region="ROME", place="UN - FOOD", tag="CONFIRMED - UN", art="wheat",
         head="UN food agency\nseeks $3bn",
         body="To help 80 million people grow their own food."),
]

BRIEFS = [
    (14, "TSMC", "US investment is $265bn, not $365bn as Trump said."),
    (15, "Gates", "AI is 'unlike any prior technology', he warns."),
    (16, "Goldman", "Nifty 50 to reach 28,500 by end-2027."),
    (17, "Brazil", "Court lets Discord livestreams resume."),
    (18, "Kennedy Center", "Judge lets Trump close it, not demolish it yet."),
    (19, "Seoul", "Ex-president's term cut over drone flights."),
    (20, "Europe", "Toughen cybersecurity against AI, leaders urge."),
    (21, "Vatican", "Report: nuns, friars abused by superiors."),
    (22, "Pacific", "US Coast Guard seizes 19,000 lb of cocaine."),
    (23, "Rome", "2,000-year-old marvel reopens to the public."),
    (24, "Argentina", "OECD cuts 2026 growth forecast to 0.8%."),
    (25, "Texas", "4 deputies hurt, suspect dead in standoff."),
    (26, "Arizona", "Trump touts AI-driven jobs after Nvidia week."),
    (27, "Cuba", "Plane drops leaflets over Havana, urging votes."),
    (28, "Paris/London", "Kremlin fake-call disinformation denounced."),
    (29, "Indonesia", "Bullying death exposes school crisis."),
    (30, "Gaza", "Hospitals warn fuel supplies nearly gone."),
]

TIMELINE = [
    ("00:30", "Reko Diq attack"),
    ("~04:00", "Fujian fire toll"),
    ("~08:00", "F-16 pilot rescued"),
    ("~12:00", "Waltz named"),
    ("~16:00", "Houthi pier strike"),
    ("21:00", "Wall St closes down"),
]

NUMBERS = [
    ("26", "dead in Fujian fire"),
    ("30", "hostages at mine"),
    ("$42,000", "Bitcoin low"),
    ("-2.37%", "Nasdaq fall"),
    ("$91.63", "Brent crude"),
    ("23", "migrants dead"),
]

DATE_CHECK = ("Every story on this page happened, or was first reported, on Saturday 5 December 2026.  "
              "Left out on purpose, first reported before Saturday: the Sarov blast (5 dead), the Kyiv mall "
              "missile, Bolton's six-month sentence, the US November jobs data, Kim's return to Pyongyang.  "
              "Not yet: the Reko Diq hostages freed; the F-16 friendly-fire claim settled.")

# ---------------------------------------------------------------- art
def art_jet(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 58, 110))
    d.polygon([(x + 8, y + h - 26), (x + w - 8, y + h - 26), (x + w - 8, y + h - 8),
               (x + 8, y + h - 8)], fill=(24, 90, 140))
    for i in range(5):
        d.arc([x + 12 + i * 40, y + h - 30, x + 36 + i * 40, y + h - 10],
              200, 340, fill=(160, 200, 230), width=2)
    d.polygon([(x + w // 2 - 52, y + 34), (x + w // 2 + 8, y + 26), (x + w // 2 + 52, y + 34),
               (x + w // 2 + 8, y + 40)], fill=(210, 215, 225))
    d.polygon([(x + w // 2 + 52, y + 34), (x + w // 2 + 78, y + 30), (x + w // 2 + 78, y + 38),
               (x + w // 2 + 52, y + 38)], fill=(180, 185, 195))
    d.rectangle([x + w // 2 - 30, y + h - 40, x + w // 2 + 30, y + h - 28], fill=(230, 110, 40))
    d.rectangle([x + w // 2 - 18, y + h - 50, x + w // 2 + 18, y + h - 40], fill=(245, 245, 240))
    d.text((x + 8, y + 6), "F-16 DOWN", font=font(SANS_B, 11), fill=(255, 255, 255))


def art_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 52, 60))
    d.pieslice([x + w // 2 - 62, y + 6, x + w // 2 + 62, y + h + 30], 180, 360, fill=(24, 24, 30))
    d.arc([x + w // 2 - 62, y + 6, x + w // 2 + 62, y + h + 30], 180, 360, fill=(150, 150, 160), width=3)
    for cx, cy, s, c in [(x + w // 2 - 18, y + h - 44, 26, (255, 140, 0)),
                         (x + w // 2 + 6, y + h - 52, 34, (255, 90, 0)),
                         (x + w // 2 + 26, y + h - 40, 20, (255, 200, 60))]:
        d.polygon([(cx - s // 2, cy), (cx, cy - s), (cx + s // 2, cy)], fill=c)
    d.ellipse([x + w // 2 - 34, y + 2, x + w // 2 - 6, y + 20], fill=(120, 120, 130))
    d.ellipse([x + w // 2 + 8, y + 0, x + w // 2 + 36, y + 18], fill=(140, 140, 150))
    d.text((x + 8, y + h - 18), "TUNNEL FIRE", font=font(SANS_B, 11), fill=(255, 255, 255))


def art_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 196, 150))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(190, 158, 110))
    d.polygon([(x + 20, y + h - 26), (x + 20, y + 22), (x + 52, y + 22), (x + 52, y + h - 26)],
              fill=(120, 90, 60))
    d.polygon([(x + 14, y + 22), (x + 58, y + 22), (x + 36, y + 8)], fill=(90, 66, 44))
    d.rectangle([x + 70, y + 46, x + 130, y + h - 26], fill=(150, 116, 78))
    d.rectangle([x + 140, y + 60, x + 180, y + h - 26], fill=(168, 132, 90))
    d.ellipse([x + w - 46, y + 8, x + w - 14, y + 40], fill=(255, 214, 120))
    d.text((x + 8, y + h - 18), "REKO DIQ", font=font(SANS_B, 11), fill=(90, 60, 30))


def art_house(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 236, 242))
    d.polygon([(x + w // 2 - 46, y + 6), (x + w // 2 + 46, y + 6), (x + w // 2, y - 6)], fill=(90, 90, 100))
    d.rectangle([x + w // 2 - 46, y + 6, x + w // 2 + 46, y + 34], fill=(250, 250, 245))
    for cx in range(x + w // 2 - 36, x + w // 2 + 40, 18):
        d.rectangle([cx, y + 12, cx + 7, y + 30], fill=(200, 200, 195))
    d.rectangle([x + w // 2 - 52, y + 34, x + w // 2 + 52, y + 42], fill=(220, 220, 214))
    d.text((x + 6, y + 4), "WALTZ", font=font(SANS_B, 9), fill=NAVY)


def art_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 70, 110))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(24, 90, 140))
    d.polygon([(x + 20, y + 26), (x + 44, y + 14), (x + 52, y + 22), (x + 30, y + 34)], fill=(220, 220, 225))
    d.polygon([(x + 20, y + 26), (x + 8, y + 22), (x + 10, y + 30)], fill=(255, 120, 0))
    d.polygon([(x + 8, y + 22), (x + 2, y + 20), (x + 4, y + 28)], fill=(255, 200, 60))
    d.rectangle([x + w - 46, y + h - 26, x + w - 10, y + h - 16], fill=(180, 120, 60))
    d.text((x + 6, y + 4), "PIER HIT", font=font(SANS_B, 9), fill=(255, 255, 255))


def art_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 40))
    pts = [(x + 8, y + 10), (x + 30, y + 14), (x + 52, y + 12), (x + 74, y + 22),
           (x + 96, y + 20), (x + 118, y + 30), (x + 140, y + 28), (x + 162, y + 40)]
    d.line(pts, fill=(230, 60, 60), width=3)
    d.text((x + 6, y + h - 16), "$42,000", font=font(SANS_B, 11), fill=(255, 90, 90))


def art_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 52))
    d.rectangle([x + w // 2 - 26, y + 6, x + w // 2 + 26, y + h - 8], fill=(60, 70, 100),
                outline=(140, 160, 200), width=2)
    for i in range(4):
        d.line([x + w // 2 - 26, y + 14 + i * 9, x + w // 2 - 34, y + 14 + i * 9],
               fill=(140, 160, 200), width=2)
        d.line([x + w // 2 + 26, y + 14 + i * 9, x + w // 2 + 34, y + 14 + i * 9],
               fill=(140, 160, 200), width=2)
    d.text((x + w // 2 - 14, y + 14), "NVDA", font=font(SANS_B, 10), fill=(255, 255, 255))


def art_summit(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    d.rectangle([x + 8, y + 8, x + 34, y + 22], fill=(185, 28, 28))
    d.rectangle([x + 8, y + 8, x + 34, y + 13], fill=(255, 255, 255))
    d.rectangle([x + 8, y + 17, x + 34, y + 22], fill=(30, 60, 140))
    d.rectangle([x + w - 34, y + 8, x + w - 8, y + 22], fill=(200, 200, 200))
    d.rectangle([x + w - 34, y + 8, x + w - 8, y + 13], fill=(255, 255, 255))
    d.rectangle([x + w - 34, y + 17, x + w - 8, y + 22], fill=(185, 28, 28))
    d.rectangle([x + 20, y + 30, x + w - 20, y + 38], fill=(120, 90, 60))


def art_flags(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 238, 228))
    d.rectangle([x + 10, y + 10, x + 70, y + 34], fill=(255, 153, 51))
    d.rectangle([x + 10, y + 18, x + 70, y + 26], fill=(255, 255, 255))
    d.rectangle([x + 10, y + 26, x + 70, y + 34], fill=(19, 136, 8))
    d.ellipse([x + 100, y + 8, x + 160, y + 36], fill=(0, 51, 153))
    for i in range(8):
        import math
        a = i * math.pi / 4
        d.ellipse([x + 130 + 20 * math.cos(a) - 2, y + 22 + 10 * math.sin(a) - 2,
                   x + 130 + 20 * math.cos(a) + 2, y + 22 + 10 * math.sin(a) + 2],
                  fill=(255, 204, 0))


def art_boat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 222, 235))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(40, 110, 160))
    d.polygon([(x + 60, y + 14), (x + 60, y + h - 18), (x + 120, y + h - 18)], fill=(120, 80, 50))
    d.polygon([(x + 66, y + 18), (x + 66, y + 34), (x + 96, y + 34)], fill=(240, 240, 235))
    d.text((x + 6, y + 4), "23 DEAD", font=font(SANS_B, 9), fill=NAVY)


def art_gavel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 220))
    d.rectangle([x + 30, y + 10, x + 110, y + 22], fill=(120, 85, 50), outline=(90, 60, 35), width=1)
    d.rectangle([x + 60, y + 22, x + 70, y + 36], fill=(100, 70, 40))
    d.rectangle([x + 40, y + 36, x + 92, y + 42], fill=(150, 110, 70))
    d.text((x + 52, y + 6), "SENTENCE", font=font(SANS_B, 8), fill=INK)


def art_rings(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 238, 232))
    d.ellipse([x + 52, y + 6, x + 92, y + 40], outline=(212, 160, 60), width=5)
    d.ellipse([x + 82, y + 6, x + 122, y + 40], outline=(180, 180, 190), width=5)


def art_wheat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(242, 238, 220))
    for cx in (70, 90, 110):
        d.line([x + cx, y + 44, x + cx, y + 12], fill=(150, 120, 50), width=2)
        for k in range(3):
            d.ellipse([x + cx - 8, y + 12 + k * 9, x + cx - 2, y + 20 + k * 9], fill=(212, 160, 60))
            d.ellipse([x + cx + 2, y + 12 + k * 9, x + cx + 8, y + 20 + k * 9], fill=(190, 140, 50))
    d.text((x + 60, y + 2), "$3BN", font=font(SANS_B, 9), fill=NAVY)


ART = {"jet": art_jet, "tunnel": art_tunnel, "mine": art_mine, "house": art_house,
       "missile": art_missile, "chart": art_chart, "chip": art_chip, "summit": art_summit,
       "flags": art_flags, "boat": art_boat, "gavel": art_gavel, "rings": art_rings,
       "wheat": art_wheat}

# ---------------------------------------------------------------- map
def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA, outline=NAVY, width=1)
    # rough continents
    d.polygon([(x + 18, y + 28), (x + 62, y + 16), (x + 96, y + 26), (x + 88, y + 52),
               (x + 66, y + 66), (x + 40, y + 62), (x + 16, y + 46)], fill=LAND)          # N America
    d.polygon([(x + 66, y + 78), (x + 92, y + 76), (x + 96, y + 108), (x + 80, y + 138),
               (x + 66, y + 118)], fill=LAND)                                              # S America
    d.polygon([(x + 138, y + 22), (x + 168, y + 16), (x + 176, y + 38), (x + 156, y + 52),
               (x + 138, y + 42)], fill=LAND)                                              # Europe
    d.polygon([(x + 142, y + 58), (x + 178, y + 56), (x + 188, y + 84), (x + 172, y + 118),
               (x + 152, y + 100)], fill=LAND)                                             # Africa
    d.polygon([(x + 182, y + 18), (x + 252, y + 12), (x + 272, y + 34), (x + 258, y + 62),
               (x + 220, y + 66), (x + 192, y + 48)], fill=LAND)                           # Asia
    d.polygon([(x + 240, y + 128), (x + 268, y + 126), (x + 272, y + 142), (x + 246, y + 146)],
              fill=LAND)                                                                    # Australia
    pins = {1: (218, 42), 2: (256, 38), 3: (230, 54), 4: (42, 28), 5: (202, 60),
            6: (140, 34), 7: (60, 32), 8: (58, 52), 9: (148, 22), 10: (158, 46),
            11: (36, 48), 12: (270, 28), 13: (68, 44)}
    for n, (px, py) in pins.items():
        d.ellipse([x + px - 6, y + py - 6, x + px + 6, y + py + 6], fill=RED, outline=(255, 255, 255), width=1)
        d.text((x + px - 3, y + py - 5), str(n), font=font(SANS_B, 8), fill=(255, 255, 255))


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([4, 4, W - 5, H - 5], outline=NAVY, width=3)

    # masthead
    d.text((16, 12), "THE WORLD ON ONE PAGE", font=font(SANS_B, 12), fill=RED)
    d.text((W - 16 - d.textlength("30 STORIES \u00b7 6 REGIONS \u00b7 ALL FROM THIS SATURDAY",
                                  font=font(SANS_B, 12)), 12),
           "30 STORIES \u00b7 6 REGIONS \u00b7 ALL FROM THIS SATURDAY",
           font=font(SANS_B, 12), fill=INK)
    d.text((W // 2 - d.textlength("Saturday 5 December 2026", font=font(SERIF, 46)) // 2, 30),
           "Saturday 5 December 2026", font=font(SERIF, 46), fill=INK)
    d.line([16, 84, W - 16, 84], fill=NAVY, width=2)

    # UTC timeline strip
    y0 = 90
    d.rectangle([16, y0, 118, y0 + 30], fill=RED)
    d.text((24, y0 + 3), "THE DAY", font=font(SANS_B, 11), fill=(255, 255, 255))
    d.text((24, y0 + 16), "IN UTC", font=font(SANS_B, 11), fill=(255, 255, 255))
    cw = (W - 32 - 102) // 6
    for i, (t, label) in enumerate(TIMELINE):
        cx = 118 + i * cw
        d.text((cx + 6, y0 + 2), t, font=font(SANS_B, 11), fill=RED)
        draw_wrapped(d, (cx + 6, y0 + 16), label, font(SANS, 9), cw - 10, spacing=0, max_lines=1)
        if i:
            d.line([cx, y0 + 4, cx, y0 + 26], fill=(200, 200, 200), width=1)
    d.line([16, y0 + 30, W - 16, y0 + 30], fill=NAVY, width=1)

    # numbers bar
    y0 = 126
    d.rectangle([16, y0, 118, y0 + 30], fill=NAVY)
    d.text((24, y0 + 3), "THE DAY", font=font(SANS_B, 11), fill=(255, 255, 255))
    d.text((24, y0 + 16), "IN NUMBERS", font=font(SANS_B, 11), fill=(255, 255, 255))
    for i, (v, label) in enumerate(NUMBERS):
        cx = 118 + i * cw
        d.text((cx + 6, y0 + 2), v, font=font(SANS_B, 14), fill=INK)
        draw_wrapped(d, (cx + 6, y0 + 18), label, font(SANS, 8), cw - 10, spacing=0, max_lines=1)
        if i:
            d.line([cx, y0 + 4, cx, y0 + 26], fill=(200, 200, 200), width=1)
    d.line([16, y0 + 30, W - 16, y0 + 30], fill=NAVY, width=1)

    # leads
    y0 = 164
    lw = (W - 32 - 2 * 12) // 3
    for i, L in enumerate(LEADS):
        x = 16 + i * (lw + 12)
        d.rectangle([x, y0, x + lw, y0 + 210], outline=NAVY, width=1)
        ART[L["art"]](d, x + 1, y0 + 1, lw - 2, 104)
        d.text((x + 6, y0 + 112), f"{L['n']}", font=font(SANS_B, 12), fill=RED)
        d.text((x + 22, y0 + 112), L["region"], font=font(SANS_B, 10), fill=RED)
        tag(d, x + lw - 118, y0 + 111, L["tag"])
        yy = y0 + 128
        for ln in L["head"].split("\n"):
            d.text((x + 6, yy), ln, font=font(SERIF, 19), fill=INK)
            yy += 23
        draw_wrapped(d, (x + 6, yy + 2), L["body"], font(SANS, 10), lw - 12, spacing=1, max_lines=2)

    # picture stories: 2 rows x 5
    y0 = 384
    pw = (W - 32 - 4 * 8) // 5
    ph = 108
    for idx, P in enumerate(PICS):
        r, c = divmod(idx, 5)
        x = 16 + c * (pw + 8)
        y = y0 + r * (ph + 8)
        d.rectangle([x, y, x + pw, y + ph], outline=NAVY, width=1)
        ART[P["art"]](d, x + 1, y + 1, pw - 2, 44)
        d.text((x + 5, y + 48), f"{P['n']}", font=font(SANS_B, 10), fill=RED)
        d.text((x + 20, y + 48), P["region"], font=font(SANS_B, 8), fill=RED)
        tag(d, x + pw - 92, y + 47, P["tag"])
        yy = y + 62
        for ln in P["head"].split("\n"):
            d.text((x + 5, yy), ln, font=font(SANS_B, 11), fill=INK)
            yy += 13
        draw_wrapped(d, (x + 5, yy + 1), P["body"], font(SANS, 8), pw - 10, spacing=0, max_lines=2)

    # bottom: map + briefs
    y0 = 616
    mw = 296
    d.text((16, y0), "WHERE IT HAPPENED", font=font(SANS_B, 11), fill=RED)
    draw_map(d, 16, y0 + 16, mw, 168)
    d.text((16, y0 + 190), "Asia 8  \u00b7  Americas 11  \u00b7  Europe 4",
           font=font(SANS_B, 9), fill=INK)
    d.text((16, y0 + 202), "Middle East 3  \u00b7  Africa 1  \u00b7  Global 3",
           font=font(SANS_B, 9), fill=INK)
    d.text((16, y0 + 220), "Pins 1-13 are the picture stories above.",
           font=font(SANS, 8), fill=GRAY)

    bx = 16 + mw + 14
    bw = W - 16 - bx
    d.text((bx, y0), "ALSO ON SATURDAY 5 DECEMBER \u2014 17 BRIEFS",
           font=font(SANS_B, 11), fill=RED)
    colw = (bw - 12) // 2
    for j, (n, place, text) in enumerate(BRIEFS):
        col, row = divmod(j, 9)
        x = bx + col * (colw + 12)
        yy = y0 + 18 + row * 25
        d.ellipse([x, yy + 1, x + 13, yy + 14], fill=TEAL)
        d.text((x + 3, yy + 2), str(n), font=font(SANS_B, 8), fill=(255, 255, 255))
        draw_wrapped(d, (x + 17, yy), f"{place}: {text}", font(SANS, 9), colw - 17,
                     spacing=0, max_lines=2)

    # DATE CHECK footer
    y0 = 856
    d.rectangle([16, y0, W - 16, y0 + 62], outline=RED, width=1)
    d.rectangle([16, y0, 108, y0 + 62], fill=RED)
    d.text((24, y0 + 20), "DATE CHECK", font=font(SANS_B, 11), fill=(255, 255, 255))
    draw_wrapped(d, (116, y0 + 5), DATE_CHECK, font(SANS, 9), W - 16 - 116 - 8, spacing=1)

    # legend
    y0 = 926
    d.text((16, y0), "CONFIRMED = on the record   \u00b7   REPORTED = news report   \u00b7   "
                     "CLAIM = one side's account   \u00b7   FORECAST = forecast",
           font=font(SANS, 8), fill=GRAY)
    d.text((16, y0 + 13), "All stories first reported Saturday 5 December 2026. "
                          "Sources: AP, Reuters, AFP, WION, CCTV, UN News. Drawings: original.",
           font=font(SANS, 8), fill=GRAY)
    d.text((W - 16 - d.textlength("THE WORLD TODAY", font=font(SANS_B, 9)), y0 + 26),
           "THE WORLD TODAY", font=font(SANS_B, 9), fill=NAVY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
