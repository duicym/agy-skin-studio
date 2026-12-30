#!/usr/bin/env python3
"""Validate an Antigravity theme plugin bundle and/or Agy Powertools Custom CSS file.

Pure Python standard library (zero external dependencies).
"""

from __future__ import annotations

import argparse
import base64
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

CORE_SEEDS = {"background", "foreground", "primary", "primaryForeground", "codeForeground"}
EXTRA_SEEDS = {
    "sidebar", "card", "homeGlow", "border", "cardBorder", "link",
    "success", "warning", "error", "sidebarStrong", "cardStrong",
    "borderStrong", "cardBorderStrong",
}
ALLOWED_MANIFEST = {
    "name", "description", "logo", "suggestedPrompts", "displayName",
    "version", "author", "homepage", "repository", "disabled",
}
HEX6 = re.compile(r"^#[0-9a-fA-F]{6}$")
HEX6_OR_8 = re.compile(r"^#[0-9a-fA-F]{6}([0-9a-fA-F]{2})?$")


def rel_lum(hex_color: str) -> float:
    h = hex_color.lstrip("#")[:6]
    vals = [int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in vals]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(c1: str, c2: str) -> float:
    l1, l2 = rel_lum(c1), rel_lum(c2)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)


def check_asset(root: Path, rel_src: str) -> None:
    assert not rel_src.startswith("/") and "://" not in rel_src, f"Invalid asset path: {rel_src}"
    p = (root / rel_src).resolve()
    assert p.is_relative_to(root.resolve()), f"Asset escapes plugin directory: {rel_src}"
    assert p.is_file() and not p.is_symlink(), f"Missing or symlink asset: {p}"
    size = p.stat().st_size
    ext = p.suffix.lower()
    if ext in {".webp", ".png", ".jpg", ".jpeg"}:
        assert size <= 4 * 1024 * 1024, f"{p.name} exceeds 4 MiB ({size})"
        print(f"PASS asset {rel_src}: {size / 1024:.1f} KiB (<= 4096 KiB)")
    elif ext == ".svg":
        assert size <= 512 * 1024, f"{p.name} exceeds 512 KiB ({size})"
        txt = p.read_text(encoding="utf-8")
        assert "<!DOCTYPE" not in txt.upper(), f"DTD forbidden in {p.name}"
        assert "<script" not in txt.lower(), f"<script> forbidden in {p.name}"
        elem = ET.fromstring(txt)
        assert elem.tag == "{http://www.w3.org/2000/svg}svg", f"Bad SVG root tag in {p.name}: {elem.tag}"
        print(f"PASS svg   {rel_src}: {size / 1024:.1f} KiB (<= 512 KiB), valid XML")
    else:
        raise AssertionError(f"Unsupported asset extension: {p}")


