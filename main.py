#!/usr/bin/env python3
"""The World Today - Friday 27 November 2026, in one image.

Renders a one-page newspaper front page (1024x1024 PNG) summing up the
world news of Friday 27 November 2026, from two illustration panels in
assets/ and text set in this file. No network, no clock, no randomness:
two runs write byte-identical files.

Run:  MAKEFUN_OUTPUT_DIR=out python3 main.py   (writes out/entry.png)
"""

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent

# --- canvas ---------------------------------------------------------------
W, H = 1024, 1024
MARGIN = 44
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 243, 234)      # warm newsprint
INK = (24, 24, 24)
NAVY = (20, 38, 63)
GOLD = (200, 162, 74)
RED = (166, 43, 31)
GREY = (92, 92, 92)
LIGHT = (216, 222, 232)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_IT = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def crop_to(img, tw, th, focus_y=0.5):
    """Center-crop img to the target aspect; focus_y biases the vertical cut."""
    sw, sh = img.size
    target = tw / th
    if sw / sh > target:  # too wide: cut sides
        cw = int(sh * target)
        x0 = (sw - cw) // 2
        box = (x0, 0, x0 + cw, sh)
    else:  # too tall: cut top/bottom around focus_y
        ch = int(sw / target)
        cy = int(sh * focus_y)
        y0 = min(max(cy - ch // 2, 0), sh - ch)
        box = (0, y0, sw, y0 + ch)
    return img.crop(box).resize((tw, th), Image.LANCZOS)


def render():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)

    # --- masthead ---------------------------------------------------------
    d.rectangle([0, 0, W, 92], fill=NAVY)
    title = font(SERIF, 54)
    d.text((W / 2, 46), "THE WORLD TODAY", font=title, fill=(255, 255, 255),
           anchor="mm")
    d.rectangle([0, 92, W, 95], fill=GOLD)

    # --- date strip -------------------------------------------------------
    d.text((MARGIN, 103), "FRIDAY 27 NOVEMBER 2026", font=font(SANS_B, 22),
           fill=INK)
    d.text((W - MARGIN, 103), "ONE DAY \u00b7 ONE IMAGE", font=font(SANS, 18),
           fill=GREY, anchor="ra")
    d.line([(MARGIN, 128), (W - MARGIN, 128)], fill=(180, 175, 160), width=1)

    # --- lead story: Kuwait ----------------------------------------------
    d.text((MARGIN, 142), "KUWAIT \u00b7 THE GULF", font=font(SANS_B, 19),
           fill=RED)
    d.text((MARGIN, 166), "DRONES KILL TWO ITALIANS IN KUWAIT",
           font=font(SERIF, 40), fill=INK)
    deck = ("Kuwait and Italy blame Iran for a drone strike on an air-defence "
            "station; Tehran denies any role. The two dead were Italian "
            "technicians maintaining the base's radar.")
    y = draw_lines(d, wrap(d, deck, font(SANS, 20), CONTENT_W), MARGIN, 214,
                   font(SANS, 20), (40, 40, 40), 27)
    kuwait = Image.open(HERE / "assets" /
                        "media-generation-panel-kuwait-0-1bc20d0e-9624-4505-8345-14e1f8e1cc92.png")
    lead_img = crop_to(kuwait, CONTENT_W, 252, focus_y=0.42)
    page.paste(lead_img, (MARGIN, 300))
    d.rectangle([MARGIN, 300, MARGIN + CONTENT_W, 552], outline=(120, 115, 100),
                width=1)
    d.text((MARGIN, 560),
           "An air-defence radar station in Kuwait. Two Italian technicians "
           "were killed in the drone strike. (Illustration)",
           font=font(SERIF_IT, 15), fill=GREY)
    d.line([(MARGIN, 588), (W - MARGIN, 588)], fill=(180, 175, 160), width=1)

    # --- second story: Gaza ----------------------------------------------
    left_w = 504
    d.text((MARGIN, 604), "GAZA", font=font(SANS_B, 18), fill=RED)
    d.text((MARGIN, 628), "ISRAEL KILLS NINE IN GAZA", font=font(SERIF, 29),
           fill=INK)
    body = ("Israeli strikes and gunfire killed at least nine Palestinians "
            "overnight, including a Hamas-appointed deputy minister, in a "
            "third straight night of attacks despite the year-old ceasefire.")
    draw_lines(d, wrap(d, body, font(SANS, 18), left_w), MARGIN, 668,
               font(SANS, 18), (40, 40, 40), 24)
    gaza = Image.open(HERE / "assets" /
                      "media-generation-panel-gaza-0-81e73669-4f14-4aa4-9160-502836874ef5.png")
    gx = W - MARGIN - 408
    page.paste(crop_to(gaza, 408, 184, focus_y=0.55), (gx, 604))
    d.rectangle([gx, 604, gx + 408, 788], outline=(120, 115, 100), width=1)
    d.line([(MARGIN, 806), (W - MARGIN, 806)], fill=(180, 175, 160), width=1)

    # --- in brief ---------------------------------------------------------
    d.text((MARGIN, 818), "IN BRIEF", font=font(SANS_B, 18), fill=NAVY)
    briefs = [
        ("BRITAIN \u2014 ", "Net migration falls to 77,000, the lowest since "
         "1997, official figures show."),
        ("IBIZA \u2014 ", "A diesel tanker capsizes off the island; one crew "
         "member is killed."),
        ("SPACE \u2014 ", "Musk says every child in the US will get two "
         "SpaceX shares, worth about $18bn."),
        ("THE HAGUE \u2014 ", "Duterte's ICC trial over his drug war is set "
         "to open on Monday."),
    ]
    col_w = 456
    positions = [(MARGIN, 846), (W - MARGIN - col_w, 846),
                 (MARGIN, 898), (W - MARGIN - col_w, 898)]
    for (lead, rest), (bx, by) in zip(briefs, positions):
        bold = font(SANS_B, 17)
        reg = font(SANS, 17)
        words = (lead + rest).split(" ")
        lines, cur = [], ""
        for word in words:
            trial = word if not cur else cur + " " + word
            # measure with the bold font for the lead-in part only; the
            # regular font is near-identical in width, so one pass suffices.
            if d.textlength(trial, font=reg) <= col_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        yy = by
        lead_len = len(lead)
        for i, line in enumerate(lines):
            if i == 0:
                d.text((bx, yy), lead, font=bold, fill=INK)
                d.text((bx + d.textlength(lead, font=bold), yy),
                       line[lead_len:], font=reg, fill=(40, 40, 40))
            else:
                d.text((bx, yy), line, font=reg, fill=(40, 40, 40))
            yy += 22

    # --- numbers strip ----------------------------------------------------
    d.rectangle([0, 950, W, 1010], fill=NAVY)
    cells = [
        ("2", "Italians killed in Kuwait"),
        ("9", "killed in Gaza overnight"),
        ("1", "dead as tanker sinks off Ibiza"),
        ("$18bn", "SpaceX shares for US children"),
    ]
    cell_w = W // 4
    for i, (num, label) in enumerate(cells):
        cx = cell_w * i + cell_w // 2
        d.text((cx, 958), num, font=font(SERIF, 26), fill=(255, 255, 255),
               anchor="mt")
        d.text((cx, 984), label, font=font(SANS, 12), fill=LIGHT, anchor="mt")

    # --- footer -----------------------------------------------------------
    d.text((W / 2, 1013),
           "Sources: Reuters \u00b7 The New York Times \u00b7 BBC \u00b7 CNN "
           "\u00b7 ONS \u2014 Friday 27 November 2026",
           font=font(SANS, 11), fill=GREY, anchor="mt")

    return page


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    page = render()
    page.save(out_dir / "entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
