const DESIGNS = [
  {
    id: "rooted-in-grace",
    title: "Rooted in Grace",
    theme: "faith",
    description: "A steadfast tree with deep roots—faith that holds through every season.",
    asset: "../designs/svg/rooted-in-grace.svg",
    priceFrom: 14.99
  },
  {
    id: "walk-by-faith",
    title: "Walk by Faith",
    theme: "faith",
    description: "A winding trail toward snow-capped peaks for the believer who keeps stepping forward.",
    asset: "../designs/svg/walk-by-faith.svg",
    priceFrom: 16.99
  },
  {
    id: "peace-like-a-river",
    title: "Peace Like a River",
    theme: "faith",
    description: "Flowing water and a gentle dove—steady peace for everyday walls and desks.",
    asset: "../designs/svg/peace-like-a-river.svg",
    priceFrom: 15.99
  },
  {
    id: "bloom-anyway",
    title: "Bloom Anyway",
    theme: "motivational",
    description: "A wildflower bouquet for anyone growing through imperfect seasons.",
    asset: "../designs/svg/bloom-anyway.svg",
    priceFrom: 14.99
  },
  {
    id: "still-rising",
    title: "Still Rising",
    theme: "motivational",
    description: "A geometric sunrise over warm horizon bands—hope you can wear and hang.",
    asset: "../designs/svg/still-rising.svg",
    priceFrom: 14.99
  },
  {
    id: "progress-over-perfect",
    title: "Progress Over Perfect",
    theme: "motivational",
    description: "Ascending steps and a small flag—permission to keep showing up.",
    asset: "../designs/svg/progress-over-perfect.svg",
    priceFrom: 15.99
  },
  {
    id: "forest-whisper",
    title: "Forest Whisper",
    theme: "nature",
    description: "A soft deer among pines for nature lovers who prefer the hush of the woods.",
    asset: "../designs/svg/forest-whisper.svg",
    priceFrom: 16.99
  },
  {
    id: "mountain-quiet",
    title: "Mountain Quiet",
    theme: "nature",
    description: "Minimal line peaks reflected in a calm lake—serenity for walls and desks.",
    asset: "../designs/svg/mountain-quiet.svg",
    priceFrom: 16.99
  },
  {
    id: "merry-little-moments",
    title: "Merry Little Moments",
    theme: "holiday",
    description: "A cheerful cocoa mug with scarf and snow—cute holiday cartoon energy.",
    asset: "../designs/svg/merry-little-moments.svg",
    priceFrom: 12.99
  },
  {
    id: "cocoa-candlelight",
    title: "Cocoa & Candlelight",
    theme: "holiday",
    description: "A glowing candle with holly berries—warmth for ornaments and winter gifts.",
    asset: "../designs/svg/cocoa-candlelight.svg",
    priceFrom: 12.99
  },
  {
    id: "joy-to-gather",
    title: "Joy to Gather",
    theme: "holiday",
    description: "A classic red ornament with star—built for Christmas trees and cozy gatherings.",
    asset: "../designs/svg/joy-to-gather.svg",
    priceFrom: 12.99
  },
  {
    id: "side-by-side",
    title: "Side by Side",
    theme: "love",
    description: "An original couple silhouette—anniversary and Valentine-ready gifting.",
    asset: "../designs/svg/side-by-side.svg",
    priceFrom: 14.99
  }
];

const THEME_LABELS = {
  faith: "Faith",
  motivational: "Motivational",
  nature: "Nature",
  holiday: "Holiday",
  love: "Love"
};

const grid = document.getElementById("design-grid");
const chips = document.querySelectorAll(".chip");

function formatPrice(n) {
  return `From $${n.toFixed(2)} USD`;
}

function render(filter = "all") {
  const items = filter === "all" ? DESIGNS : DESIGNS.filter((d) => d.theme === filter);
  grid.innerHTML = items
    .map(
      (d, i) => `
      <article class="card" data-theme="${d.theme}" style="animation-delay:${i * 0.04}s">
        <a href="designs/${d.id}.html">
          <div class="card-media">
            <span class="theme-badge">${THEME_LABELS[d.theme]}</span>
            <img src="${d.asset}" alt="${d.title}">
          </div>
          <div class="card-body">
            <h3>${d.title}</h3>
            <p>${d.description}</p>
            <div class="card-foot">
              <span class="price">${formatPrice(d.priceFrom)}</span>
              <span class="link-arrow">View mockups →</span>
            </div>
          </div>
        </a>
      </article>`
    )
    .join("");
}

chips.forEach((chip) => {
  chip.addEventListener("click", () => {
    chips.forEach((c) => c.classList.remove("active"));
    chip.classList.add("active");
    render(chip.dataset.filter);
  });
});

render("all");

/* Gentle hero art rotation */
const heroArts = [
  "../designs/svg/rooted-in-grace.svg",
  "../designs/svg/merry-little-moments.svg",
  "../designs/svg/forest-whisper.svg",
  "../designs/svg/still-rising.svg"
];
const heroImg = document.querySelector(".hero-visual img");
let heroIndex = 0;
if (heroImg) {
  setInterval(() => {
    heroIndex = (heroIndex + 1) % heroArts.length;
    heroImg.style.opacity = "0";
    setTimeout(() => {
      heroImg.src = heroArts[heroIndex];
      heroImg.style.opacity = "1";
    }, 280);
  }, 4200);
  heroImg.style.transition = "opacity 0.28s ease";
}
