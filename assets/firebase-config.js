// Firebase web config for the FOUNDATION course site.
// Paste the config from Firebase console → Project settings → Your apps → Web app.
// These values are not secret: access is controlled by the Firestore security rules
// in firebase/firestore.rules. While firebaseConfig is null the site works as before:
// every lesson that has been written stays open and the admin page shows setup steps.
export const firebaseConfig = null;

// Local testing only: point the SDK at the Firebase Emulator Suite.
// Example: { host: "127.0.0.1", firestorePort: 8080, authPort: 9099 }
export const emulator = null;
