#!/usr/bin/env python3
"""Build a two-layer Antigravity Skin Studio bundle (Theme Plugin + Powertools Custom CSS).

Features:
- Full-body Home & Chat wallpaper optimization to WebP (with optional bottom fade for Home)
- Auto-detecting native RGBA or #00FF00 chroma-green 4x2 sprite sheet valley slicing
- Bottom-28% boots-centroid alignment (eliminating horizontal jitter from flashes/hair)
- 2x Retina 16-frame horizontal WebP sprite sheet packing (auto-fits <= 235 KiB CSS cap)
- 7-tier real-time quota weakness, idle-still / executing-animated switching, intact-arc
  SVG <linearGradient> flowing border, 6-frame base64 SVG graffiti sheet, frosted glass
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageEnhance

DEFAULT_PALETTE: dict[str, Any] = {
    "mode": "dark",
    "seeds": {
        "background": "#120a21",
        "foreground": "#f2ecff",
        "primary": "#b983ff",
        "primaryForeground": "#130924",
        "codeForeground": "#e3c8ff",
        "sidebar": "#170e29cc",
        "card": "#1e1236b8",
        "homeGlow": "#9d5cff59",
        "border": "#c084fc2e",
        "cardBorder": "#d8b4fe45",
        "link": "#cfa3ff",
        "success": "#6ee7b7",
        "warning": "#fcd34d",
        "error": "#fb7185",
        "sidebarStrong": "#150c26eb",
        "cardStrong": "#1c1133e6",
        "borderStrong": "#d8b4fe5c",
        "cardBorderStrong": "#e9d5ff73",
    },
    "syntax": {
        "comment": "#9c85bd",
        "punctuation": "#c3b1de",
        "property": "#c4b5fd",
        "deleted": "#fb7185",
        "inserted": "#6ee7b7",
        "tag": "#f472b6",
        "constant": "#f9a8d4",
        "number": "#f5b8ff",
        "string": "#86efac",
        "attrName": "#d8b4fe",
        "builtin": "#93c5fd",
        "operator": "#e879f9",
        "variable": "#f3e8ff",
        "attrValue": "#a5f3fc",
        "keyword": "#c084fc",
        "function": "#a78bfa",
        "className": "#fde68a",
        "regex": "#fca5a5",
    },
    "arcOk": ["#9333ea", "#c084fc", "#f472b6", "#38bdf8"],
    "arcMid": ["#6d28d9", "#a855f7", "#c4b5fd"],
    "arcWarn": ["#a78bfa", "#fbbf24"],
    "arcCrit": ["#be123c", "#fb7185"],
}

DEFAULT_LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">
  <defs>
    <linearGradient id="cMain" x1="20%" y1="0%" x2="80%" y2="100%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="48%" stop-color="#c084fc"/>
      <stop offset="100%" stop-color="#ec4899"/>
    </linearGradient>
    <linearGradient id="hGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#c084fc"/>
      <stop offset="100%" stop-color="#f472b6"/>
    </linearGradient>
  </defs>
  <circle cx="64" cy="64" r="48" fill="none" stroke="url(#hGrad)" stroke-width="2.5" stroke-dasharray="14 8" stroke-linecap="round"/>
  <polygon points="64,18 92,50 64,110 36,50" fill="url(#cMain)" stroke="#1e1038" stroke-width="2" stroke-linejoin="round"/>
  <polygon points="64,26 52,50 64,56" fill="#ffffff" opacity="0.38"/>
  <path d="M96,24 L99,31 L106,34 L99,37 L96,44 L93,37 L86,34 L93,31 Z" fill="#f9a8d4" stroke="#581c87" stroke-width="1"/>
  <path d="M30,84 L32,89 L37,91 L32,93 L30,98 L28,93 L23,91 L28,89 Z" fill="#bae6fd" stroke="#1e3a8a" stroke-width="0.9"/>
</svg>
"""

