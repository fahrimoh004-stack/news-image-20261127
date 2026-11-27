# News Image 27 November 2026 — draws the 1024x1024 newspaper front page.
# Same layout as the 26 Nov entry (masthead, lead story, 2x2 grid, footer).
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 243, 232)
INK = (20, 20, 20)
RED = (165, 20, 25)
GREY = (90, 85, 75)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(draw, x, y, text, fnt, width, leading):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=INK)
        y += leading
    return y

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
M = 48
X1 = W - M

# Masthead
d.text((M, 28), "THE WORLD TODAY", font=font(SERIF_B, 78), fill=INK)
d.text((M, 122), "WORLD NEWS  \u2022  FRIDAY, 27 NOVEMBER 2026", font=font(SANS_B, 24), fill=RED)
d.line([(M, 162), (X1, 162)], fill=INK, width=3)
d.line([(M, 168), (X1, 168)], fill=INK, width=1)

# Lead story
y = 186
d.text((M, y), "LEAD  \u2022  USA  \u2022  NEW YORK", font=font(SANS_B, 20), fill=RED)
y += 32
y = para(d, M, y, "Thanksgiving storm postpones Macy\u2019s parade for first time", font(SERIF_B, 52), X1 - M, 60)
y += 6
y = para(d, M, y, "A powerful coastal storm battered the US East Coast on Thanksgiving, knocking out power for more than 900,000 people and forcing Macy\u2019s to postpone its Thanksgiving Day Parade in New York for the first time in its 100-year history. The parade will now be held on Saturday morning.", font(SERIF, 24), X1 - M, 33)
y += 14
d.line([(M, y), (X1, y)], fill=INK, width=2)
y += 18

# 2x2 grid
col_w = (X1 - M - 36) // 2
col2_x = M + col_w + 36
row_y = y
stories = [
    ("MIDDLE EAST", "Drone strike in Kuwait kills two Italians",
     "Two Italian technicians were killed when drones struck an air-defence station in Kuwait. Italy and Kuwait blamed Iran; Tehran denied involvement."),
    ("SPAIN", "Diesel tanker capsizes off Ibiza; one dead",
     "The Malta-flagged tanker Med Emre, carrying up to 7,000 tonnes of diesel, capsized off Ibiza. All 17 crew were rescued, but one later died in hospital."),
    ("GAZA", "Hamas weighs response after 10 killed in Gaza",
     "Hamas said it would discuss with other Palestinian factions how to respond after Israeli strikes killed at least 10 people in Gaza, including a senior Hamas official."),
    ("UNITED KINGDOM", "UK net migration falls to 77,000, lowest since 1997",
     "Net migration fell to 77,000 in the year to June, down from 204,000 a year earlier \u2014 the lowest since 1997, outside the pandemic."),
]
tops = []
for i, (kicker, head, body) in enumerate(stories):
    x = M if i % 2 == 0 else col2_x
    yy = row_y if i < 2 else row_y + 228
    d.text((x, yy), kicker, font=font(SANS_B, 19), fill=RED)
    yy += 28
    yy = para(d, x, yy, head, font(SERIF_B, 30), col_w, 36)
    yy += 4
    yy = para(d, x, yy, body, font(SERIF, 20), col_w, 27)
    tops.append(yy)

# divider between rows + columns
mid_y = row_y + 228 - 12
d.line([(M, mid_y), (X1, mid_y)], fill=(150, 145, 130), width=1)
d.line([(M + col_w + 18, row_y), (M + col_w + 18, mid_y + 216)], fill=(150, 145, 130), width=1)

# Footer
fy = row_y + 228 + 228 - 4
d.line([(M, fy), (X1, fy)], fill=INK, width=2)
d.text((M, fy + 12), "Five stories from Friday 27 November 2026  \u2022  Sources: Reuters, CNN, BBC, The Times, WSJ", font=font(SANS, 17), fill=GREY)
d.text((M, fy + 32), "News Image 27 Nov 2026  \u2022  make.fun bounty news-image-20261127", font=font(SANS, 17), fill=GREY)

img.save("/home/hatch/workspace/makefun/news-image-20261127/entry.png")
print("saved")
