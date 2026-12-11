// Admin page: sign in, then open/close lessons for every student.
import { LESSONS, REVIEWS, LOCKABLE_IDS } from "./course.js?v=202612111124";
import { configured, auth, firestore, isAdmin, withTimeout } from "./fb.js?v=202612111124";
import { STATE_DOC, openSetFrom } from "./lesson-state.js?v=202612111124";

const $ = (id) => document.getElementById(id);
const VIEWS = ["loading", "setup", "login", "denied", "app"];
function show(view) { for (const v of VIEWS) $(v).hidden = v !== view; }

const STAGES = [[1, 14, "Chặng 1 · Buổi 01–14"], [15, 28, "Chặng 2 · Buổi 15–28"], [29, 42, "Chặng 3 · Buổi 29–42"]];

let user = null;
let openNow = new Set();
let saving = false;
const switches = new Map();

function setStatus(text, kind = "") {
  const s = $("status");
  s.textContent = text;
  s.className = "status" + (kind ? " " + kind : "");
}

function el(tag, attrs = {}, text) {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
  if (text != null) n.textContent = text;
  return n;
}

function addSwitch(ctl, id, label) {
  const sw = el("button", { class: "sw", type: "button", role: "switch", "aria-checked": "false", "aria-label": label });
  sw.addEventListener("click", () => toggle(id));
  const st = el("span", { class: "state" }, "Đóng");
  ctl.append(sw, st);
  switches.set(id, { sw, st });
}

function reviewRow(r) {
  const row = el("div", { class: "row review" });
  row.style.setProperty("--c", r.color);
  const ctl = el("div", { class: "ctl" });
  addSwitch(ctl, r.id, `Mở ${r.vi}`);
  const ttl = el("div", { class: "ttl" });
  ttl.append(el("b", {}, `${r.icon} ${r.vi}`), el("span", {}, r.en + " · "), el("i", {}, r.gram));
  row.append(ctl, el("span", { class: "num" }, r.label), ttl,
    el("a", { href: r.href, target: "_blank", rel: "noopener" }, "Xem bài ↗"));
  return row;
}

function renderRows() {
  const root = $("stages");
  root.innerHTML = "";
  for (const [a, b, name] of STAGES) {
    const group = LESSONS.filter((l) => +l.id >= a && +l.id <= b);
    const sec = el("section", { class: "stage" });
    const h = el("h2", {}, name);
    const built = group.filter((l) => l.href).length;
    h.append(el("small", { "data-stage-count": `${a}-${b}` }, built ? "" : "chưa có bài nào được soạn"));
    sec.append(h);
    const rows = el("div", { class: "rows" });
    for (const l of group) {
      const row = el("div", { class: "row" + (l.href ? "" : " unbuilt") });
      if (l.color) row.style.setProperty("--c", l.color);
      const ctl = el("div", { class: "ctl" });
      if (l.href) {
        addSwitch(ctl, l.id, `Mở Lesson ${l.id}: ${l.vi}`);
      } else {
        ctl.append(el("span", { class: "tag" }, "Chưa soạn"));
      }
      const num = el("span", { class: "num" }, `L${l.id}`);
      const ttl = el("div", { class: "ttl" });
      ttl.append(el("b", {}, `${l.icon ? l.icon + " " : ""}${l.vi}`));
      if (l.en) ttl.append(el("span", {}, l.en + " · "));
      ttl.append(el("i", {}, l.gram));
      const link = l.href ? el("a", { href: l.href, target: "_blank", rel: "noopener" }, "Xem bài ↗") : el("span");
      row.append(ctl, num, ttl, link);
      rows.append(row);
    }
    for (const r of REVIEWS.filter((r) => r.after >= a && r.after <= b)) rows.append(reviewRow(r));
    sec.append(rows);
    root.append(sec);
  }
  $("nBuilt").textContent = LOCKABLE_IDS.length;
}

function paint() {
  for (const [id, { sw, st }] of switches) {
    const on = openNow.has(id);
    sw.setAttribute("aria-checked", on ? "true" : "false");
    sw.disabled = saving;
    st.textContent = on ? "Mở" : "Đóng";
    st.classList.toggle("on", on);
  }
  for (const small of document.querySelectorAll("[data-stage-count]")) {
    const [a, b] = small.dataset.stageCount.split("-").map(Number);
    const ids = [...LESSONS.filter((l) => l.href && +l.id >= a && +l.id <= b).map((l) => l.id),
      ...REVIEWS.filter((r) => r.after >= a && r.after <= b).map((r) => r.id)];
    if (ids.length) small.textContent = `${ids.filter((id) => openNow.has(id)).length}/${ids.length} bài đang mở`;
  }
  $("nOpen").textContent = openNow.size;
  $("openAll").disabled = saving || openNow.size === LOCKABLE_IDS.length;
  $("closeAll").disabled = saving || openNow.size === 0;
}