DEFAULT_GRAFFITI_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 52">
  <g transform="translate(0,0)">
    <circle cx="17" cy="24" r="6" fill="#2e1065" stroke="#f472b6" stroke-width="1.8"/>
    <circle cx="47" cy="24" r="6" fill="#2e1065" stroke="#f472b6" stroke-width="1.8"/>
    <ellipse cx="32" cy="26" rx="14" ry="12" fill="#1e1038" stroke="#38bdf8" stroke-width="2"/>
    <path d="M21 15 Q26 7 32 14 Q36 6 40 15" fill="none" stroke="#f472b6" stroke-width="1.8" stroke-linecap="round"/>
    <path d="M23 21 L28 26 M28 21 L23 26" stroke="#f472b6" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M36 21 L41 26 M41 21 L36 26" stroke="#38bdf8" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M22 31 Q32 37 42 31" fill="none" stroke="#fef08a" stroke-width="2.2" stroke-linecap="round"/>
    <circle cx="50" cy="11" r="2" fill="#e879f9"/>
  </g>
  <g transform="translate(64,0)">
    <polygon points="32,3 38,15 54,9 47,22 61,28 46,34 51,48 36,41 28,49 23,38 7,44 14,31 3,24 18,19 14,6 27,14" fill="#2e1065" stroke="#f472b6" stroke-width="2" stroke-linejoin="round"/>
    <text x="32" y="31" text-anchor="middle" font-family="Arial Black, Impact, sans-serif" font-size="14" font-weight="900" fill="#fde047" stroke="#ec4899" stroke-width="1" transform="rotate(-7 32 27)">POW!</text>
  </g>
  <g transform="translate(128,0)">
    <text x="8" y="23" font-family="Arial Black, sans-serif" font-size="15" font-weight="900" fill="#f472b6" stroke="#2e1065" stroke-width="2" paint-order="stroke" transform="rotate(-13 18 19)">HA</text>
    <text x="24" y="39" font-family="Arial Black, sans-serif" font-size="16" font-weight="900" fill="#38bdf8" stroke="#1e1b4b" stroke-width="2" paint-order="stroke" transform="rotate(9 38 34)">HA!</text>
    <path d="M51 9 L53 13.5 L57.5 15.5 L53 17.5 L51 22 L49 17.5 L44.5 15.5 L49 13.5 Z" fill="#e879f9"/>
  </g>
  <g transform="translate(192,0)">
    <polygon points="32,4 40,16 56,12 46,25 59,36 42,37 39,49 29,39 15,47 18,32 5,26 19,19 14,6 28,15" fill="#7c3aed" stroke="#38bdf8" stroke-width="1.8" stroke-linejoin="round"/>
    <path d="M34 11 L26 24 L33 24 L28 38 L41 22 L33 22 Z" fill="#fef08a" stroke="#1e1038" stroke-width="1" stroke-linejoin="round"/>
    <text x="32" y="45" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="10.5" font-weight="900" fill="#fdf2f8" stroke="#1e1038" stroke-width="2" paint-order="stroke">BOOM!</text>
  </g>
  <g transform="translate(256,0)">
    <rect x="4" y="9" width="56" height="34" rx="8" fill="#1e0b36" fill-opacity="0.82" stroke="#e879f9" stroke-width="1.6" transform="rotate(-4 32 26)"/>
    <text x="32" y="24" text-anchor="middle" font-family="Arial Black, Impact, sans-serif" font-size="11" font-weight="900" fill="#38bdf8" stroke="#1e1038" stroke-width="1.8" paint-order="stroke" transform="rotate(-5 32 21)">GET</text>
    <text x="32" y="38" text-anchor="middle" font-family="Arial Black, Impact, sans-serif" font-size="11.5" font-weight="900" fill="#f472b6" stroke="#1e1038" stroke-width="1.8" paint-order="stroke" transform="rotate(-3 32 34)">JINXED!</text>
  </g>
  <g transform="translate(320,0)">
    <path d="M10 14 L24 34 M24 14 L10 34" stroke="#f472b6" stroke-width="4.2" stroke-linecap="round"/>
    <path d="M10 14 L24 34 M24 14 L10 34" stroke="#fdf2f8" stroke-width="1.4" stroke-linecap="round"/>
    <path d="M36 9 L28 26 L36 26 L30 43 L48 22 L38 22 Z" fill="#38bdf8" stroke="#1e1b4b" stroke-width="1.5" stroke-linejoin="round"/>
    <path d="M51 11 L53 15 L57 17 L53 19 L51 23 L49 19 L45 17 L49 15 Z" fill="#fde047"/>
  </g>
