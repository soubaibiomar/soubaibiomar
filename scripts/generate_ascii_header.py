"""Generate the ASCII portrait and terminal header SVGs for the GitHub profile.

Deterministic and local: Pillow only, no network, no external fonts, no scripts in the SVG.
The source photograph is NOT stored in this repository; pass its path with --input.

    python scripts/generate_ascii_header.py --input path/to/photo.jpg

Outputs (in assets/terminal/):
    portrait.txt                           plain-text ASCII portrait (also the accessible fallback)
    header-<variant>-<theme>.svg           variants: neofetch, terminal, mono   themes: dark, light
"""
from __future__ import annotations

import argparse
import html
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps

CHARSETS = {
    "short": " .:-=+*#%@",
    "detailed": " .'`^\",:;Il!i><~+_-?][}{1)(|/tjfrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$",
}
# 4x4 Bayer matrix for optional ordered dithering
BAYER4 = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]

INFO = [
    ("Role", "AI & Data Engineer"),
    ("Location", "Casablanca, Morocco"),
    ("Education", "EMSI Casablanca × Université Côte d’Azur"),
    ("Focus", "Applied AI & Data Engineering"),
    ("AI", "LLMs, RAG, agents, multimodal retrieval"),
    ("Data", "Kafka, Spark, Delta Lake, PostgreSQL"),
    ("Backend", "Python, FastAPI, Java, SQL"),
    ("Systems", "Docker, streaming services, local LLMs"),
    ("Security", "RBAC, tenant isolation, TLS, DevSecOps"),
    ("Building", "MAINTiDOC, STOKORA, Selia"),
    ("Seeking", "PFE internship 2027 (AI & Data)"),
]
WHOAMI = "Building intelligent, secure and reliable systems."

THEMES = {
    # restrained terminal palettes; chosen to stay legible on GitHub dark and light backgrounds
    "dark": dict(bg="#0d1117", panel="#161b22", border="#30363d", text="#e6edf3", muted="#8b949e",
                 key="#7ee787", title="#e3b341", accent="#79c0ff", art="#c9d1d9", dots=("#ff7b72", "#e3b341", "#7ee787")),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d0d7de", text="#1f2328", muted="#59636e",
                  key="#1a7f37", title="#9a6700", accent="#0969da", art="#24292f", dots=("#cf222e", "#bf8700", "#1a7f37")),
}
MONO = {
    "dark": dict(bg="#0b0b0b", panel="#0b0b0b", border="#3c3c3c", text="#ededed", muted="#9a9a9a",
                 key="#9a9a9a", title="#ffffff", accent="#ededed", art="#d6d6d6", dots=("#5a5a5a",) * 3),
    "light": dict(bg="#ffffff", panel="#ffffff", border="#d0d0d0", text="#111111", muted="#5c5c5c",
                  key="#5c5c5c", title="#000000", accent="#111111", art="#222222", dots=("#bdbdbd",) * 3),
}
FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


