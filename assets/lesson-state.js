// Which lessons are open. Stored in Firestore at settings/lessons as
// { open: { "01": true, "02": false, ... }, updatedAt, updatedBy }.
// Rules: Firebase not configured → every written lesson (and review) is open (site behaves as before).
//        Document not created yet → every written lesson (and review) is open, except draft lessons.
//        Document exists → only lessons with open[id] === true are open.
import { LOCKABLE_IDS, DRAFT_IDS } from "./course.js?v=202612111124";
import { configured, firestore, withTimeout } from "./fb.js?v=202612111124";

export const STATE_DOC = ["settings", "lessons"];

export function openSetFrom(data) {
  if (!data) return new Set(LOCKABLE_IDS.filter((id) => !DRAFT_IDS.includes(id)));
  const open = data.open || {};
  return new Set(LOCKABLE_IDS.filter((id) => open[id] === true));
}

export async function loadOpenState() {
  if (!configured) return { configured: false, open: new Set(LOCKABLE_IDS) };
  const { db, fs } = await firestore();
  const snap = await withTimeout(fs.getDoc(fs.doc(db, ...STATE_DOC)), 12000,
    "Hết thời gian chờ khi tải trạng thái bài học");
  return { configured: true, saved: snap.exists(), open: openSetFrom(snap.exists() ? snap.data() : null) };
}