</svg>"""


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.lstrip("#")[:6]
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def svg_b64_uri(svg_markup: str) -> str:
    ET.fromstring(svg_markup)
    compact = " ".join(line.strip() for line in svg_markup.splitlines() if line.strip())
    return "data:image/svg+xml;base64," + base64.b64encode(compact.encode("utf-8")).decode("ascii")


def save_wallpaper_webp(
    src: Path, dst: Path, fade_rgb: tuple[int, int, int], bottom_fade: bool, max_w: int = 1920, quality: int = 88
) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as img:
        rgba = img.convert("RGBA")
        w, h = rgba.size
        if w > max_w:
            nh = int(round(h * (max_w / w)))
            rgba = rgba.resize((max_w, nh), Image.Resampling.LANCZOS)
            w, h = rgba.size
        if bottom_fade:
            fade = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            fpx = fade.load()
            y0 = int(h * 0.86)
            fr, fg, fb = fade_rgb
            for y in range(y0, h):
                t = (y - y0) / (h - y0)
                a = int(175 * (t ** 1.5))
                for x in range(w):
                    fpx[x, y] = (fr, fg, fb, a)
            rgba = Image.alpha_composite(rgba, fade)
        rgb = rgba.convert("RGB")
        rgb.save(dst, "WEBP", quality=quality, method=6)
    print(f"Wrote {dst.name}: {dst.stat().st_size / 1024:.1f} KiB ({rgb.size[0]}x{rgb.size[1]})")


def chroma_key_green(rgba: Image.Image) -> Image.Image:
    w, h = rgba.size
    out = rgba.copy()
    px = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
            max_rb = r if r > b else b
            greenness = g - max_rb
            if greenness >= 78:
                px[x, y] = (0, 0, 0, 0)
            elif greenness > 14:
                a = int(255 * (1.0 - (greenness - 14) / 64.0))
                px[x, y] = (r, max_rb if g > max_rb else g, b, a)
            elif greenness > 0:
                px[x, y] = (r, max_rb, b, 255)
            else:
                px[x, y] = (r, g, b, 255)
    return out


def prepare_sheet_rgba(src: Path, bg_mode: str) -> Image.Image:
    with Image.open(src) as img:
        rgba = img.convert("RGBA")
    if bg_mode == "alpha":
        return rgba
    if bg_mode == "green":
        return chroma_key_green(rgba)
    # auto-detect: check corner alpha values
    corners = [rgba.getpixel((0, 0)), rgba.getpixel((rgba.width - 1, 0)), rgba.getpixel((0, rgba.height - 1))]
    if all(c[3] < 20 for c in corners):
        print(f"  {src.name}: detected native transparent alpha")
        return rgba
    r, g, b, _ = corners[0]
    if g > r + 40 and g > b + 40:
        print(f"  {src.name}: detected chroma-green background, keying out")
        return chroma_key_green(rgba)
    print(f"  {src.name}: assuming already isolated RGBA (corner={corners[0]})")
    return rgba


def find_split(counts: list[int], start: int, end: int) -> int:
    sub = counts[start:end]
    mv = min(sub)
    idxs = [start + i for i, v in enumerate(sub) if v == mv]
    return idxs[len(idxs) // 2]


def slice_4x2_sheet(src: Path, bg_mode: str) -> list[tuple[Image.Image, int]]:
    rgba = prepare_sheet_rgba(src, bg_mode)
    w, h = rgba.size
    px = rgba.split()[3].load()
    row_counts = [sum(1 for x in range(w) if px[x, y] > 20) for y in range(h)]
    y_mid = find_split(row_counts, int(h * 0.42), int(h * 0.58))
    results: list[tuple[Image.Image, int]] = []
    for r_idx, (y0, y1) in enumerate([(0, y_mid), (y_mid, h)]):
        col_counts = [sum(1 for y in range(y0, y1) if px[x, y] > 20) for x in range(w)]
        x1 = find_split(col_counts, int(w * 0.19), int(w * 0.31))
        x2 = find_split(col_counts, int(w * 0.44), int(w * 0.56))
        x3 = find_split(col_counts, int(w * 0.69), int(w * 0.81))
        row_cells = []
        row_bottoms = []
        for xs, xe in [(0, x1), (x1, x2), (x2, x3), (x3, w)]:
            cell = rgba.crop((xs, y0, xe, y1))
            bb = cell.split()[3].point(lambda p: 255 if p > 20 else 0).getbbox()
            if bb is None:
                raise RuntimeError(f"Empty frame cell in {src.name} row {r_idx}")
            row_cells.append(cell)
            row_bottoms.append(bb[3])
        baseline = max(row_bottoms)
        for cell in row_cells:
            results.append((cell, baseline))
    return results


def grade_rgba(rgba: Image.Image, brightness: float, saturation: float) -> Image.Image:
    r, g, b, a = rgba.split()
    rgb = Image.merge("RGB", (r, g, b))
    if brightness != 1.0:
        rgb = ImageEnhance.Brightness(rgb).enhance(brightness)
    if saturation != 1.0:
        rgb = ImageEnhance.Color(rgb).enhance(saturation)
    return Image.merge("RGBA", (*rgb.split(), a))


def compute_boots_center_x(cell: Image.Image, bb: tuple[int, int, int, int]) -> float:
    x0, y0, x1, y1 = bb
    band_y0 = int(y0 + 0.72 * (y1 - y0))
    px = cell.split()[3].load()
    sx = 0.0
    cnt = 0
    for y in range(band_y0, y1):
        for x in range(x0, x1):
            if px[x, y] > 20:
                sx += x
                cnt += 1
    return (x0 + x1) / 2.0 if cnt == 0 else sx / cnt


def build_aligned_sheet(
    cells_with_base: list[tuple[Image.Image, int]], cell_w: int, cell_h: int, quality: int
) -> tuple[list[Image.Image], str, int]:
    bboxes = []
    anchors = []
    for cell, _ in cells_with_base:
        bb = cell.split()[3].point(lambda p: 255 if p > 20 else 0).getbbox()
        bboxes.append(bb)
        anchors.append(compute_boots_center_x(cell, bb))

    x_anchor = cell_w * 0.45
    margin = 3.0
    scale = min(
        min((x_anchor - margin) / max(1.0, cx - bb[0]), (cell_w - margin - x_anchor) / max(1.0, bb[2] - cx), (cell_h - margin) / max(1.0, base_y - bb[1]))
        for (_, base_y), bb, cx in zip(cells_with_base, bboxes, anchors)
    )

    frames: list[Image.Image] = []
    sheet = Image.new("RGBA", (cell_w * 16, cell_h), (0, 0, 0, 0))
    for i, ((cell, base_y), bb, cx) in enumerate(zip(cells_with_base, bboxes, anchors)):
        crop = cell.crop(bb)
        nw = max(1, int(round(crop.width * scale)))
        nh = max(1, int(round(crop.height * scale)))
        resized = crop.resize((nw, nh), Image.Resampling.LANCZOS)
        ox = max(0, min(cell_w - nw, int(round(x_anchor - (cx - bb[0]) * scale))))
        lift_px = int(round((base_y - bb[3]) * scale))
        oy = max(0, min(cell_h - nh, cell_h - nh - lift_px))
        frame = Image.new("RGBA", (cell_w, cell_h), (0, 0, 0, 0))
        frame.paste(resized, (ox, oy), resized)
        frames.append(frame)
        sheet.paste(frame, (i * cell_w, 0), frame)

    buf = io.BytesIO()
    sheet.save(buf, "WEBP", quality=quality, method=6)
    data = buf.getvalue()
    return frames, f"data:image/webp;base64,{base64.b64encode(data).decode('ascii')}", len(data)


def save_preview(frames: list[Image.Image], dst: Path, bg_rgb: tuple[int, int, int]) -> None:
    cw, ch = frames[0].size
    pad = 10
    labels = [
        "0:A1", "1:A2", "2:A3", "3:A4",
        "4:B1", "5:B2", "6:B3", "7:B4",
        "8:C1", "9:C2", "10:C3", "11:C4",
        "12:T1", "13:T2", "14:W1", "15:W2",
    ]
    tw = pad + (cw + pad) * 8
    th = (ch + 32) * 2 + pad
    sheet = Image.new("RGBA", (tw, th), (*bg_rgb, 255))
    draw = ImageDraw.Draw(sheet)
    for row in range(2):
        oy = pad + row * (ch + 32)
        draw.line([(6, oy + ch), (tw - 6, oy + ch)], fill=(185, 131, 255, 220), width=2)
        for col in range(8):
            idx = row * 8 + col
            ox = pad + col * (cw + pad)
            sheet.paste(frames[idx], (ox, oy), frames[idx])
            draw.text((ox + cw // 2 - 14, oy + ch + 8), labels[idx], fill=(242, 236, 255, 255))
    sheet.convert("RGB").save(dst, "PNG")
    print(f"Wrote preview: {dst}")


def build_css(
    sheet_uri: str,
    fx_sheet_uri: str,
    palette: dict[str, Any],
    disp_w: int,
    disp_h: int,
) -> str:
    px_x = lambda idx: f"{-idx * disp_w}px 0px"
    ok_c = palette.get("arcOk", DEFAULT_PALETTE["arcOk"])
    mid_c = palette.get("arcMid", DEFAULT_PALETTE["arcMid"])
    warn_c = palette.get("arcWarn", DEFAULT_PALETTE["arcWarn"])
    crit_c = palette.get("arcCrit", DEFAULT_PALETTE["arcCrit"])

    fx_warn = svg_b64_uri(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42">'
        '<text x="14" y="19" font-family="sans-serif" font-size="14" font-weight="800" fill="#ddd6fe" stroke="#2e1065" stroke-width="0.6">Z</text>'
        '<text x="26" y="12" font-family="sans-serif" font-size="10" font-weight="800" fill="#fcd34d">z</text>'
        '<path d="M10 21 C13 25, 15 28, 15 31 A5 5 0 1 1 5 31 C5 28, 7 25, 10 21 Z" fill="#93c5fd" stroke="#1e3a8a" stroke-width="0.9"/>'
        "</svg>"
    )
    fx_crit = svg_b64_uri(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42">'
        '<text x="3" y="28" font-family="sans-serif" font-size="15" font-weight="800" fill="#fda4af" stroke="#4c0519" stroke-width="0.6">…!</text>'
        '<path d="M30 6 L34 14 L26 14 Z" fill="#fb7185" stroke="#4c0519" stroke-width="1" stroke-linejoin="round"/>'
        '<circle cx="12" cy="10" r="2.4" fill="#f43f5e" opacity="0.8"/>'
        "</svg>"
    )
    fx_zero = svg_b64_uri(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42">'
        '<rect x="4" y="14" width="26" height="14" rx="3" fill="#1f0a18" fill-opacity="0.88" stroke="#fb7185" stroke-width="1.8"/>'
        '<rect x="30" y="18" width="4" height="6" rx="1" fill="#fb7185"/>'
        '<line x1="8" y1="17" x2="26" y2="25" stroke="#fda4af" stroke-width="1.8" stroke-linecap="round"/>'
        "</svg>"
    )

    ok_seq = [
        0, 1, 2, 1, 2, 3, 3, 0,
        4, 5, 6, 6, 5, 7,
        8, 9, 10, 10, 11, 11, 9, 10, 10, 11, 11, 8,
        0, 1, 2, 1, 2, 1, 2, 1, 2, 3, 3, 0,
        4, 5, 6, 6, 7, 4, 5, 6, 6, 5, 7,
        8, 9, 10, 10, 11, 8,
        0, 1, 2, 1, 2, 1, 3, 3, 0,
        4, 5, 6, 6, 5, 7, 7,
        8, 9, 10, 10, 11, 11, 8, 9, 10, 10, 11, 11,
        0, 1, 2, 1, 2, 3, 3, 0, 4, 5, 6, 6, 5, 7, 8, 9, 11,
    ]
    ok_stops = "\n".join(f"  {i}% {{ background-position: {px_x(f_idx)}; }}" for i, f_idx in enumerate(ok_seq))
    sheet_total_w = disp_w * 16

    return f"""/* Generated by agy-skin-studio (build_skin.py) */

