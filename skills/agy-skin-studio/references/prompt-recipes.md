# Image Generation Prompt Recipes

All 4 images use landscape `1536x1024` (`3:2`). Keeping wording focused on high-gloss fantasy/game key-visual aesthetics avoids false-positive moderation rejections while delivering sharp, dramatic splash art.

## 1. Full-Body Home Wallpaper (`bg-home.png`, `1536x1024`)

```text
Wide 3:2 cinematic fantasy game splash-art illustration showing the ENTIRE head-to-toe
full-body figure of <CHARACTER DESCRIPTION> perched dynamically on <HIGH LEDGE / GIRDER>
above <CITY / ENVIRONMENT> at night. Full-body wide shot with generous sky headroom and
boots completely inside the frame: tall slender athletic proportions, long legs, <OUTFIT
DETAILS>, <HAIR / SIGNATURE FEATURES>. Dramatic <PRIMARY NEON> and <SECONDARY NEON>
rim lighting framing the entire silhouette amid swirling translucent mist, glowing
<ACCENT SHARDS>, and stardust against a deep <DARK BG HEX> starry sky fading darker at
the bottom. High-gloss polished digital painting, tasteful PG-13 game key visual, zero
text, zero watermark, zero UI, zero borders.
```

## 2. Full-Body Chat Wallpaper (`bg-chat.png`, `1536x1024`)

```text
Wide 3:2 atmospheric fantasy game key-visual background illustration. Place the ENTIRE
head-to-toe full-body figure of <CHARACTER DESCRIPTION> cleanly in the LEFT 40% of the
frame, perched gracefully on <GLOWING CRYSTAL / LEDGE> with full figure and boots
completely visible inside the frame. Keep the CENTER AND RIGHT 60% of the canvas a calm,
dark, low-contrast deep <DARK BG HEX> starry nebula sky with soft translucent mist so
overlaid white text is effortlessly readable. Dramatic <PRIMARY NEON> and <SECONDARY NEON>
rim lighting on the silhouette, polished high-gloss digital painting, tasteful PG-13 game
key visual, zero text, zero watermark, zero UI, zero borders.
```

## 3. Sequential Sprite Sheet 1 (`sheet1.png`, `1536x1024`, 4x2 = 8 Frames)

```text
2D anime chibi game sprite animation sheet of <CHARACTER> arranged in an EXACT 4 columns
by 2 rows grid (8 cleanly separated full-body chibi frames of the EXACT SAME character:
identical proportions, <HAIR>, <EYES>, <OUTFIT>, boots, crisp bold dark anime outlines)
isolated on a completely transparent background (or flat solid #00FF00 chroma-green if
transparency is unavailable). Wide empty space between every frame so NO frames touch or
overlap. NO grid lines, NO boxes, NO borders, NO labels, NO text, NO floor shadows.
Top row (4 sequential continuous frames of <ACTION A, e.g. rapid-fire gadget>):
  Col 1: Ready brace pose, confident grin.
  Col 2: Burst starts — bright flash/effect, slight kickback, hair whipping upward.
  Col 3: Peak action — bigger stylized spark burst, leaning back laughing wildly, hair high.
  Col 4: Follow-through — curling smoke puff, playful wink as hair settles.
Bottom row (4 sequential continuous frames of <ACTION B, e.g. toss-and-catch prop>):
  Col 1: Slight crouch holding prop with excited eyes.
  Col 2: Springing onto tiptoes tossing prop upward.
  Col 3: Prop spinning overhead with spark, winking with one leg kicked up.
  Col 4: Clean landing catch with proud triumphant grin.
```

## 4. Sequential Sprite Sheet 2 (`sheet2.png`, `1536x1024`, 4x2 = 8 Frames)

```text
2D anime chibi game sprite animation sheet of <CHARACTER> arranged in an EXACT 4 columns
by 2 rows grid (8 cleanly separated full-body chibi frames of the EXACT SAME character,
identical proportions, <HAIR>, <EYES>, <OUTFIT>, boots, crisp bold dark anime outlines)
isolated on a completely transparent background (or flat solid #00FF00 chroma-green).
Wide empty space between every frame so NO frames touch or overlap. NO grid lines, NO
boxes, NO borders, NO labels, NO text, NO floor shadows.
Top row (4 sequential continuous frames of <ACTION C, e.g. signature heavy blast>):
  Col 1: Resting weapon/prop on shoulder, confident grin.
  Col 2: Charging up — glowing core/muzzle opening, excited squinting aim.
  Col 3: Peak blast — bright comic flame cloud, recoiling back with hair whipping.
  Col 4: Cute smoke ring floating out, happy laugh with eyes closed.
Bottom row (2-frame sleepy + 2-frame weak crying):
  Col 1: Tired sleepy pose leaning cheek on hand, half-drooped eyes, soft pout.
  Col 2: Same tired pose blinking eyes fully shut in a soft sleepy yawn, faint bubbles.
  Col 3: Visibly weak exhausted slump, misty half-closed teary eyes, pale flush, limp arms.
  Col 4: Same weak pose shivering slightly lower with rolling teardrops and dizzy face.
```

## Moderation-Friendly Tips
- Prefer `"polished PG-13 game key visual"`, `"athletic silhouette"`, `"dramatic neon rim lighting"`, `"stylish sleeveless vest"`, `"over-the-shoulder look"` over overly explicit body adjectives that can trigger false-positive safety rejections on image endpoints.
- Always request **zero text, zero grid lines, zero floor shadows**, and **wide gaps** between cells so `build_skin.py` valley-slices cleanly with zero foreground cuts.