def verify_theme(theme_root: Path) -> None:
    root = theme_root.resolve()
    manifest = json.loads((root / "plugin.json").read_text(encoding="utf-8"))
    extra_keys = set(manifest.keys()) - ALLOWED_MANIFEST
    assert not extra_keys, f"Disallowed plugin.json keys: {extra_keys}"
    print(f"PASS manifest: name={manifest.get('name')}, version={manifest.get('version')}")
    if "logo" in manifest:
        check_asset(root, manifest["logo"])

    theme_files = sorted((root / "themes").glob("*.json"))
    assert 1 <= len(theme_files) <= 32, f"Invalid theme count: {len(theme_files)}"
    seen_ids: set[str] = set()
    for tf in theme_files:
        size = tf.stat().st_size
        assert size <= 64 * 1024, f"{tf.name} exceeds 64 KiB ({size})"
        data = json.loads(tf.read_text(encoding="utf-8"))
        tid = data["id"]
        assert tid not in seen_ids, f"Duplicate theme id: {tid}"
        seen_ids.add(tid)
        assert data.get("mode", "dark").lower() in {"dark", "light"}

        seeds = data["seeds"]
        for k in CORE_SEEDS:
            assert k in seeds and HEX6.match(seeds[k]), f"Core seed {k}={seeds.get(k)} must be opaque #rrggbb"
        for k, v in seeds.items():
            if k in EXTRA_SEEDS:
                assert HEX6_OR_8.match(v), f"Invalid extra seed {k}={v}"

        bg = seeds["background"]
        checks = {
            "fg": (contrast(seeds["foreground"], bg), 4.5),
            "primary": (contrast(seeds["primaryForeground"], seeds["primary"]), 4.5),
            "link": (contrast(seeds["link"], bg), 4.5),
            "code": (contrast(seeds["codeForeground"], bg), 4.5),
            "comment": (contrast(data["syntax"]["comment"], bg), 3.0),
            "ok": (contrast(seeds["success"], bg), 3.0),
            "warn": (contrast(seeds["warning"], bg), 3.0),
            "err": (contrast(seeds["error"], bg), 3.0),
        }
        for name, (ratio, threshold) in checks.items():
            assert ratio >= threshold, f"Low {name} contrast: {ratio:.2f}:1 (< {threshold}:1)"
        summary = " ".join(f"{k}={v[0]:.2f}:1" for k, v in checks.items())
        print(f"PASS theme {tf.name} ({size / 1024:.2f} KiB, id={tid}): {summary}")

        for surf, cfg in data.get("wallpapers", {}).items():
            assert surf in {"home", "chat", "chatColumn"}, f"Unknown wallpaper surface: {surf}"
            assert 0 < cfg.get("opacity", 1) <= 1, f"Invalid opacity for {surf}"
            assert cfg.get("rendering", "auto") in {"auto", "pixelated"}, f"Invalid rendering for {surf}"
            check_asset(root, cfg["src"])


def verify_css(css_path: Path) -> None:
    raw = css_path.read_bytes()
    assert len(raw) <= 256 * 1024, f"Custom CSS exceeds 256 KiB limit: {len(raw)} bytes"
    css = raw.decode("utf-8")
    nc = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    assert nc.count("{") == nc.count("}"), f"Unbalanced braces: {nc.count('{')} vs {nc.count('}')}"
    assert "data-agy-management-page" not in nc, "Custom CSS must never alter [data-agy-management-page]"
    assert "data:image/svg+xml," not in nc, "Use base64 data:image/svg+xml;base64,... to avoid '#' truncation"
    assert "prefers-reduced-motion" in nc, "Missing @media (prefers-reduced-motion: reduce)"

    webp_uris = re.findall(r"data:image/webp;base64,([A-Za-z0-9+/=]+)", nc)
    for u in webp_uris:
        b = base64.b64decode(u, validate=True)
        assert b[:4] == b"RIFF" and b[8:12] == b"WEBP", "Invalid WebP header in data URI"

    svg_uris = re.findall(r"data:image/svg\+xml;base64,([A-Za-z0-9+/=]+)", nc)
    for u in svg_uris:
        ET.fromstring(base64.b64decode(u, validate=True))

    print(
        f"PASS css   {css_path.name}: {len(raw) / 1024:.1f} KiB (<= 256.0 KiB), "
        f"braces={nc.count('{')}, webp_uris={len(webp_uris)}, svg_b64_uris={len(svg_uris)}"
    )


def main() -> int:
    p = argparse.ArgumentParser(description="Validate Antigravity Skin Studio theme bundles and Powertools CSS.")
    p.add_argument("--theme", type=Path, default=None, help="Path to theme plugin directory")
    p.add_argument("--css", type=Path, default=None, help="Path to Agy Powertools Custom CSS file")
    args = p.parse_args()
    if not args.theme and not args.css:
        p.error("Provide at least one of --theme or --css")
    if args.theme:
        verify_theme(args.theme)
    if args.css:
        verify_css(args.css)
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