.surface-composer-card {{
  position: relative !important;
  overflow: visible !important;
  --agy-skin-sheet: url("{sheet_uri}");
  backdrop-filter: blur(14px) saturate(135%) !important;
  -webkit-backdrop-filter: blur(14px) saturate(135%) !important;
  box-shadow: 0 8px 32px rgba(10, 4, 24, 0.44), inset 0 1px 0 rgba(233, 213, 255, 0.14) !important;
  transition: box-shadow 260ms ease;
}}

.surface-composer-card:hover {{
  box-shadow: 0 10px 36px rgba(147, 51, 234, 0.24), inset 0 1px 0 rgba(245, 208, 254, 0.22) !important;
}}

[data-testid="user-input-step"] {{
  backdrop-filter: blur(10px) saturate(125%);
  -webkit-backdrop-filter: blur(10px) saturate(125%);
}}

[data-testid="model-selector-panel"] {{
  backdrop-filter: blur(16px) saturate(140%);
  -webkit-backdrop-filter: blur(16px) saturate(140%);
}}

::selection {{
  background: rgba(185, 131, 255, 0.36);
  color: #faf5ff;
}}

::-webkit-scrollbar-thumb {{
  background-color: rgba(192, 132, 252, 0.28);
  border-radius: 9999px;
}}

::-webkit-scrollbar-thumb:hover {{
  background-color: rgba(216, 180, 254, 0.48);
}}

/* Intact-arc flowing quota gradient (never leaks across used/broken border gap) */
@keyframes skin-arc-wave-ok {{
  0%, 100% {{ stop-color: {ok_c[0]}; }}
  33%      {{ stop-color: {ok_c[2]}; }}
  66%      {{ stop-color: {ok_c[3]}; }}
}}
@keyframes skin-arc-wave-mid {{
  0%, 100% {{ stop-color: {mid_c[0]}; }}
  33%      {{ stop-color: {mid_c[1]}; }}
  66%      {{ stop-color: {mid_c[2]}; }}
}}
@keyframes skin-arc-wave-warn {{
  0%, 100% {{ stop-color: {warn_c[0]}; }}
  50%      {{ stop-color: {warn_c[1]}; }}
}}
@keyframes skin-arc-wave-crit {{
  0%, 100% {{ stop-color: {crit_c[0]}; }}
  50%      {{ stop-color: {crit_c[1]}; }}
}}
@keyframes skin-arc-glow-pulse {{
  0%, 100% {{ opacity: 0.42; }}
  50%      {{ opacity: 0.72; }}
}}

.agy-quota-halo-svg[data-tone="ok"] linearGradient stop:nth-child(1) {{
  stop-color: {ok_c[0]} !important;
  animation: skin-arc-wave-ok 3.8s ease-in-out infinite;
}}
.agy-quota-halo-svg[data-tone="ok"] linearGradient stop:nth-child(2) {{
  stop-color: {ok_c[1]} !important;
  animation: skin-arc-wave-ok 3.8s ease-in-out -1.27s infinite;
}}
.agy-quota-halo-svg[data-tone="ok"] linearGradient stop:nth-child(3) {{
  stop-color: {ok_c[2]} !important;
  animation: skin-arc-wave-ok 3.8s ease-in-out -2.53s infinite;
}}
.dark .agy-quota-halo-svg[data-tone="ok"] .agy-quota-halo-glow {{
  opacity: 0.56;
  animation: skin-arc-glow-pulse 3.8s ease-in-out infinite;
}}

