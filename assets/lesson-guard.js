// Lesson pages: show the lesson only if the teacher has opened it.
// An admin who is signed in on this browser can always preview it.
import { loadOpenState } from "./lesson-state.js?v=202612061018";
import { currentUser, isAdmin } from "./fb.js?v=202612061018";

const root = document.documentElement;
const id = document.querySelector('meta[name="lesson-id"]')?.content || (location.pathname.match(/Lesson(\d{2})/) || [])[1];
const home = new URL("../index.html", import.meta.url).href;

function reveal(banner) {
  if (banner) {
    const b = document.createElement("div");
    b.setAttribute("role", "status");
    b.style.cssText = "position:sticky;top:0;z-index:9999;background:#7a4b12;color:#fff;font:600 14px/1.4 system-ui,sans-serif;padding:8px 16px;text-align:center";
    b.textContent = banner;
    document.body.prepend(b);
  }
  root.classList.remove("lg-wait", "lg-slow");
}

function block(title, text, retry) {
  document.title = title + " · Thanh English";
  document.body.innerHTML = "";
  const box = document.createElement("main");
  box.style.cssText = "min-height:100vh;display:grid;place-items:center;padding:24px;background:#f7f4ee;font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:#17202e";
  box.innerHTML = `<div style="max-width:440px;text-align:center;background:#fff;border:1px solid #e6e1d6;border-radius:18px;padding:32px 28px;box-shadow:0 10px 30px rgba(23,32,46,.08)">
    <div style="font-size:44px" aria-hidden="true">🔒</div>
    <h1 style="font-family:Georgia,serif;font-size:26px;margin:10px 0 8px"></h1>
    <p style="margin:0 0 22px;color:#4a5263;line-height:1.55"></p>
    <div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap">
      <a href="${home}" style="background:#1b2a47;color:#fff;text-decoration:none;padding:10px 18px;border-radius:10px;font-weight:600">← Về trang khóa học</a>
    </div></div>`;
  box.querySelector("h1").textContent = title;
  box.querySelector("p").textContent = text;
  if (retry) {
    const r = document.createElement("button");
    r.type = "button";
    r.textContent = "Thử lại";
    r.style.cssText = "font:inherit;font-weight:600;padding:10px 18px;border-radius:10px;border:1px solid #e6e1d6;background:#fff;cursor:pointer";
    r.onclick = () => location.reload();
    box.querySelector("div div:last-child").append(r);
  }
  document.body.append(box);
  root.classList.remove("lg-wait", "lg-slow");
}

try {
  const state = await loadOpenState();
  if (!state.configured || state.open.has(id)) {
    reveal();
  } else {
    let admin = false;
    try { admin = await isAdmin(await currentUser()); } catch (e) { console.warn(e); }
    if (admin) reveal("Bài này đang KHÓA với học sinh. Bạn đang xem bằng quyền admin.");
    else block("Bài học chưa mở", `${id.startsWith("R") ? "Bài ôn tập này" : "Lesson " + id} chưa được thầy mở. Khi đến buổi học, bài sẽ được mở để bạn vào học.`);
  }
} catch (err) {
  console.error(err);
  block("Không kiểm tra được bài học", "Không tải được trạng thái bài học. Kiểm tra kết nối mạng rồi thử lại.", true);
}
