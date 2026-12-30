# Architecture & Hard-Won Pitfalls

This guide documents the exact two-layer mechanism and every real pitfall discovered while building `agy-skin-studio`.

## Layer 1: Native Antigravity Theme Plugin

Located at `~/.gemini/config/plugins/<dir>/`:

```text
<dir>/
├── plugin.json             # allowed fields only
├── themes/<id>.json        # JSONC, <= 64 KiB
└── assets/
    ├── logo.svg            # <= 512 KiB
    ├── bg-home.webp        # <= 4 MiB
    └── bg-chat.webp        # <= 4 MiB
```

### Critical Rules
- **Core `seeds` must be opaque `#rrggbb`** (`background`, `foreground`, `primary`, `primaryForeground`, `codeForeground`). Passing `#rrggbbaa` drops them silently back to defaults.
- **Extra `seeds` accept alpha (`#rrggbbaa`)** for translucent surfaces: `sidebar`, `card`, `homeGlow`, `border`, `cardBorder`, `sidebarStrong`, `cardStrong`, `borderStrong`, `cardBorderStrong`.
- **Contrast**: body copy (`foreground`), `primaryForeground/primary`, `link`, and `codeForeground` must hit WCAG AA `>= 4.5:1`; `syntax.comment`, `success`, `warning`, `error` `>= 3.0:1`.
- **Wallpaper opacity**: `home: 0.92` works nicely with the built-in vertical fade mask; `chat: 0.54` keeps full-body art bright and legible when paired with frosted glass bubbles.
- **Never edit `~/.gemini/config/config.json`** — always guide the user to apply via `[Display Name](customization://<dir>)`.

## Layer 2: Agy Powertools Custom CSS

Located at `~/.gemini/antigravity/plugin_data/agy-powertools/themes/<id>.css` (hot-reloaded in ~4s, hard limit **256 KiB** UTF-8).

### Verified Stable DOM Hooks
| Element | Selector | Purpose |
| --- | --- | --- |
| Composer card | `.surface-composer-card` | Needs `position: relative; overflow: visible;` for companions. Hosts `::after` (character) and `::before` (graffiti FX). |
| Executing / thinking state | `:has([data-testid="input-cancel-button"])` | Present only while the conversation is executing. |
| Quota halo root | `.agy-quota-halo-root` | Mounted inside `.surface-composer-card` when `composerQuotaHalo` is enabled. |
| Live quota SVG | `.agy-quota-halo-svg` | Exposes `data-tone="ok\|warning\|critical"` and `data-percent="0".."100"`. |
| Halo gradient stops | `.agy-quota-halo-svg linearGradient stop:nth-child(1..3)` | Controls exact arc stroke color — clipped strictly by `stroke-dasharray`! |
| Halo glow path | `.agy-quota-halo-glow` | Outer blur stroke following the exact same intact arc. |
| User message bubble | `[data-testid="user-input-step"]` | Safe target for subtle frosted glass `backdrop-filter`. |
| Model picker panel | `[data-testid="model-selector-panel"]` | Safe target for frosted popover glass. |
| Powertools settings page | `[data-agy-management-page]` | **NEVER hide or override.** |

## Hard-Won Pitfalls & How `build_skin.py` Solves Them

1. **Pillow animated WebP black-frame disposal**:
   - In some Pillow builds without `libwebpmux`, multi-frame RGBA animated WebP leaves opaque black `(0,0,0,255)` ghosts behind transparent frames.
   - **Solution**: Pack all 16 frames into **one horizontal transparent static WebP sprite sheet** stored once in `--jinx-sheet`, and animate cleanly via CSS `steps(1, end)`.

2. **Choppiness from low FPS, bounding-box jitter, and % rounding**:
   - Low FPS (e.g., `12s / 26 steps ≈ 2.16 FPS`) looks like a slideshow.
   - Centering each frame by its full bounding box makes boots jump sideways whenever muzzle flashes or flying hair extend one side.
   - `background-size: 1600% 100%` triggers subpixel jitter on non-integer displays.
   - **Solution**:
     - Run irregular pseudo-random choreography at **~8–11 FPS** (`10.2s` / 100 beats during execution).
     - Anchor every frame horizontally to the **centroid of the bottom 28% alpha band (boots/legs)** at `45%` cell width, while lifting vertically from each row's shared ground baseline so jumps lift off naturally.
     - Use **exact integer CSS pixel offsets** (`1792px × 108px`, `0px`, `-112px`, ..., `-1680px`) with 2× Retina backing frames (`224×216` each).

3. **Unescaped `#` truncates `data:image/svg+xml,...` URLs**:
   - Raw `#` inside percent-encoded SVG data URIs (e.g. `fill="#f472b6"`) is parsed as a URL fragment identifier, silently truncating the SVG so `::before` graffiti disappears.
   - **Solution**: Always encode inline SVGs as **`data:image/svg+xml;base64,...`** and validate by base64-decoding + `ET.fromstring()`.

4. **Flowing border leaking across the broken/used-up quota gap**:
   - Overlaying a full-perimeter `conic-gradient` (`mask-composite: exclude`) draws light even across the empty/used portion of the quota halo.
   - **Solution**: Animate the SVG `<linearGradient>` `<stop>` colors directly with staggered negative delays (`0s`, `-T/3`, `-2T/3`). Because the stroke is clipped by `stroke-dasharray`, the flowing light travels **strictly along the intact remaining quota arc** and stops cleanly at the break.

5. **`0%` + executing CSS specificity leak**:
   - `.card:has([data-tone="critical"]):has([data-testid="input-cancel-button"])` outweighs `.card:has([data-percent="0"])`.
   - **Solution**: Always add explicit `.card:has(.agy-quota-halo-svg[data-tone="critical"][data-percent="0"]):has([data-testid="input-cancel-button"])` overrides at the bottom of the cascade so `0%` stays in its drained tier even during execution.

6. **Idle visual distraction**:
   - Running frantic animations permanently while waiting can feel noisy.
   - **Solution**: Set `animation: none;` on all 7 idle tiers with distinct **static waiting frames** (`0`, `0 dimmed`, `12`, `13`, `14`, `15 pale`, `15 drained`) and hide `ok` graffiti while idle. Awaken full animation + graffiti + faster arc wave only when `:has([data-testid="input-cancel-button"])` matches.

7. **Reduced motion accessibility**:
   - Always include `@media (prefers-reduced-motion: reduce)` disabling animations on Jinx, graffiti FX, and SVG gradient stops.