.agy-quota-halo-svg[data-tone="ok"]:is([data-percent^="7"], [data-percent^="6"], [data-percent^="5"]) linearGradient stop:nth-child(1) {{
  stop-color: {mid_c[0]} !important;
  animation: skin-arc-wave-mid 5.4s ease-in-out infinite;
}}
.agy-quota-halo-svg[data-tone="ok"]:is([data-percent^="7"], [data-percent^="6"], [data-percent^="5"]) linearGradient stop:nth-child(2) {{
  stop-color: {mid_c[1]} !important;
  animation: skin-arc-wave-mid 5.4s ease-in-out -1.8s infinite;
}}
.agy-quota-halo-svg[data-tone="ok"]:is([data-percent^="7"], [data-percent^="6"], [data-percent^="5"]) linearGradient stop:nth-child(3) {{
  stop-color: {mid_c[2]} !important;
  animation: skin-arc-wave-mid 5.4s ease-in-out -3.6s infinite;
}}
.dark .agy-quota-halo-svg[data-tone="ok"]:is([data-percent^="7"], [data-percent^="6"], [data-percent^="5"]) .agy-quota-halo-glow {{
  animation-duration: 5.4s;
}}

.agy-quota-halo-svg[data-tone="warning"] linearGradient stop:nth-child(1) {{ animation: skin-arc-wave-warn 6.8s ease-in-out infinite; }}
.agy-quota-halo-svg[data-tone="warning"] linearGradient stop:nth-child(2) {{ animation: skin-arc-wave-warn 6.8s ease-in-out -2.27s infinite; }}
.agy-quota-halo-svg[data-tone="warning"] linearGradient stop:nth-child(3) {{ animation: skin-arc-wave-warn 6.8s ease-in-out -4.53s infinite; }}
.agy-quota-halo-svg[data-tone="critical"] linearGradient stop:nth-child(1) {{ animation: skin-arc-wave-crit 4.6s ease-in-out infinite; }}
.agy-quota-halo-svg[data-tone="critical"] linearGradient stop:nth-child(2) {{ animation: skin-arc-wave-crit 4.6s ease-in-out -1.53s infinite; }}
.agy-quota-halo-svg[data-tone="critical"] linearGradient stop:nth-child(3) {{ animation: skin-arc-wave-crit 4.6s ease-in-out -3.07s infinite; }}

.agy-quota-halo-svg[data-percent="0"] linearGradient stop,
.agy-quota-halo-svg[data-percent="0"] .agy-quota-halo-glow {{
  animation: none !important;
}}

.surface-composer-card:has([data-testid="input-cancel-button"]) .agy-quota-halo-svg[data-tone="ok"] linearGradient stop:nth-child(1) {{ animation-duration: 1.5s; }}
.surface-composer-card:has([data-testid="input-cancel-button"]) .agy-quota-halo-svg[data-tone="ok"] linearGradient stop:nth-child(2) {{ animation-duration: 1.5s; animation-delay: -0.5s; }}
.surface-composer-card:has([data-testid="input-cancel-button"]) .agy-quota-halo-svg[data-tone="ok"] linearGradient stop:nth-child(3) {{ animation-duration: 1.5s; animation-delay: -1.0s; }}
.surface-composer-card:has([data-testid="input-cancel-button"]) .agy-quota-halo-svg[data-tone="ok"]:is([data-percent^="7"], [data-percent^="6"], [data-percent^="5"]) linearGradient stop {{ animation-duration: 2.2s; }}
.surface-composer-card:has([data-testid="input-cancel-button"]) .agy-quota-halo-svg[data-tone="warning"] linearGradient stop {{ animation-duration: 3.0s; }}
.surface-composer-card:has([data-testid="input-cancel-button"]) .agy-quota-halo-svg[data-tone="critical"] linearGradient stop {{ animation-duration: 2.0s; }}
.dark .surface-composer-card:has([data-testid="input-cancel-button"]) .agy-quota-halo-svg[data-tone="ok"] .agy-quota-halo-glow {{ animation-duration: 1.5s; }}

