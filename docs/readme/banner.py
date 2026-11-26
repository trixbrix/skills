#!/usr/bin/env python3
"""The README's banner: run it from this folder after a new screenshot (shots/) or a new tagline.

    python3 banner.py          # writes banner.svg

The screenshots in shots/ are of the shop's layout tool on trixbrix.eu (English, EUR) with the sample layout sent
through the API, taken by headless Chromium at twice the size; the logo is the shop's own. Text is drawn as outlines
of Archivo (OFL, OFL-Archivo.txt), the face TrixBrix's Automat uses, so GitHub shows it without fonts.
"""
import base64
from pathlib import Path

from outline import bounds, embed, font, text

HERE = Path(__file__).parent
SHOTS = HERE / "shots"
BLACK = font(HERE / "Archivo-ExpandedBlack.ttf")
MEDIUM = font(HERE / "Archivo-Medium.ttf")

W, H = 1280, 420
NAVY = "#1e2939"        # the shop's navigation bar

TAGLINE = "A BlueBrick layout in, a ready TrixBrix cart out."
AGENTS = "For Claude, Codex, Cursor and any agent with MCP."
PLAN_CROP = "1580x900+0+180"   # the oval with a margin of board, without the tool's buttons


def png(path, x, y, height):
    """A PNG with its transparency kept (the logo): embed() makes JPEGs."""
    data = path.read_bytes()
    w, h = int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    width = height * w / h
    return (f'<image x="{x:g}" y="{y:g}" width="{width:.1f}" height="{height:.1f}" '
            f'xlink:href="data:image/png;base64,{base64.b64encode(data).decode()}"/>', width)


def rounded(element, x, y, w, h, r, name):
    return (f'<clipPath id="{name}"><rect x="{x:g}" y="{y:g}" width="{w:.1f}" height="{h:.1f}" rx="{r}"/></clipPath>'
            f'<g clip-path="url(#{name})">{element}</g>')


def shadow(x, y, w, h, r, opacity=0.35):
    return (f'<rect x="{x:g}" y="{y + 10:g}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="#000" '
            f'opacity="{opacity}" filter="url(#blur)"/>')


def svg(body, background):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}">'
            '<defs><filter id="blur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14"/></filter></defs>'
            f'<rect width="{W}" height="{H}" rx="18" fill="{background}"/>{body}</svg>')


def heading(x, logo, ink, muted, top=92):
    """Logo, the name, the tagline: the left column."""
    mark, _ = png(logo, x, top - 52, 30)
    left = bounds(x, top + 78, "skills", 104, BLACK)[0]
    name = text(2 * x - left, top + 78, "skills", 104, BLACK, ink)  # the big s starts right of its pen: its ink on x
    lines = text(x, top + 140, TAGLINE, 24, MEDIUM, ink) + text(x, top + 176, AGENTS, 24, MEDIUM, muted)
    return mark + name + lines


def banner():
    """Navy, as the shop's bar: the name and what it does on the left, the plan and the cart from the tool on the
    right (Jacek's pick of three directions, 2026-11-26)."""
    plan, pw, ph = embed(SHOTS / "plan.png", width=560, x=660, y=56, crop=PLAN_CROP)
    cart, cw, ch = embed(SHOTS / "cart.png", width=250, x=W - 64 - 250, y=H - 56 - 249)
    body = (heading(64, SHOTS / "logo-white.png", "#ffffff", "#9aa4b5")
            + shadow(660, 56, pw, ph, 18, 0.45) + rounded(plan, 660, 56, pw, ph, 18, "plan")
            + shadow(W - 64 - cw, H - 56 - ch, cw, ch, 18, 0.55)
            + rounded(cart, W - 64 - cw, H - 56 - ch, cw, ch, 18, "cart"))
    return svg(body, NAVY)


if __name__ == "__main__":
    out = HERE / "banner.svg"
    out.write_text(banner())
    print(out.name, f"{out.stat().st_size / 1024:.0f} KB")
