#!/usr/bin/env python3
"""Generate catalog detail pages from designs/manifest.json."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "designs" / "manifest.json").read_text())
OUT = ROOT / "catalog" / "designs"
OUT.mkdir(parents=True, exist_ok=True)

SURFACE_MARKUP = {
    "mug": """
      <div class="mockup">
        <h3>Ceramic Mug · From $14.99 USD</h3>
        <div class="mockup-stage">
          <div class="mug">
            <div class="mug-handle"></div>
            <div class="mug-body"><img src="{src}" alt="{title} on mug"></div>
          </div>
        </div>
      </div>""",
    "tee": """
      <div class="mockup">
        <h3>Unisex Tee · From $24.99 USD</h3>
        <div class="mockup-stage">
          <div class="tee">
            <div class="tee-body">
              <div class="tee-neck"></div>
              <img src="{src}" alt="{title} on tee">
            </div>
          </div>
        </div>
      </div>""",
    "hoodie": """
      <div class="mockup">
        <h3>Pullover Hoodie · From $44.99 USD</h3>
        <div class="mockup-stage">
          <div class="hoodie">
            <div class="hoodie-body">
              <div class="hoodie-hood"></div>
              <img src="{src}" alt="{title} on hoodie">
            </div>
          </div>
        </div>
      </div>""",
    "tote": """
      <div class="mockup">
        <h3>Canvas Tote · From $19.99 USD</h3>
        <div class="mockup-stage">
          <div class="tote">
            <div class="tote-bag"><img src="{src}" alt="{title} on tote"></div>
          </div>
        </div>
      </div>""",
    "poster": """
      <div class="mockup">
        <h3>Art Poster · From $16.99 USD</h3>
        <div class="mockup-stage">
          <div class="poster"><img src="{src}" alt="{title} poster"></div>
        </div>
      </div>""",
    "canvas": """
      <div class="mockup">
        <h3>Canvas Print · From $32.99 USD</h3>
        <div class="mockup-stage">
          <div class="poster" style="box-shadow: 8px 8px 0 rgba(47,90,66,0.12);"><img src="{src}" alt="{title} canvas"></div>
        </div>
      </div>""",
    "ornament": """
      <div class="mockup">
        <h3>Ceramic Ornament · From $12.99 USD</h3>
        <div class="mockup-stage">
          <div class="ornament">
            <div class="ornament-hook"></div>
            <div class="ornament-cap"></div>
            <div class="ornament-disc"><img src="{src}" alt="{title} ornament"></div>
          </div>
        </div>
      </div>""",
    "phone": """
      <div class="mockup">
        <h3>Phone Case · From $18.99 USD</h3>
        <div class="mockup-stage">
          <div class="phone">
            <div class="phone-screen"><img src="{src}" alt="{title} phone case"></div>
          </div>
        </div>
      </div>""",
    "candle": """
      <div class="mockup">
        <h3>Soy Candle · From $22.99 USD</h3>
        <div class="mockup-stage">
          <div class="candle">
            <div class="candle-flame"></div>
            <div class="candle-jar"><img src="{src}" alt="{title} candle"></div>
          </div>
        </div>
      </div>""",
    "journal": """
      <div class="mockup">
        <h3>Hardcover Journal · From $15.99 USD</h3>
        <div class="mockup-stage">
          <div class="journal"><img src="{src}" alt="{title} journal"></div>
        </div>
      </div>""",
}

PRODUCT_LABELS = MANIFEST["productTypes"]

DETAIL_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · Everkind Co.</title>
  <meta name="description" content="{description}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../css/styles.css">
</head>
<body>
  <header class="site-header">
    <div class="nav">
      <a class="brand" href="../index.html">
        <svg class="brand-mark" viewBox="0 0 56 56" aria-hidden="true">
          <path d="M28 48 C28 28 48 8 56 8 C56 28 40 48 28 48 Z" fill="#3D6B4F"/>
          <path d="M28 48 C28 28 8 8 0 8 C0 28 16 48 28 48 Z" fill="#2F5A42"/>
          <line x1="28" y1="48" x2="28" y2="12" stroke="#F4F6F2" stroke-width="2"/>
        </svg>
        <div class="brand-text">
          <div class="brand-name">Everkind<span>CO.</span></div>
          <div class="brand-tag">Gifts that feel like home</div>
        </div>
      </a>
      <nav class="nav-links" aria-label="Primary">
        <a href="../index.html#collection">Collection</a>
        <a href="../index.html#themes">Themes</a>
        <a href="../../README.md">Export notes</a>
      </nav>
    </div>
  </header>

  <main>
    <div class="detail-hero">
      <div class="crumb"><a href="../index.html">Catalog</a> / {theme_label} / {title}</div>
    </div>

    <section class="detail-layout">
      <div class="detail-art">
        <img src="{asset}" alt="{title} design artwork">
      </div>
      <div class="detail-info">
        <div class="detail-meta">
          <span class="theme-badge" style="position:static">{theme_label}</span>
        </div>
        <h1>{title}</h1>
        <p class="lead">{description}</p>
        <p class="detail-price">From ${price:.2f} USD</p>
        <p style="margin:0 0 0.4rem;font-size:0.85rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--muted);font-weight:600;">Available on</p>
        <div class="surface-list">
          {surface_pills}
        </div>
        <div class="hero-actions">
          <a class="btn btn-primary" href="#mockups">View product mockups</a>
          <a class="btn btn-ghost" href="../index.html#collection">Back to collection</a>
        </div>
      </div>
    </section>

    <section class="mockups" id="mockups">
      <h2>On gift-ready surfaces</h2>
      <div class="mockup-grid">
        {mockups}
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div>© Everkind Co. · Original POD designs</div>
    <div>SVG source: <code>designs/{asset_rel}</code></div>
  </footer>
</body>
</html>
"""

THEME_LABELS = {
    "faith": "Faith",
    "motivational": "Motivational",
    "nature": "Nature",
    "holiday": "Holiday",
    "love": "Love & Gifting",
}


def main() -> None:
    for design in MANIFEST["designs"]:
        src = f"../../designs/{design['asset']}"
        surfaces = design["surfaces"]
        # Ensure at least 2 mockups
        mockups = "\n".join(
            SURFACE_MARKUP[s].format(src=src, title=design["title"]) for s in surfaces[:4]
        )
        pills = "\n".join(
            f'<span class="surface-pill">{PRODUCT_LABELS[s]["label"]}</span>' for s in surfaces
        )
        html = DETAIL_TEMPLATE.format(
            title=design["title"],
            description=design["description"],
            theme_label=THEME_LABELS.get(design["theme"], design["theme"].title()),
            asset=src,
            asset_rel=design["asset"],
            price=design["priceFrom"],
            surface_pills=pills,
            mockups=mockups,
        )
        out = OUT / f"{design['id']}.html"
        out.write_text(html)
        print(f"Wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