/* 16-frame boots-aligned sprite keyframes */
@keyframes skin-ok-anim {{
{ok_stops}
  100% {{ background-position: {px_x(0)}; }}
}}
@keyframes skin-ok-micro {{
  0%, 100% {{ transform: translate3d(0, 0, 0) scale3d(1, 1, 1); }}
  4%  {{ transform: translate3d(-1px, 1px, 0) scale3d(1.015, 0.985, 1); }}
  11% {{ transform: translate3d(0, -2.5px, 0) scale3d(0.99, 1.012, 1); }}
  17% {{ transform: translate3d(1.5px, -2px, 0) scale3d(0.99, 1.015, 1); }}
  31% {{ transform: translate3d(-1px, 1px, 0) scale3d(1.015, 0.985, 1); }}
  41% {{ transform: translate3d(0, -2.5px, 0) scale3d(0.99, 1.012, 1); }}
  52% {{ transform: translate3d(1.5px, -2px, 0) scale3d(0.99, 1.015, 1); }}
  67% {{ transform: translate3d(0, -2.5px, 0) scale3d(0.99, 1.012, 1); }}
  76% {{ transform: translate3d(1.5px, -2px, 0) scale3d(0.99, 1.015, 1); }}
  86% {{ transform: translate3d(-1px, 1px, 0) scale3d(1.015, 0.985, 1); }}
}}
@keyframes skin-warn-anim {{
  0% {{ background-position: {px_x(12)}; }}
  38% {{ background-position: {px_x(13)}; }}
  56% {{ background-position: {px_x(12)}; }}
  82% {{ background-position: {px_x(13)}; }}
  100% {{ background-position: {px_x(12)}; }}
}}
@keyframes skin-warn-breath {{
  0%, 100% {{ transform: translate3d(0, 0px, 0); }}
  50% {{ transform: translate3d(0, -2px, 0); }}
}}
@keyframes skin-crit-anim {{
  0% {{ background-position: {px_x(14)}; }}
  50% {{ background-position: {px_x(15)}; }}
  100% {{ background-position: {px_x(14)}; }}
}}
@keyframes skin-crit-quiver {{
  0%, 100% {{ transform: translate3d(0, 1px, 0); opacity: 0.88; }}
  25% {{ transform: translate3d(-0.8px, 1.6px, 0); opacity: 0.82; }}
  50% {{ transform: translate3d(0.8px, 0.4px, 0); opacity: 0.95; }}
  75% {{ transform: translate3d(-0.5px, 1.4px, 0); opacity: 0.84; }}
}}
@keyframes skin-weak-quiver {{
  0%, 100% {{ transform: translate3d(0, 1.5px, 0); opacity: 0.80; }}
  50% {{ transform: translate3d(-0.6px, 2.2px, 0); opacity: 0.88; }}
}}
@keyframes skin-zero-sink {{
  0%, 100% {{ transform: translate3d(0, 2px, 0); opacity: 0.72; }}
  50% {{ transform: translate3d(0, 0.5px, 0); opacity: 0.82; }}
}}
@keyframes skin-glow-ok {{
  0%, 100% {{ filter: drop-shadow(0 0 11px rgba(192, 132, 252, 0.88)); }}
  33% {{ filter: drop-shadow(0 0 14px rgba(244, 114, 182, 0.92)); }}
  66% {{ filter: drop-shadow(0 0 13px rgba(56, 189, 248, 0.88)); }}
}}
@keyframes skin-glow-crit {{
  0%, 100% {{ filter: drop-shadow(0 0 10px rgba(251, 113, 133, 0.74)); }}
  50% {{ filter: drop-shadow(0 0 6px rgba(124, 58, 237, 0.34)); }}
}}
@keyframes skin-fx-pick {{
  0% {{ background-position: 0px 0px; }}
  16.667% {{ background-position: -128px 0px; }}
  33.333% {{ background-position: -64px 0px; }}
  50% {{ background-position: -256px 0px; }}
  66.667% {{ background-position: -192px 0px; }}
  83.333% {{ background-position: -320px 0px; }}
  100% {{ background-position: 0px 0px; }}
}}
@keyframes skin-fx-fly {{
  0% {{ transform: translate3d(6px, 8px, 0) scale(0.75) rotate(-8deg); opacity: 0; }}
  18% {{ transform: translate3d(-4px, -4px, 0) scale(1.06) rotate(4deg); opacity: 1; }}
  52% {{ transform: translate3d(-12px, -9px, 0) scale(1.0) rotate(-3deg); opacity: 0.96; }}
  84% {{ transform: translate3d(-18px, -13px, 0) scale(0.92) rotate(5deg); opacity: 0.55; }}
  100% {{ transform: translate3d(-22px, -16px, 0) scale(0.72) rotate(8deg); opacity: 0; }}
}}
@keyframes skin-fx-drift {{
  0%, 100% {{ transform: translate3d(0, 0, 0); opacity: 0.58; }}
  50% {{ transform: translate3d(4px, -7px, 0); opacity: 0.94; }}
}}
@keyframes skin-fx-blink {{
  0%, 100% {{ opacity: 0.92; }}
  50% {{ opacity: 0.28; }}
}}

/* Tier 1 (80-100%): still when idle, animated while executing */
.surface-composer-card::after {{
  content: "";
  position: absolute;
  right: 14px;
  bottom: calc(100% - 8px);
  width: {disp_w}px;
  height: {disp_h}px;
  z-index: 8;
  pointer-events: none;
  transform-origin: 45% bottom;
  backface-visibility: hidden;
  background-image: var(--agy-skin-sheet);
  background-size: {sheet_total_w}px {disp_h}px;
  background-position: {px_x(0)};
  background-repeat: no-repeat;
  filter: drop-shadow(0 0 11px rgba(192, 132, 252, 0.56));
  animation: none;
  transition: filter 220ms ease, opacity 220ms ease;
}}
.surface-composer-card:hover::after {{
  filter: drop-shadow(0 0 15px rgba(232, 121, 249, 0.85));
}}
.surface-composer-card::before {{
  content: "";
  position: absolute;
  right: {disp_w + 10}px;
  bottom: calc(100% + 40px);
  width: 64px;
  height: 52px;
  z-index: 8;
  pointer-events: none;
  background-image: url("{fx_sheet_uri}");
  background-size: 384px 52px;
  background-position: 0px 0px;
  background-repeat: no-repeat;
  filter: drop-shadow(0 0 8px rgba(244, 114, 182, 0.65));
  opacity: 0;
  animation: none;
  transition: opacity 220ms ease;
}}
.surface-composer-card:has([data-testid="input-cancel-button"])::after {{
  will-change: background-position, transform;
  animation: skin-ok-anim 10.2s steps(1, end) infinite, skin-ok-micro 10.2s ease-in-out infinite, skin-glow-ok 2.0s linear infinite;
}}
.surface-composer-card:has([data-testid="input-cancel-button"])::before {{
  opacity: 1;
  will-change: transform, opacity;
  animation: skin-fx-pick 7.5s steps(1, end) infinite, skin-fx-fly 1.5s ease-in-out infinite;
}}

/* Tier 2 (50-79%) */
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="ok"]:is([data-percent^="7"], [data-percent^="6"], [data-percent^="5"]))::after {{
  background-position: {px_x(0)};
  filter: brightness(0.94) saturate(0.92) drop-shadow(0 0 9px rgba(168, 85, 247, 0.46));
  animation: none;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="ok"]:is([data-percent^="7"], [data-percent^="6"], [data-percent^="5"])):has([data-testid="input-cancel-button"])::after {{
  animation: skin-ok-anim 13.2s steps(1, end) infinite, skin-ok-micro 13.2s ease-in-out infinite, skin-glow-ok 2.6s linear infinite;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="ok"]:is([data-percent^="7"], [data-percent^="6"], [data-percent^="5"])):has([data-testid="input-cancel-button"])::before {{
  opacity: 1;
  filter: saturate(0.88) drop-shadow(0 0 6px rgba(192, 132, 252, 0.50));
  animation: skin-fx-pick 10.5s steps(1, end) infinite, skin-fx-fly 2.1s ease-in-out infinite;
}}

/* Tier 3 (35-49%) */
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="warning"])::after {{
  background-position: {px_x(12)};
  filter: drop-shadow(0 0 8px rgba(167, 139, 250, 0.42));
  animation: none;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="warning"])::before {{
  width: 40px; height: 40px; right: {disp_w + 8}px; bottom: calc(100% + 50px);
  background-image: url("{fx_warn}"); background-size: contain; background-position: center;
  filter: drop-shadow(0 0 5px rgba(196, 181, 253, 0.42)); opacity: 0.78; animation: none;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="warning"]):has([data-testid="input-cancel-button"])::after {{
  animation: skin-warn-anim 2.2s steps(1, end) infinite, skin-warn-breath 2.6s ease-in-out infinite;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="warning"]):has([data-testid="input-cancel-button"])::before {{
  opacity: 1; animation: skin-fx-drift 3.2s ease-in-out infinite;
}}

