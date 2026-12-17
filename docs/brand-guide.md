# Habib Research Lab brand guide

December 2026. This guide covers habibresearchlab.org. Neo Axis, NutriAxis and Habib Research Logger can follow it as well. The site applies it through `brand.css`, which every page loads after its own styles.

## Identity (approved December 2026)

- **Name:** Habib Research Lab
- **Tagline:** Software Development • Scientific Research • Digital Innovation
- **Description:** Habib Research Lab is a Canadian software development and scientific research business dedicated to creating innovative digital solutions across healthcare, education, research and everyday technology.
- **Footer on every page:** name, tagline, "© [year] Habib Research Lab. All rights reserved." (the year is set by a one-line script, 2026 as fallback), and "Registered in Manitoba, Canada | Registry No. 10289486".

Use this wording exactly. Don't describe the lab as incorporated, approved by a regulator, affiliated with an institution or a verified developer.

**Adding an app.** Add a card to the home page grid (`#pgrid`) with a `data-k` category. An existing category (`clinical`, `education`, `research`) joins its filter; a new one, such as `productivity` for an everyday app, gets its own filter button automatically. Neo Axis and NutriAxis stay first, under "Flagship products". Mark anything not yet available as coming soon or planned.

## The idea

One red trace on calm clinical neutrals. The mark is a single pulse beat, taken from the ECG line that already ran across the site's home page. Red is kept for the trace and for things you act on. Everything else stays quiet: deep ink, light paper, grey text.

## Logo

| File | Use |
|---|---|
| `brand/logo-mark.svg` | The mark alone: a red rounded square with a white trace. App icons, favicons, avatars. |
| `favicon.svg` | The same mark, served as the site's favicon. |
| `brand/logo-lockup.svg` | Mark + wordmark, ink text, for light backgrounds. |
| `brand/logo-lockup-dark.svg` | Mark + wordmark, light text, for dark backgrounds. |
| `docs/brand/logo-*.png` | Exact renders of the three SVGs, drawn with the real typeface at 2x. |

**The wordmark typeface.** The lockup SVGs set "Habib Research Lab" in Source Serif 4 SemiBold. Its width is fixed with `textLength`, so the proportions hold whatever font draws it. An SVG opened on its own, or placed as an `<img>`, can't load webfonts. Unless Source Serif 4 is installed on that computer, the wordmark falls back to Georgia. For print, signage, or any place the exact letterforms matter, use the PNG renders. Or open the SVG in a design tool with Source Serif 4 installed and convert the text to outlines there.

**Clear space.** Keep space around the lockup at least half the mark's height on every side. For the 40 px mark in the SVG, that's 20 px.

**Minimum size.** The mark alone works down to 16 px: the trace is drawn thick enough for a browser tab. Keep the lockup at least 24 px tall on screen, so the wordmark stays readable.

**On dark backgrounds.** The red tile against the lab's ink (#15201D) measures 2.97:1, just under the 3:1 guide for graphics. Logos are exempt from that guide, and the white trace inside the tile (5.6:1 against red) is what makes the mark readable. Don't add an outline.

## Colour

| Name | Hex | Use |
|---|---|---|
| Trace red | `#C62828` | The mark, primary buttons, focus rings, the red line on top of the footer, small accents |
| Deep red | `#8E1414` | Hover and pressed states; red text on tinted fills |
| Light red | `#FF8A80` | Red on dark backgrounds (text, focus) |
| Red soft | `#FBE9E7` | Tinted fills such as chips |
| Ink | `#15201D` | Main text on light; dark surfaces (hero, nav, footer) |
| Paper | `#F3F6F5` | Light page background |
| Slate | `#4A5854` | Secondary text on light |
| Mist | `#D8DEDC` | Lines and borders on light |
| Frost | `#EEF3F1` | Text on dark |
| Haze | `#A9B8B4` | Secondary text on dark |

In CSS these are the custom properties `--hrl-red`, `--hrl-red-deep`, `--hrl-red-light`, `--hrl-red-soft`, `--hrl-ink`, `--hrl-paper`, `--hrl-slate`, `--hrl-mist`, `--hrl-frost` and `--hrl-haze`.

**Contrast (WCAG 2 AA).** These text pairs were measured:
- ink on paper 15.4:1
- slate on paper 6.9:1
- trace red on paper 5.2:1
- white on trace red 5.6:1
- frost on ink 14.9:1
- haze on ink 8.1:1
- light red on ink 7.3:1
- deep red on red soft 7.9:1

All pass the 4.5:1 that body text needs.

**Product accents.** Each product keeps its own accent colour on its own page and in its spotlight on the home page. The lab's red, ink and type stay the same around them.

| Product | Accent |
|---|---|
| Neo Axis | green `#1B7F3B`, and `#6FD68F` on dark |
| NutriAxis | teal `#2EE59D` |
| Habib Research Logger | green `#4CD964` |

## Type

- **Source Serif 4, SemiBold (600):** display headings (page titles, section titles) and the wordmark. Letter spacing −0.012em, line height 1.06 for page titles and 1.14 for section titles.
- **Inter, 400 to 700:** everything else, including body text, card titles, buttons, labels and forms.

Both come from Google Fonts and are free. Card titles and other small headings stay in Inter, which reads better at small sizes.

## Do

- Write labels and buttons in sentence case.
- Keep red for the mark, the trace and actions. Body text is never red.
- Give the logo its clear space, and use the dark lockup on dark backgrounds.
- Use the product's accent colour on that product's own page.

## Don't

- Don't stretch, rotate, recolour or add effects (shadows, glows, gradients) to the mark.
- Don't put the light lockup on a light background, or the ink lockup on a dark one.
- Don't set a single word of a headline in a different colour or style to make it stand out.
- Don't use red for warnings or errors in the lab's own pages. In clinical screens red already means alarm; keep it for the brand and for actions.
- Don't introduce other typefaces.

## Share images

`og-image.png` (home, privacy, terms), `og-nutri-axis.png` and `og-research-logger.png` are 1200×630. Each shows the lockup, the page's own title and the trace on the ink background. The product images add a short bar in the product's accent colour. The Neo Axis page keeps the Neo Axis app icon. To regenerate them, edit `docs/brand/og-template.html` and run `python docs/brand/render.py` from the repository root. It needs Playwright, Chrome and network access for the fonts.
