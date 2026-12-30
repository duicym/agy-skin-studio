#!/usr/bin/env python3
"""Safely install an Antigravity Skin Studio preset (Theme Plugin + Powertools Custom CSS).

- Copies theme/ to ~/.gemini/config/plugins/<plugin-name>/
- Backs up any existing CSS target and copies powertools-custom.css to
  ~/.gemini/antigravity/plugin_data/agy-powertools/themes/<css-target>.css
- Never touches ~/.gemini/config/plugins/agy-powertools/ or settings.json.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Install a Skin Studio preset safely (cross-platform).")
    p.add_argument("preset_dir", type=Path, help="Preset directory containing theme/ and powertools-custom.css")
    p.add_argument("--css-target", default="pixel-mascots", help="Powertools CSS theme ID (default: pixel-mascots)")
    p.add_argument("--plugin-dir-name", default="", help="Override target folder name under ~/.gemini/config/plugins/")
    p.add_argument("--theme-only", action="store_true", help="Install only the native Antigravity theme plugin")
    p.add_argument("--css-only", action="store_true", help="Install only the Powertools Custom CSS file")
    p.add_argument("--dry-run", action="store_true", help="Show planned actions without modifying any files")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    preset = args.preset_dir.resolve()
    if not preset.is_dir():
        print(f"error: preset directory not found: {preset}", file=sys.stderr)
        return 1

    home = Path.home()
    plugins_root = home / ".gemini" / "config" / "plugins"
    pt_themes_root = home / ".gemini" / "antigravity" / "plugin_data" / "agy-powertools" / "themes"

    install_theme = not args.css_only
    install_css = not args.theme_only

    if install_theme:
        src_theme = preset / "theme"
        manifest_path = src_theme / "plugin.json"
        if not manifest_path.is_file():
            print(f"error: missing {manifest_path}", file=sys.stderr)
            return 1
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        dir_name = args.plugin_dir_name or manifest.get("name") or preset.name
        dst_theme = plugins_root / dir_name
        print(f"[theme] {src_theme} -> {dst_theme}")
        if not args.dry_run:
            plugins_root.mkdir(parents=True, exist_ok=True)
            if dst_theme.exists():
                shutil.rmtree(dst_theme)
            shutil.copytree(src_theme, dst_theme)
        print(f"  Apply in Antigravity: customization://{dir_name}")

    if install_css:
        src_css = preset / "powertools-custom.css"
        if not src_css.is_file():
            print(f"error: missing {src_css}", file=sys.stderr)
            return 1
        dst_css = pt_themes_root / f"{args.css_target}.css"
        print(f"[css]   {src_css} -> {dst_css}")
        if not args.dry_run:
            pt_themes_root.mkdir(parents=True, exist_ok=True)
            if dst_css.is_file():
                stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
                bak = dst_css.with_name(f"{dst_css.name}.{stamp}.bak")
                shutil.copy2(dst_css, bak)
                print(f"  Backed up existing CSS to {bak}")
            shutil.copy2(src_css, dst_css)
        print("  Tip: ensure Custom CSS & Composer Quota Halo are enabled in Agy Powertools (~4s hot-reload).")

    if args.dry_run:
        print("DRY RUN complete (no files changed).")
    else:
        print("INSTALL complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
