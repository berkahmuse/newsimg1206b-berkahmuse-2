#!/usr/bin/env python3
"""Draw entry.png: a dark 'Sunday Wire' news wall for 6 December 2026."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (13, 21, 38)
CARD = (22, 34, 56)
CARD2 = (27, 42, 68)
INK = (240, 244, 250)
MUT = (168, 182, 205)
RED = (232, 64, 64)
AMBER = (245, 176, 65)
TEAL = (64, 200, 190)
DATE = "6 Dec 2026"

SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SERIFB = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, width, leading):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def card(draw, box, kicker, headline, body, source, accent):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, 14, fill=CARD, outline=(52, 72, 105), width=2)
    draw.rounded_rectangle((x0, y0, x0 + 10, y1), 5, fill=accent)
    draw.text((x0 + 24, y0 + 12), kicker.upper(), font=font(BOLD, 13), fill=accent)
    tag = f"{source}  •  {DATE}"
    draw.text((x1 - 18 - draw.textlength(tag, font=font(BOLD, 12)), y0 + 12),
              tag, font=font(BOLD, 12), fill=(140, 160, 190))
    y = text_block(draw, (x0 + 24, y0 + 32), headline, font(BOLD, 20), INK, x1 - x0 - 44, 22)
    text_block(draw, (x0 + 24, y + 3), body, font(SANS, 15), MUT, x1 - x0 - 44, 18)


def lead_scene(draw, box):
    """Flat Balochistan mine scene: ochre hills, headframe, rescue lights."""
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, 12, fill=(58, 74, 102))
    draw.rectangle((x0, y0 + 70, x1, y1), fill=(196, 138, 78))
    draw.polygon([(x0, y1), (x0 + 190, y0 + 34), (x0 + 360, y1)], fill=(150, 98, 58))
    draw.polygon([(x0 + 250, y1), (x0 + 470, y0 + 18), (x1, y1)], fill=(120, 76, 46))
    # mine headframe
    cx = x0 + 430
    draw.line([(cx - 42, y1 - 8), (cx, y0 + 42), (cx + 42, y1 - 8)], fill=(30, 30, 36), width=7)
    draw.line([(cx - 30, y1 - 44), (cx + 30, y1 - 44)], fill=(30, 30, 36), width=5)
    draw.ellipse((cx - 13, y0 + 34, cx + 13, y0 + 60), outline=(30, 30, 36), width=5)
    # camp blocks and lights
    for i in range(5):
        bx = x0 + 36 + i * 62
        draw.rectangle((bx, y1 - 42, bx + 46, y1 - 10), fill=(238, 230, 214))
        draw.rectangle((bx + 8, y1 - 32, bx + 20, y1 - 20), fill=AMBER)
    draw.ellipse((x1 - 92, y0 + 16, x1 - 48, y0 + 60), fill=(250, 214, 120))


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # masthead
    d.text((28, 18), "THE SUNDAY WIRE", font=font(SERIFB, 46), fill=INK)
    d.text((30, 70), "World news reported into Sunday 6 December 2026", font=font(SANS, 18), fill=MUT)
    d.rounded_rectangle((742, 24, 996, 82), 10, fill=RED)
    d.text((762, 36), "SUN 6 DEC 2026", font=font(BOLD, 26), fill=(255, 255, 255))
    d.rectangle((28, 100, 996, 105), fill=RED)

    # lead story
    d.rounded_rectangle((28, 120, 648, 492), 16, fill=CARD2, outline=(70, 92, 128), width=2)
    lead_scene(d, (44, 136, 632, 306))
    d.text((48, 318), "PAKISTAN  •  LEAD STORY", font=font(BOLD, 15), fill=AMBER)
    y = text_block(d, (48, 340), "Eight hostages killed at Reko Diq mine; attackers dead",
                   font(BOLD, 29), INK, 580, 34)
    text_block(d, (48, y + 2),
               "An Australian and two South Africans were among eight killed at Barrick's "
               "Balochistan copper-gold camp; officials said all attackers died.",
               font(SANS, 17), MUT, 580, 22)
    d.text((48, 460), f"AP / CNN  •  {DATE}", font=font(BOLD, 14), fill=(150, 170, 200))

    # right rail
    card(d, (664, 120, 996, 240), "Ukraine",
         "Drone hits families by Zaporizhzhia tree",
         "Five were injured, including a girl aged two and her baby brother.",
         "Sky News", RED)
    card(d, (664, 248, 996, 368), "China",
         "Tunnel fire kills 26 in Fujian",
         "A burning semi-trailer filled the Jikeng tunnel with smoke, trapping a bus.",
         "Xinhua", AMBER)
    card(d, (664, 376, 996, 492), "Strait of Hormuz",
         "US F-16 crashes; pilot rescued",
         "A drone boat helped recover the pilot off Oman after the jet went down.",
         "AP", TEAL)

    # bottom grid
    card(d, (28, 504, 512, 648), "Ukraine war",
         "MI6 chief: 600,000 Russian troops killed",
         "Blaise Metreweli told the Doha Forum Russia had taken just 0.3% of Ukrainian "
         "territory this year, and warned AI could bring 'unprecedented danger'.",
         "Reuters / CNN", TEAL)
    card(d, (528, 504, 996, 648), "Gaza",
         "Winter floods swamp tent camps again",
         "Heavy rain flooded some 22,000 makeshift tents; the UN chief urged Israel to "
         "remove obstacles to aid as disease risks rose.",
         "Al Jazeera / UN", AMBER)
    card(d, (28, 660, 512, 804), "United States",
         "Fort Hood shooter executed by firing squad",
         "Nidal Hasan, who killed 13 in 2009, was executed at the Texas base he attacked.",
         "AP", RED)
    card(d, (528, 660, 996, 804), "Sport  •  Australia",
         "Sixers win WBBL final by one wicket",
         "Sydney chased 124 with one ball to spare against Perth; captain Ashleigh "
         "Gardner took three wickets and top-scored with 40.",
         "cricket.com.au", TEAL)

    # ticker
    d.rounded_rectangle((28, 816, 996, 996), 16, fill=(245, 240, 228))
    d.text((48, 830), "ALSO REPORTED INTO SUNDAY", font=font(BOLD, 16), fill=RED)
    ticker = [
        ("AFRICA", "Ghana and South Africa edge closer to 2027 Women's World Cup places.", "Reuters"),
        ("USA", "Luigi Mangione says he is 'not a hero' and apologises for CEO killing.", "AP"),
        ("JAPAN", "EVs top 5% of new-car sales for the first time as subsidies near their end.", "Nikkei Asia"),
    ]
    y = 862
    for kick, line, src in ticker:
        d.text((48, y), kick, font=font(BOLD, 15), fill=(120, 60, 20))
        d.text((150, y - 2), line, font=font(SANS, 17), fill=(32, 36, 44))
        d.text((150, y + 22), f"{src}  •  {DATE}", font=font(BOLD, 12), fill=(110, 110, 110))
        y += 42
    img.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
