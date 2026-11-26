#!/usr/bin/env python3
"""What a README picture's generator needs, since GitHub shows an SVG with no fonts and no outside images.

Copy this file into the project's docs/readme/ and import it from the script that draws the picture:

    from outline import font, text, embed
    BOLD = font("/usr/share/fonts/TTF/JetBrainsMonoNerdFont-Bold.ttf")
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1680 400">',
           text(36, 82, "A fast photo browser", 27, BOLD, "#1a1a1c"),
           embed("shot.png", width=800, x=844, y=36)[0],
           "</svg>"]

Needs fontTools (python-fonttools) and, for embed, ImageMagick.
"""
import base64
import subprocess

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont


def font(path):
    return TTFont(path)


def glyph(font, c):
    name = font.getBestCmap().get(ord(c))
    if name is None:
        raise SystemExit(f"outline: {font['name'].getDebugName(4)} has no {c!r} (U+{ord(c):04X})")
    return name


def width(string, size, font):
    """How far the pen moves over the string at that size (no kerning), to centre it or fit it to something."""
    return sum(font["hmtx"][glyph(font, c)][0] for c in string) * size / font["head"].unitsPerEm


def cap_height(font, size):
    """How high a capital stands above the baseline at that size, from the font itself."""
    os2 = font["OS/2"]
    units = getattr(os2, "sCapHeight", 0) or font.getGlyphSet()[glyph(font, "H")].height or 0.7 * font["head"].unitsPerEm
    return units * size / font["head"].unitsPerEm


def bounds(x, y, string, size, font, anchor="start"):
    """The ink box (left, top, right, bottom) of text(x, y, string, …): a big capital starts right of x, so align
    shapes to this, not to x."""
    pen = BoundsPen(font.getGlyphSet())
    _draw(pen, x, y, string, size, font, anchor)
    return pen.bounds  # drawn flipped into the SVG's y-down space, so its yMin is the top


def _draw(pen, x, y, string, size, font, anchor):
    glyphs, scale = font.getGlyphSet(), size / font["head"].unitsPerEm
    x -= {"start": 0, "middle": 0.5, "end": 1}[anchor] * width(string, size, font)
    for c in string:
        name = glyph(font, c)
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        x += font["hmtx"][name][0] * scale


def text(x, y, string, size, font, fill, anchor="start"):
    """The string as one <path> of the font's outlines, its baseline at y; anchor is start, middle or end."""
    pen = SVGPathPen(font.getGlyphSet())
    _draw(pen, x, y, string, size, font, anchor)
    return f'<path d="{pen.getCommands()}" fill="{fill}"/>'


def embed(image, width=None, height=None, x=0, y=0, crop=None, quality=82):
    """The image inside the SVG as a JPEG at twice the size it is shown, given its shown width or height; crop as
    ImageMagick takes it (3152x736+0+0). Returns (the <image> element, shown width, shown height)."""
    if (width is None) == (height is None):
        raise ValueError("embed: give width or height")
    cut = ["-crop", crop, "+repage"] if crop else []
    size = f"{2 * width:.0f}x" if width else f"x{2 * height:.0f}"
    jpeg = subprocess.run(["magick", str(image), *cut, "-resize", size, "-quality", str(quality), "jpg:-"],
                          check=True, capture_output=True).stdout
    w, h = map(int, subprocess.run(["magick", "identify", "-format", "%w %h", "jpg:-"], input=jpeg, check=True,
                                   capture_output=True).stdout.split())
    width, height = (width, width * h / w) if width else (height * w / h, height)
    return (f'<image x="{x:g}" y="{y:g}" width="{width:.1f}" height="{height:.1f}" preserveAspectRatio="none" '
            f'xlink:href="data:image/jpeg;base64,{base64.b64encode(jpeg).decode()}"/>', width, height)
