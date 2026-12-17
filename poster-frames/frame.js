const body = document.body;
const src = body.dataset.anh;
document.querySelectorAll("[data-fill]").forEach((img) => {
  img.src = src;
});
document.querySelector(".badge").textContent = body.dataset.nhan || "";
if (body.dataset.crop) {
  document.documentElement.style.setProperty("--crop", body.dataset.crop);
}

function fitTitle() {
  const title = document.querySelector("h1");
  if (title.scrollHeight <= title.clientHeight) return;

  // Try reflowing the full headline before dropping any words.
  title.querySelectorAll("br").forEach((br) => br.replaceWith(" "));
  if (title.scrollHeight <= title.clientHeight) return;

  // Measure the rendered text, keeping any highlight spans and Vietnamese accents intact.
  const bottom = title.getBoundingClientRect().bottom;
  const nodes = document.createTreeWalker(title, NodeFilter.SHOW_TEXT);
  const characters = new Intl.Segmenter("vi", { granularity: "grapheme" });
  const range = new Range();
  let lastCharacter;
  let lastWord;
  while (nodes.nextNode()) {
    const node = nodes.currentNode;
    for (const { index, segment } of characters.segment(node.data)) {
      if (/\s/.test(segment)) {
        lastWord = lastCharacter;
        continue;
      }
      range.setStart(node, index);
      range.setEnd(node, index + segment.length);
      const rect = range.getBoundingClientRect();
      if (rect.top + rect.height / 2 > bottom) {
        if (lastWord) range.setStart(...lastWord);
        range.setEnd(title, title.childNodes.length);
        range.deleteContents();
        return;
      }
      if (!/^[,;:\u2013\u2014-]$/.test(segment)) {
        lastCharacter = [node, index + segment.length];
      }
    }
  }
}

document.fonts.ready.then(fitTitle);
