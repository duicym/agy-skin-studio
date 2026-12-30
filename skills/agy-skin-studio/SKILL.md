---
name: agy-skin-studio
description: >-
  Use when the user asks to skin, restyle, or theme Google Antigravity with
  translucent frosted glassmorphism, full-body custom wallpapers, a top-right
  composer animated companion (frame-by-frame sprite sheet), 7-tier real-time
  quota-reactive weakness states, and an intact-arc flowing neon border via Agy
  Powertools Custom CSS, or asks to install the bundled Jinx Shimmer preset.
---

# Antigravity Skin Studio (反重力换肤工坊)

Build and install cohesive, high-craft **two-layer Antigravity skins**:

1. **Layer 1 — Native Antigravity Theme Plugin** (`~/.gemini/config/plugins/<id>/`):
   translucent palette (`seeds` + `#rrggbbaa` extra seeds), WCAG AA `syntax`, and
   full-body `home` / `chat` `.webp` wallpapers.
2. **Layer 2 — Agy Powertools Custom CSS** (`~/.gemini/antigravity/plugin_data/agy-powertools/themes/<target>.css`, hot-reloaded in ~4s, hard limit `256 KiB` UTF-8):
   real `backdrop-filter` frosted glassmorphism, a **16-frame 2x Retina boots-aligned sprite sheet** anchored on `.surface-composer-card::after`, **7-tier real-time quota weakness** (`100% -> 0%`), **idle-still / executing-animated** state switching, a **6-frame base64 SVG graffiti FX sheet**, and an **intact-arc flowing neon border** driven strictly along the remaining quota SVG arc.

> For deep technical specs and real pitfalls, read [references/architecture.md](./references/architecture.md).
> For reusable image generation prompt templates, read [references/prompt-recipes.md](./references/prompt-recipes.md).

## Fast Path: Install the Ready-Made Jinx Shimmer Preset

When the user wants to apply the bundled Jinx Shimmer preset directly:

```bash
python3 skills/agy-skin-studio/scripts/install_preset.py presets/jinx-shimmer --dry-run
python3 skills/agy-skin-studio/scripts/install_preset.py presets/jinx-shimmer
```

Notes:
- `--css-target` defaults to `pixel-mascots` (auto-backs up any existing file before overwriting).
- Never modify files inside `~/.gemini/config/plugins/agy-powertools/` or `settings.json`.
- After installing, link `[Jinx Shimmer · 紫晶金克丝主题](customization://jinx-shimmer-theme)` so the user can click **Apply** under **Themes**, and remind them to keep **Custom CSS** (`pixel-mascots`) and **Composer Quota Halo** enabled in Agy Powertools.

## Custom Skin Workflow (Any Character / Palette)

### Step 1: Clarify Preferences Before Generating
Ask concisely for:
- **Character / aesthetic & mode** (default Dark translucent; pick accent palette).
- **Wallpaper framing** (full-body `1536x1024` landscape Home + left-framed dark-right Chat).
- **Composer companion actions** (3 energetic 4-frame loops + 2-frame tired + 2-frame weak = 16 frames total).
- **Quota border tone** (semantic green/amber/red vs. matching custom accent gradient).
- **Image generator choice**: respect the user's preferred image tool (default built-in image generator if available; only use third-party tools when explicitly authorized).

### Step 2: Generate Assets
Follow [references/prompt-recipes.md](./references/prompt-recipes.md) to produce 4 landscape `1536x1024` assets:
1. `bg-home.png`: full-body head-to-toe splash art with dark bottom edge.
2. `bg-chat.png`: full-body character in the **left ~40%**, calm dark starry space in the **right ~60%**.
3. `sheet1.png`: `4x2` grid (8 frames) — Row 0 action loop A (4f), Row 1 action loop B (4f).
4. `sheet2.png`: `4x2` grid (8 frames) — Row 0 action loop C (4f), Row 1 Tired (2f) + Weak (2f).

Visually inspect every generated image before building: check full head-to-toe framing, zero text/watermarks, calm dark right side on `bg-chat`, and clean gaps between all 8 frames in each sheet (no overlapping limbs/weapons).

### Step 3: Build Theme Bundle & Hot-Reload CSS
Use [scripts/build_skin.py](./scripts/build_skin.py) (requires Python 3 + Pillow):

```bash
python3 skills/agy-skin-studio/scripts/build_skin.py \
  --home path/to/bg-home.png \
  --chat path/to/bg-chat.png \
  --sheet1 path/to/sheet1.png \
  --sheet2 path/to/sheet2.png \
  --out-dir ./my-skin-output \
  --theme-id my-custom-skin \
  --theme-label "My Custom Skin" \
  --plugin-name my-custom-skin-theme
```

Key flags:
- `--home-opacity 0.92`, `--chat-opacity 0.54`
- `--cell-w 224 --cell-h 216 --disp-w 112 --disp-h 108` (automatically steps down if CSS exceeds `235 KiB`)
- `--bg-mode auto` (`auto` detects native RGBA alpha vs. flat `#00FF00` chroma-green background)
- `--graffiti-sheet path/to/custom-fx.svg` (optional custom 6-frame `384x52` SVG graffiti sheet)
- `--palette-json path/to/palette.json` (optional custom `seeds`, `syntax`, and halo/glow color overrides)

Inspect the generated `preview-16frames.png` contact sheet before installing to confirm spotless cutouts, zero weapon clipping, and boots locked to the vertical anchor line.

### Step 4: Validate Everything
Run [scripts/verify_skin.py](./scripts/verify_skin.py) (pure Python stdlib):

```bash
python3 skills/agy-skin-studio/scripts/verify_skin.py \
  --theme ./my-skin-output/theme \
  --css ./my-skin-output/powertools-custom.css
```

Must print `ALL CHECKS PASSED`:
- Valid `plugin.json` manifest (allowed fields only) & theme JSON (`<= 64 KiB`).
- Core `seeds` strictly opaque `#rrggbb`; extra `seeds` `#rrggbb` or `#rrggbbaa`.
- WCAG AA contrast (`fg/bg >= 4.5`, `primaryFg/primary >= 4.5`, `link/bg >= 4.5`, `codeFg/bg >= 4.5`, `comment/bg >= 3.0`).
- `.webp <= 4 MiB`, `.svg <= 512 KiB`, valid UTF-8 XML without DTD/`<script>`.
- Custom CSS `<= 256 KiB` UTF-8, balanced braces, valid base64 WebP sheet & base64 SVGs (zero unescaped `#` in `data:image/svg+xml`), never targets `[data-agy-management-page]`.

### Step 5: Install & Hand Back
```bash
python3 skills/agy-skin-studio/scripts/install_preset.py ./my-skin-output
```
Then guide the user:
1. Open `[<Display Name>](customization://<plugin-dir>)` and click **Apply** under **Themes** (refresh or restart if desktop UI cache has not surfaced the new folder yet).
2. In **Agy Powertools**, ensure **Custom CSS** (matching `--css-target`) and **Composer Quota Halo** are enabled (~4s hot-reload).
3. To revert anytime: pick `Default` under **Settings > Appearance > Preset**, and toggle off or reset Custom CSS in Powertools.
