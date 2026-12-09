// Course homepage: lock the cards of lessons the teacher has not opened yet.
import { loadOpenState } from "./lesson-state.js?v=202612090740";

const cards = [...document.querySelectorAll(".card[data-id]")];
const notice = document.getElementById("notice");

function apply(open) {
  for (const c of cards) {
    if (c.dataset.st === "soon") continue;
    const isOpen = open.has(c.dataset.id);
    if (!c.dataset.href) c.dataset.href = c.getAttribute("href");
    c.classList.toggle("locked", !isOpen);
    c.dataset.st = isOpen ? "open" : "locked";
    const go = c.querySelector(".go-t");
    if (!c.dataset.go) c.dataset.go = go.textContent; // "Vào học", "Vào ôn tập", "Làm bài kiểm tra"
    go.textContent = isOpen ? c.dataset.go : "🔒 Chưa mở";
    if (isOpen) {
      c.setAttribute("href", c.dataset.href);
      c.removeAttribute("aria-disabled");
    } else {
      c.removeAttribute("href");
      c.setAttribute("aria-disabled", "true");
    }
  }
  const nOpen = cards.filter((c) => c.dataset.st === "open").length;
  document.getElementById("openCount").textContent = cards.filter((c) => c.dataset.st === "open" && !c.classList.contains("review")).length;
  document.getElementById("nOpen").textContent = nOpen;
  document.getElementById("nClosed").textContent = cards.length - nOpen;
  document.getElementById("q").dispatchEvent(new Event("input")); // re-run current filter
}

try {
  const state = await loadOpenState();
  apply(state.open);
} catch (err) {
  console.error(err);
  apply(new Set());
  notice.textContent = "Không tải được trạng thái bài học. Kiểm tra kết nối mạng rồi tải lại trang.";
  notice.hidden = false;
}
