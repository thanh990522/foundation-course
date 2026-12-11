// Lazy loader for the Firebase JS SDK (served from Google's CDN).
import { firebaseConfig, emulator } from "./firebase-config.js?v=202612111124";

const SDK = "https://www.gstatic.com/firebasejs/13.4.0/";
export const configured = !!(firebaseConfig && firebaseConfig.apiKey && firebaseConfig.projectId);

let appP, dbP, authP;

function app() {
  if (!configured) return Promise.reject(new Error("Firebase chưa được cấu hình"));
  return (appP ||= import(SDK + "firebase-app.js").then((m) => m.initializeApp(firebaseConfig)));
}

// Resolves to { db, fs } where fs is the firestore module namespace.
export function firestore() {
  return (dbP ||= Promise.all([app(), import(SDK + "firebase-firestore.js")]).then(([a, fs]) => {
    const db = fs.getFirestore(a);
    if (emulator) fs.connectFirestoreEmulator(db, emulator.host, emulator.firestorePort);
    return { db, fs };
  }));
}

// Resolves to { auth, au } where au is the auth module namespace.
export function auth() {
  return (authP ||= Promise.all([app(), import(SDK + "firebase-auth.js")]).then(([a, au]) => {
    const auth = au.getAuth(a);
    if (emulator) au.connectAuthEmulator(auth, `http://${emulator.host}:${emulator.authPort}`, { disableWarnings: true });
    return { auth, au };
  }));
}

export function withTimeout(promise, ms, message) {
  let t;
  return Promise.race([
    promise,
    new Promise((_, reject) => { t = setTimeout(() => reject(new Error(message)), ms); }),
  ]).finally(() => clearTimeout(t));
}

// Resolves once with the signed-in user (or null).
export async function currentUser() {
  const { auth: a, au } = await auth();
  await a.authStateReady();
  return a.currentUser;
}

export async function isAdmin(user) {
  if (!user) return false;
  const { db, fs } = await firestore();
  const snap = await fs.getDoc(fs.doc(db, "admins", user.uid));
  return snap.exists();
}