async function save(nextOpen, doneMsg) {
  const { db, fs } = await firestore();
  saving = true;
  paint();
  setStatus("Đang lưu…");
  try {
    const open = Object.fromEntries(LOCKABLE_IDS.map((id) => [id, nextOpen.has(id)]));
    await fs.setDoc(fs.doc(db, ...STATE_DOC), { open, updatedAt: fs.serverTimestamp(), updatedBy: user.email || user.uid });
    openNow = new Set(nextOpen);
    setStatus(doneMsg, "ok");
  } catch (err) {
    console.error(err);
    setStatus("Không lưu được: " + (err.code === "permission-denied"
      ? "tài khoản không có quyền ghi (kiểm tra Firestore rules và collection admins)."
      : err.message), "bad");
  } finally {
    saving = false;
    paint();
  }
}

function toggle(id) {
  if (saving) return;
  const next = new Set(openNow);
  const opening = !next.has(id);
  opening ? next.add(id) : next.delete(id);
  const extra = REVIEWS.find((r) => r.id === id);
  save(next, `Đã ${opening ? "mở" : "đóng"} ${extra ? extra.vi : "Lesson " + id}.`);
}

function fmtTime(ts) {
  if (!ts || !ts.toDate) return "";
  return ts.toDate().toLocaleString("vi-VN", { hour: "2-digit", minute: "2-digit", day: "2-digit", month: "2-digit", year: "numeric" });
}

async function startApp() {
  renderRows();
  show("app");
  const { db, fs } = await firestore();
  let first = true;
  fs.onSnapshot(fs.doc(db, ...STATE_DOC), (snap) => {
    const data = snap.exists() ? snap.data() : null;
    if (!saving) openNow = openSetFrom(data);
    paint();
    if (first || !saving) {
      if (!data) setStatus("Chưa lưu lần nào: học sinh đang thấy mặc định là mở tất cả bài đã soạn, trừ bài nháp (ví dụ Lesson 16) — bài nháp chỉ mở khi thầy bật.");
      else if (first) setStatus(`Cập nhật lần cuối ${fmtTime(data.updatedAt)}${data.updatedBy ? " bởi " + data.updatedBy : ""}.`);
    }
    first = false;
  }, (err) => {
    console.error(err);
    setStatus("Không tải được trạng thái bài học: " + err.message, "bad");
  });

  $("openAll").addEventListener("click", () => save(new Set(LOCKABLE_IDS), "Đã mở tất cả bài đã soạn."));
  $("closeAll").addEventListener("click", () => {
    if (confirm("Đóng tất cả bài học? Học sinh sẽ không vào được bài nào cho đến khi bạn mở lại.")) {
      save(new Set(), "Đã đóng tất cả bài học.");
    }
  });

  const tabs = [["t-lessons", "p-lessons"], ["t-hw", "p-hw"]];
  for (const [t] of tabs) {
    $(t).addEventListener("click", () => {
      for (const [t2, p2] of tabs) {
        $(t2).setAttribute("aria-selected", t2 === t ? "true" : "false");
        $(p2).hidden = t2 !== t;
      }
    });
  }
}

const LOGIN_ERRORS = {
  "auth/invalid-credential": "Email hoặc mật khẩu không đúng.",
  "auth/wrong-password": "Email hoặc mật khẩu không đúng.",
  "auth/user-not-found": "Email hoặc mật khẩu không đúng.",
  "auth/invalid-email": "Email không hợp lệ.",
  "auth/user-disabled": "Tài khoản này đã bị vô hiệu hóa.",
  "auth/too-many-requests": "Đăng nhập sai quá nhiều lần. Thử lại sau ít phút.",
  "auth/network-request-failed": "Lỗi mạng. Kiểm tra kết nối rồi thử lại.",
  "auth/operation-not-allowed": "Chưa bật đăng nhập Email/Password trong Firebase Authentication.",
};

async function main() {
  if (!configured) return show("setup");
  const { auth: a, au } = await auth();

  $("login").addEventListener("submit", async (e) => {
    e.preventDefault();
    $("loginErr").textContent = "";
    $("loginBtn").disabled = true;
    try {
      await au.signInWithEmailAndPassword(a, $("email").value.trim(), $("pw").value);
    } catch (err) {
      $("loginErr").textContent = LOGIN_ERRORS[err.code] || "Không đăng nhập được: " + err.message;
    } finally {
      $("loginBtn").disabled = false;
    }
  });
  $("logout").addEventListener("click", () => au.signOut(a).then(() => location.reload()));
  $("copyUid").addEventListener("click", () => navigator.clipboard?.writeText($("uid").textContent));

  let started = false;
  au.onAuthStateChanged(a, async (u) => {
    user = u;
    $("who").hidden = !u;
    $("whoEmail").textContent = u ? u.email || "" : "";
    if (!u) return show("login");
    show("loading");
    let ok = false;
    try {
      ok = await withTimeout(isAdmin(u), 15000, "Hết thời gian chờ khi kiểm tra quyền admin (mạng chậm hoặc bị chặn).");
    } catch (err) {
      console.error(err);
      return fail("Không kiểm tra được quyền admin: " + err.message);
    }
    if (!ok) { $("uid").textContent = u.uid; return show("denied"); }
    if (!started) { started = true; await startApp(); } else show("app");
  });
}

function fail(detail) {
  show("loading");
  if (window.__adminFail) window.__adminFail(detail);
  else $("loading").textContent = "Không mở được trang admin: " + detail;
}

main().catch((err) => {
  console.error(err);
  fail(err.message);
});