/* Tier 4 (20-34%) */
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="warning"]:is([data-percent^="2"], [data-percent="30"], [data-percent="31"], [data-percent="32"], [data-percent="33"], [data-percent="34"]))::after {{
  background-position: {px_x(13)};
  filter: brightness(0.90) saturate(0.86) drop-shadow(0 0 7px rgba(139, 92, 246, 0.34));
  animation: none;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="warning"]:is([data-percent^="2"], [data-percent="30"], [data-percent="31"], [data-percent="32"], [data-percent="33"], [data-percent="34"])):has([data-testid="input-cancel-button"])::after {{
  animation: skin-warn-anim 3.2s steps(1, end) infinite, skin-warn-breath 3.6s ease-in-out infinite;
}}

/* Tier 5 (10-19%) */
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="critical"])::after {{
  background-position: {px_x(14)};
  filter: drop-shadow(0 0 9px rgba(251, 113, 133, 0.50));
  animation: none;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="critical"])::before {{
  width: 40px; height: 40px; right: {disp_w + 8}px; bottom: calc(100% + 50px);
  background-image: url("{fx_crit}"); background-size: contain; background-position: center;
  filter: drop-shadow(0 0 6px rgba(251, 113, 133, 0.52)); opacity: 0.78; animation: none;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="critical"]):has([data-testid="input-cancel-button"])::after {{
  animation: skin-crit-anim 1.1s steps(1, end) infinite, skin-crit-quiver 1.3s ease-in-out infinite, skin-glow-crit 2.2s ease-in-out infinite;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="critical"]):has([data-testid="input-cancel-button"])::before {{
  opacity: 1; animation: skin-fx-blink 1.6s ease-in-out infinite;
}}

/* Tier 6 (1-9%) */
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="critical"]:is([data-percent="1"], [data-percent="2"], [data-percent="3"], [data-percent="4"], [data-percent="5"], [data-percent="6"], [data-percent="7"], [data-percent="8"], [data-percent="9"]))::after {{
  background-position: {px_x(15)};
  filter: grayscale(0.28) brightness(0.84) drop-shadow(0 0 8px rgba(251, 113, 133, 0.40));
  opacity: 0.84; animation: none;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="critical"]:is([data-percent="1"], [data-percent="2"], [data-percent="3"], [data-percent="4"], [data-percent="5"], [data-percent="6"], [data-percent="7"], [data-percent="8"], [data-percent="9"])):has([data-testid="input-cancel-button"])::after {{
  animation: skin-crit-anim 1.6s steps(1, end) infinite, skin-weak-quiver 2.0s ease-in-out infinite, skin-glow-crit 2.8s ease-in-out infinite;
}}

/* Tier 7 (0% drained, explicit override over critical executing rule) */
.surface-composer-card:has(.agy-quota-halo-svg[data-percent="0"])::after,
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="critical"][data-percent="0"])::after {{
  background-position: {px_x(15)};
  filter: grayscale(0.62) brightness(0.72) drop-shadow(0 0 8px rgba(251, 113, 133, 0.30));
  opacity: 0.74; animation: none;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-percent="0"]):has([data-testid="input-cancel-button"])::after,
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="critical"][data-percent="0"]):has([data-testid="input-cancel-button"])::after {{
  background-position: {px_x(14)};
  filter: grayscale(0.62) brightness(0.72) drop-shadow(0 0 8px rgba(251, 113, 133, 0.36));
  opacity: 0.76;
  animation: skin-crit-anim 2.2s steps(1, end) infinite, skin-zero-sink 3.6s ease-in-out infinite;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-percent="0"])::before,
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="critical"][data-percent="0"])::before {{
  width: 40px; height: 40px; right: {disp_w + 8}px; bottom: calc(100% + 50px);
  background-image: url("{fx_zero}"); background-size: contain; background-position: center;
  filter: drop-shadow(0 0 6px rgba(251, 113, 133, 0.45)); opacity: 0.78; animation: none;
}}
.surface-composer-card:has(.agy-quota-halo-svg[data-percent="0"]):has([data-testid="input-cancel-button"])::before,
.surface-composer-card:has(.agy-quota-halo-svg[data-tone="critical"][data-percent="0"]):has([data-testid="input-cancel-button"])::before {{
  opacity: 1; animation: skin-fx-blink 2.4s ease-in-out infinite;
}}

