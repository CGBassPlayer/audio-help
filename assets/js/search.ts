import Fuse from "fuse.js";

const form = document.querySelector<HTMLFormElement>("[data-search]")!;
const input = form.querySelector("input")!;
const empty = form.querySelector<HTMLElement>("[data-search-empty]")!;
const list = document.querySelector<HTMLElement>("[data-guides]")!;

// Phones type curly apostrophes, and people in a hurry type none.
const plain = (s: string) => s.toLowerCase().replace(/['’]/g, "");

const guides = [...list.querySelectorAll("li")].map((el) => ({
  el,
  title: plain(el.querySelector("[data-title]")!.textContent!),
  keywords: (JSON.parse(el.dataset.keywords!) as string[]).map(plain),
  tags: JSON.parse(el.dataset.tags!) as string[],
}));

const words = new Set(guides.flatMap((g) => [g.title, ...g.keywords, ...g.tags].join(" ").split(/\s+/)));

// Fuse counts two swapped letters as two errors, which is too many for a short word like "gian".
function unswap(word: string) {
  if (words.has(word)) return word;
  for (let i = 0; i < word.length - 1; i++) {
    const swapped = word.slice(0, i) + word[i + 1] + word[i] + word.slice(i + 2);
    if (words.has(swapped)) return swapped;
  }
  return word;
}

const fuse = new Fuse(guides, {
  useTokenSearch: true,
  threshold: 0.4,
  keys: [
    { name: "title", weight: 3 },
    { name: "keywords", weight: 2 },
    { name: "tags", weight: 1 },
  ],
});

function update() {
  const query = plain(input.value).trim().split(/\s+/).map(unswap).join(" ");
  const shown = query ? fuse.search(query).map((r) => r.item) : guides;
  for (const g of guides) g.el.hidden = true;
  for (const g of shown) g.el.hidden = false;
  list.append(...shown.map((g) => g.el));
  empty.hidden = shown.length > 0;
}

input.addEventListener("input", update);
form.addEventListener("submit", (e) => {
  e.preventDefault();
  input.blur();
});
form.hidden = false;
// Browsers can restore the typed text on Back.
addEventListener("pageshow", update);