def to_ascii(path: Path, cols: int, charset: str, crop: tuple[float, float, float, float],
             contrast: float, brightness: float, char_aspect: float, dither: bool, bg_tol: float) -> list[str]:
    img = ImageOps.exif_transpose(Image.open(path)).convert("L")
    w, h = img.size
    l, t, r, b = crop
    img = img.crop((int(l * w), int(t * h), int(r * w), int(b * h)))
    # backdrop level, measured from the two top corners of the crop (plain studio background)
    cw, ch = max(1, img.width // 12), max(1, img.height // 12)
    corners = [img.crop((0, 0, cw, ch)), img.crop((img.width - cw, 0, img.width, ch))]
    bg = sum(sum(c.tobytes()) / (c.width * c.height) for c in corners) / 2 / 255.0
    raw = img.copy()
    img = ImageOps.autocontrast(img, cutoff=1)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Brightness(img).enhance(brightness)
    rows = max(1, round(cols * img.height / img.width * char_aspect))
    img = img.resize((cols, rows), Image.LANCZOS)
    raw = raw.resize((cols, rows), Image.LANCZOS)
    # Backdrop mask: flood fill from the border through smooth, backdrop-like cells.
    # The studio backdrop is a soft gradient; the subject outline is a strong edge that stops the fill.
    val = [[raw.getpixel((x, y)) / 255.0 for x in range(cols)] for y in range(rows)]
    backdrop = [[False] * cols for _ in range(rows)]
    # luminance band of the backdrop, sampled on the top row and the side edges of the upper 60%
    samples = sorted(val[0] + [val[y][x] for y in range(int(rows * 0.6)) for x in (0, 1, cols - 2, cols - 1)])
    lo = samples[len(samples) // 10] - 0.05
    hi = samples[len(samples) * 9 // 10] + 0.05
    stack = [(x, y) for y in range(rows) for x in (0, cols - 1)] + [(x, 0) for x in range(cols)]
    while stack:
        x, y = stack.pop()
        if backdrop[y][x] or not (lo <= val[y][x] <= hi):
            continue
        backdrop[y][x] = True
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < cols and 0 <= ny < rows and not backdrop[ny][nx] and abs(val[ny][nx] - val[y][x]) < bg_tol:
                stack.append((nx, ny))
    chars = CHARSETS[charset]
    n = len(chars) - 1
    lines = []
    for y in range(rows):
        line = []
        for x in range(cols):
            if backdrop[y][x]:
                line.append(" ")          # backdrop rendered as empty space
                continue
            v = img.getpixel((x, y)) / 255.0
            if dither:
                v = min(1.0, max(0.0, v + (BAYER4[y % 4][x % 4] / 16.0 - 0.5) / n))
            # dark features (hair, brows, eyes, beard, tie, suit) -> dense glyphs, in both themes
            line.append(chars[round((1.0 - v) * n)])
        lines.append("".join(line).rstrip())
    return lines


def svg_header(art: list[str], variant: str, theme: str) -> str:
    pal = (MONO if variant == "mono" else THEMES)[theme]
    cw, lh = 7.2, 11.0                       # art cell width / line height in px (font-size 11)
    art_cols = max(len(l) for l in art)
    art_w, art_h = art_cols * cw, len(art) * lh
    chrome = 34 if variant == "terminal" else 0
    pad = 28
    info_x = pad + art_w + 36
    info_w = 470
    width = int(info_x + info_w + pad)
    info_lines = 3 + len(INFO) + 3
    height = int(chrome + pad * 2 + max(art_h, info_lines * 22))
    e = html.escape
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
           f'<title id="title">Omar Soubaibi — AI &amp; Data Engineer</title>',
           f'<desc id="desc">Terminal-style profile header: an ASCII portrait generated from Omar Soubaibi’s photograph, next to a summary. '
           + e("; ".join(f"{k}: {v}" for k, v in INFO)) + f'. {e(WHOAMI)}</desc>',
           f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" fill="{pal["bg"]}" stroke="{pal["border"]}"/>']
    if variant == "terminal":
        out.append(f'<path d="M0.5 {chrome}H{width - 0.5}" stroke="{pal["border"]}"/>')
        out.append(f'<rect x="1" y="1" width="{width - 2}" height="{chrome - 1}" rx="11" fill="{pal["panel"]}"/>')
        for i, c in enumerate(pal["dots"]):
            out.append(f'<circle cx="{20 + i * 18}" cy="{chrome / 2}" r="5.5" fill="{c}"/>')
        out.append(f'<text x="{width / 2}" y="{chrome / 2 + 4}" text-anchor="middle" font-family="{FONT}" font-size="12" fill="{pal["muted"]}">omar@soubaibi: ~</text>')
    y0 = chrome + pad
    # ASCII portrait: each row pinned to an exact width so alignment survives any monospace fallback
    out.append(f'<g font-family="{FONT}" font-size="11" fill="{pal["art"]}" aria-hidden="true">')
    for i, line in enumerate(art):
        if not line.strip():
            continue
        out.append(f'<text x="{pad}" y="{y0 + (i + 1) * lh - 2:.1f}" xml:space="preserve" textLength="{len(line) * cw:.1f}" lengthAdjust="spacingAndGlyphs">{e(line)}</text>')
    out.append('</g>')
    # info panel
    y = y0 + 16
    out.append(f'<g font-family="{FONT}" font-size="14">')
    if variant == "terminal":
        out.append(f'<text x="{info_x}" y="{y}" fill="{pal["muted"]}">$ <tspan fill="{pal["text"]}">neofetch</tspan></text>'); y += 28
    out.append(f'<text x="{info_x}" y="{y}" font-weight="700" fill="{pal["title"]}">omar<tspan fill="{pal["muted"]}">@</tspan>soubaibi</text>'); y += 12
    out.append(f'<path d="M{info_x} {y}h{info_w - 20}" stroke="{pal["border"]}"/>'); y += 24
    for k, v in INFO:
        out.append(f'<text x="{info_x}" y="{y}" xml:space="preserve"><tspan fill="{pal["key"]}" font-weight="700">{e(k.ljust(10))}</tspan><tspan fill="{pal["muted"]}">: </tspan><tspan fill="{pal["text"]}">{e(v)}</tspan></text>')
        y += 22
    y -= 6
    out.append(f'<path d="M{info_x} {y}h{info_w - 20}" stroke="{pal["border"]}"/>'); y += 26
    out.append(f'<text x="{info_x}" y="{y}" fill="{pal["accent"]}">$ whoami</text>'); y += 22
    out.append(f'<text x="{info_x}" y="{y}" fill="{pal["text"]}">{e(WHOAMI)}</text>')
    out.append('</g></svg>')
    return "\n".join(out) + "\n"


MOBILE_INFO = [
    ("Role", "AI & Data Engineer"),
    ("Based", "Casablanca, Morocco"),
    ("Data", "Kafka · Spark · Delta"),
    ("AI", "RAG · agents · local LLMs"),
    ("Seeking", "PFE internship 2027"),
]


def svg_mobile(art: list[str], theme: str) -> str:
    """Compact Premium Terminal for narrow screens: portrait on top, few short lines in large type.
    Designed at 600px wide so text stays readable when GitHub scales it to a ~360px column."""
    pal = THEMES[theme]
    e = html.escape
    width, chrome, pad = 600, 40, 24
    cw, lh = 7.2, 11.0
    art_w = max(len(l) for l in art) * cw
    art_x = (width - art_w) / 2
    y0 = chrome + pad
    info_top = y0 + len(art) * lh + 26
    height = int(info_top + 40 + len(MOBILE_INFO) * 34 + 100)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
           '<title id="title">Omar Soubaibi — AI &amp; Data Engineer</title>',
           '<desc id="desc">Compact terminal-style header with an ASCII portrait generated from Omar Soubaibi’s photograph. '
           + e("; ".join(f"{k}: {v}" for k, v in MOBILE_INFO)) + '.</desc>',
           f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="14" fill="{pal["bg"]}" stroke="{pal["border"]}"/>',
           f'<rect x="1" y="1" width="{width - 2}" height="{chrome - 1}" rx="13" fill="{pal["panel"]}"/>',
           f'<path d="M0.5 {chrome}H{width - 0.5}" stroke="{pal["border"]}"/>']
    for i, c in enumerate(pal["dots"]):
        out.append(f'<circle cx="{22 + i * 20}" cy="{chrome / 2}" r="6.5" fill="{c}"/>')
    out.append(f'<text x="{width / 2}" y="{chrome / 2 + 5}" text-anchor="middle" font-family="{FONT}" font-size="15" fill="{pal["muted"]}">omar@soubaibi</text>')
    out.append(f'<g font-family="{FONT}" font-size="11" fill="{pal["art"]}" aria-hidden="true">')
    for i, line in enumerate(art):
        if line.strip():
            out.append(f'<text x="{art_x:.1f}" y="{y0 + (i + 1) * lh - 2:.1f}" xml:space="preserve" textLength="{len(line) * cw:.1f}" lengthAdjust="spacingAndGlyphs">{e(line)}</text>')
    out.append('</g>')
    y = info_top + 8
    out.append(f'<g font-family="{FONT}">')
    out.append(f'<text x="{pad}" y="{y}" font-size="26" font-weight="700" fill="{pal["title"]}">Omar Soubaibi</text>'); y += 18
    out.append(f'<path d="M{pad} {y}H{width - pad}" stroke="{pal["border"]}"/>'); y += 34
    for k, v in MOBILE_INFO:
        out.append(f'<text x="{pad}" y="{y}" font-size="21" xml:space="preserve"><tspan fill="{pal["key"]}" font-weight="700">{e(k.ljust(8))}</tspan><tspan fill="{pal["text"]}">{e(v)}</tspan></text>')
        y += 34
    out.append(f'<text x="{pad}" y="{y + 8}" font-size="19" fill="{pal["accent"]}">$ whoami</text>')
    out.append(f'<text x="{pad}" y="{y + 36}" font-size="19" fill="{pal["text"]}">Building intelligent, secure</text>')
    out.append(f'<text x="{pad}" y="{y + 62}" font-size="19" fill="{pal["text"]}">and reliable systems.</text>')
    out.append('</g></svg>')
    return "\n".join(out) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True, type=Path, help="source photograph (kept outside the repository)")
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parents[1] / "assets" / "terminal")
    ap.add_argument("--cols", type=int, default=48)
    ap.add_argument("--charset", choices=CHARSETS, default="short")
    ap.add_argument("--crop", type=float, nargs=4, default=(0.17, 0.03, 0.83, 0.86), metavar=("L", "T", "R", "B"),
                    help="crop box as fractions of width/height (head and shoulders)")
    ap.add_argument("--contrast", type=float, default=1.35)
    ap.add_argument("--brightness", type=float, default=1.0)
    ap.add_argument("--char-aspect", type=float, default=0.65, help="glyph cell width/height ratio (7.2px / 11px in the SVG)")
    ap.add_argument("--dither", action="store_true", help="apply 4x4 ordered (Bayer) dithering")
    ap.add_argument("--bg-tolerance", type=float, default=0.05,
                    help="luminance distance from the backdrop that is rendered as blank")
    args = ap.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    art = to_ascii(args.input, args.cols, args.charset, tuple(args.crop), args.contrast,
                   args.brightness, args.char_aspect, args.dither, args.bg_tolerance)
    (args.out / "portrait.txt").write_text("\n".join(art) + "\n", encoding="utf-8")
    for theme in ("dark", "light"):
        for variant in ("neofetch", "terminal", "mono"):
            (args.out / f"header-{variant}-{theme}.svg").write_text(svg_header(art, variant, theme), encoding="utf-8")
        (args.out / f"header-terminal-mobile-{theme}.svg").write_text(svg_mobile(art, theme), encoding="utf-8")
    print("wrote", sorted(p.name for p in args.out.iterdir()))


if __name__ == "__main__":
    main()
