# Everkind Co. — POD Gift Designs

Original print-on-demand gift designs inspired by the niche mix of faith, motivational typography, nature/wildlife, and holiday gifts. **All artwork and slogans in this repo are original**—nothing is copied from reference store screenshots or third-party catalogs.

## Collection

**Brand:** Everkind Co.  
**Tagline:** Gifts that feel like home  
**Design count:** 12 concepts across faith, motivational, nature, holiday, and love/gifting themes

| Design | Theme | Primary products | From |
| --- | --- | --- | --- |
| Rooted in Grace | Faith | Mug, tee, tote, poster | $14.99 |
| Walk by Faith | Faith | Tee, hoodie, mug, poster | $16.99 |
| Peace Like a River | Faith | Poster, mug, journal, tote | $15.99 |
| Bloom Anyway | Motivational | Tote, tee, mug, phone case | $14.99 |
| Still Rising | Motivational | Mug, poster, tee, hoodie | $14.99 |
| Progress Over Perfect | Motivational | Journal, tee, mug, poster | $15.99 |
| Forest Whisper | Nature | Poster, tote, tee, mug | $16.99 |
| Mountain Quiet | Nature | Poster, canvas, mug, phone case | $16.99 |
| Merry Little Moments | Holiday | Mug, ornament, tee, tote | $12.99 |
| Cocoa & Candlelight | Holiday | Candle, ornament, mug, poster | $12.99 |
| Joy to Gather | Holiday | Ornament, mug, tote, tee | $12.99 |
| Side by Side | Love | Mug, tee, poster, phone case | $14.99 |

## Open the catalog

No build step required.

```bash
# From the repo root — open in a browser
open catalog/index.html          # macOS
xdg-open catalog/index.html      # Linux
start catalog/index.html         # Windows
```

Or serve locally for clean asset paths:

```bash
python3 -m http.server 8080
# then visit http://localhost:8080/catalog/
```

The storefront grid lists each design with **From $X USD** pricing. Detail pages show the artwork on **2–4 CSS product mockups** (mug, tee, hoodie, tote, poster, ornament, phone case, candle, journal).

## Repo layout

```
designs/
  manifest.json          # Brand + design inventory
  svg/                   # Original design assets (SVG)
catalog/
  index.html             # Browsable storefront
  designs/*.html         # Per-design detail + mockups
  css/styles.css
  js/catalog.js
  generate_pages.py      # Regenerates detail pages from manifest
README.md
```

## Design inventory (assets)

All masters live in `designs/svg/`:

- `rooted-in-grace.svg`
- `walk-by-faith.svg`
- `peace-like-a-river.svg`
- `bloom-anyway.svg`
- `still-rising.svg`
- `progress-over-perfect.svg`
- `forest-whisper.svg`
- `mountain-quiet.svg`
- `merry-little-moments.svg`
- `cocoa-candlelight.svg`
- `joy-to-gather.svg`
- `side-by-side.svg`
- `everkind-mark.svg` (brand mark)

Machine-readable catalog data: `designs/manifest.json`.

Regenerate detail HTML after editing the manifest:

```bash
python3 catalog/generate_pages.py
```

## Printful / Gelato export notes

These SVGs are print-ready starting points. Before uploading to Printful, Gelato, or similar:

1. **Export size** — For most apparel chest prints, export PNG at **4500×5400 px** (or the provider’s template). For mugs, use the cylindrical template width (often ~2625×1131 px or provider-specific). Ornaments are typically square (**~2900×2900 px**).
2. **SVG → PNG** — Open in Figma, Illustrator, Inkscape, or use a CLI:
   ```bash
   # Example with Inkscape
   inkscape designs/svg/rooted-in-grace.svg -w 4500 -h 4500 -o designs/exports/rooted-in-grace.png
   ```
3. **Color** — Artwork uses RGB for screen. Convert to the provider’s recommended profile (often sRGB) unless they request CMYK for a specific product.
4. **Safe zones** — Keep critical text ~5–10% inside the trim; mockups in this catalog are illustrative, not production templates.
5. **Backgrounds** — Designs assume **transparent or white product bases**. For dark apparel, invert or recolor text in your editor before export.
6. **Reuse** — The same master graphic is intended to scale across mugs, tees, totes, posters, and ornaments—matching common POD catalog practice.

## Creative notes

- Slogans and illustrations are newly written/drawn for this collection.
- Style family: clean centered graphics, bold sans + elegant script, soft gift-shop palettes (forest, cranberry, brass, cream paper).
- Reference screenshots informed **category mix and niche only**—not artwork, characters, or copy.

## License

Original designs in this repository are provided for the Everkind Co. catalog demo. Confirm licensing before commercial fulfillment if you fork or redistribute.