@media (prefers-reduced-motion: reduce) {{
  .agy-quota-halo-svg linearGradient stop,
  .agy-quota-halo-svg .agy-quota-halo-glow,
  .surface-composer-card::before,
  .surface-composer-card::after,
  .surface-composer-card:hover::after,
  .surface-composer-card:has([data-testid="input-cancel-button"])::before,
  .surface-composer-card:has([data-testid="input-cancel-button"])::after,
  .surface-composer-card:has(.agy-quota-halo-svg[data-tone="ok"])::before,
  .surface-composer-card:has(.agy-quota-halo-svg[data-tone="ok"])::after,
  .surface-composer-card:has(.agy-quota-halo-svg[data-tone="warning"])::before,
  .surface-composer-card:has(.agy-quota-halo-svg[data-tone="warning"])::after,
  .surface-composer-card:has(.agy-quota-halo-svg[data-tone="critical"])::before,
  .surface-composer-card:has(.agy-quota-halo-svg[data-tone="critical"])::after,
  .surface-composer-card:has(.agy-quota-halo-svg[data-percent="0"])::before,
  .surface-composer-card:has(.agy-quota-halo-svg[data-percent="0"])::after {{
    animation: none !important;
    will-change: auto;
  }}
}}
"""


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Build an Antigravity Skin Studio bundle (Theme Plugin + Powertools CSS).")
    p.add_argument("--home", type=Path, required=True, help="Home wallpaper image (1536x1024 recommended)")
    p.add_argument("--chat", type=Path, required=True, help="Chat wallpaper image (character left, dark right)")
    p.add_argument("--sheet1", type=Path, required=True, help="4x2 sprite sheet 1 (action A 4f + action B 4f)")
    p.add_argument("--sheet2", type=Path, required=True, help="4x2 sprite sheet 2 (action C 4f + tired 2f + weak 2f)")
    p.add_argument("--out-dir", type=Path, required=True, help="Output directory for theme/ and powertools-custom.css")
    p.add_argument("--theme-id", default="custom-skin", help="Theme preset id (lowercase kebab-case)")
    p.add_argument("--theme-label", default="Custom Skin", help="Display label in Antigravity Appearance presets")
    p.add_argument("--plugin-name", default="", help="Plugin name (defaults to <theme-id>-theme)")
    p.add_argument("--home-opacity", type=float, default=0.92, help="Home wallpaper opacity (0, 1]")
    p.add_argument("--chat-opacity", type=float, default=0.54, help="Chat wallpaper opacity (0, 1]")
    p.add_argument("--bg-mode", choices=("auto", "alpha", "green"), default="auto", help="Sprite background mode")
    p.add_argument("--cell-w", type=int, default=224, help="Backing sprite cell width (2x Retina)")
    p.add_argument("--cell-h", type=int, default=216, help="Backing sprite cell height (2x Retina)")
    p.add_argument("--disp-w", type=int, default=112, help="CSS display width in px")
    p.add_argument("--disp-h", type=int, default=108, help="CSS display height in px")
    p.add_argument("--palette-json", type=Path, default=None, help="Optional JSON overriding seeds/syntax/arc colors")
    p.add_argument("--graffiti-sheet", type=Path, default=None, help="Optional custom 6-frame 384x52 SVG graffiti sheet")
    p.add_argument("--logo", type=Path, default=None, help="Optional custom square SVG logo")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    palette = json.loads(json.dumps(DEFAULT_PALETTE))
    if args.palette_json:
        user_pal = json.loads(args.palette_json.read_text(encoding="utf-8"))
        for k in ("mode", "arcOk", "arcMid", "arcWarn", "arcCrit"):
            if k in user_pal:
                palette[k] = user_pal[k]
        for k in ("seeds", "syntax"):
            if k in user_pal and isinstance(user_pal[k], dict):
                palette[k].update(user_pal[k])

    theme_dir = args.out_dir / "theme"
    assets_dir = theme_dir / "assets"
    themes_dir = theme_dir / "themes"
    assets_dir.mkdir(parents=True, exist_ok=True)
    themes_dir.mkdir(parents=True, exist_ok=True)

    fade_rgb = hex_to_rgb(palette["seeds"]["background"])
    save_wallpaper_webp(args.home, assets_dir / "bg-home.webp", fade_rgb, bottom_fade=True, quality=88)
    save_wallpaper_webp(args.chat, assets_dir / "bg-chat.webp", fade_rgb, bottom_fade=False, quality=88)

    logo_text = args.logo.read_text(encoding="utf-8") if args.logo else DEFAULT_LOGO_SVG
    (assets_dir / "logo.svg").write_text(logo_text, encoding="utf-8")

    graffiti_text = args.graffiti_sheet.read_text(encoding="utf-8") if args.graffiti_sheet else DEFAULT_GRAFFITI_SVG
    fx_sheet_uri = svg_b64_uri(graffiti_text)

    s1 = slice_4x2_sheet(args.sheet1, args.bg_mode)
    s2 = slice_4x2_sheet(args.sheet2, args.bg_mode)
    s2[4] = (grade_rgba(s2[4][0], 0.92, 0.88), s2[4][1])
    s2[5] = (grade_rgba(s2[5][0], 0.92, 0.88), s2[5][1])
    s2[6] = (grade_rgba(s2[6][0], 0.80, 0.66), s2[6][1])
    s2[7] = (grade_rgba(s2[7][0], 0.80, 0.66), s2[7][1])
    all_16 = s1 + s2

    candidates = [
        (args.cell_w, args.cell_h, 74),
        (int(args.cell_w * 0.88), int(args.cell_h * 0.88), 72),
        (int(args.cell_w * 0.78), int(args.cell_h * 0.78), 70),
        (int(args.cell_w * 0.68), int(args.cell_h * 0.68), 68),
    ]
    out_css = args.out_dir / "powertools-custom.css"
    for cw, ch, q in candidates:
        frames, sheet_uri, sheet_bytes = build_aligned_sheet(all_16, cw, ch, q)
        css = build_css(sheet_uri, fx_sheet_uri, palette, args.disp_w, args.disp_h)
        raw = css.encode("utf-8")
        print(f"Try {cw}x{ch} q={q}: sheet={sheet_bytes/1024:.1f} KiB, css={len(raw)/1024:.1f} KiB")
        if len(raw) <= 235 * 1024:
            out_css.write_bytes(raw)
            save_preview(frames, args.out_dir / "preview-16frames.png", fade_rgb)
            break
    else:
        print("error: could not fit generated CSS under 235 KiB", file=sys.stderr)
        return 1

    plugin_name = args.plugin_name or f"{args.theme_id}-theme"
    manifest = {
        "name": plugin_name,
        "displayName": args.theme_label,
        "version": "1.0.0",
        "description": f"Translucent Antigravity theme & animated companion skin ({args.theme_label}).",
        "logo": "assets/logo.svg",
    }
    (theme_dir / "plugin.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    theme_json = {
        "id": args.theme_id,
        "label": args.theme_label,
        "mode": palette.get("mode", "dark"),
        "seeds": palette["seeds"],
        "syntax": palette["syntax"],
        "wallpapers": {
            "home": {"src": "assets/bg-home.webp", "rendering": "auto", "opacity": args.home_opacity},
            "chat": {"src": "assets/bg-chat.webp", "rendering": "auto", "opacity": args.chat_opacity},
        },
    }
    (themes_dir / f"{args.theme_id}.json").write_text(json.dumps(theme_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"DONE: theme bundle at {theme_dir}, CSS at {out_css}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
