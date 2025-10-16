// Import Firebase SDKs (browser CDN)
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.2.0/firebase-app.js";
import {
  getAuth,
  createUserWithEmailAndPassword,
  signInWithEmailAndPassword,
  GoogleAuthProvider,
  signInWithPopup
} from "https://www.gstatic.com/firebasejs/10.2.0/firebase-auth.js";
import {
  getFirestore,
  doc,
  setDoc
} from "https://www.gstatic.com/firebasejs/10.2.0/firebase-firestore.js";

// === Firebase Config ===
const firebaseConfig = {
  apiKey: "AIzaSyAQym_rfwuD74AV9Z5hkMfR1CxTe9n5HZs",
  authDomain: "terimnal1.firebaseapp.com",
  projectId: "terimnal1",
  storageBucket: "terimnal1.firebasestorage.app",
  messagingSenderId: "930718565219",
  appId: "1:930718565219:web:b4c4a5718c2fec4e360956",
  measurementId: "G-1J10X9BR7H"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
const db = getFirestore(app);

// === DOM Elements ===
const registerBtn = document.getElementById("registerBtn");
const loginBtn = document.getElementById("loginBtn");
const googleBtn = document.getElementById("googleBtn");
const message = document.getElementById("message");

// === Register Function ===
registerBtn.addEventListener("click", async () => {
  const name = document.getElementById("name").value;
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  try {
    const userCredential = await createUserWithEmailAndPassword(auth, email, password);
    const user = userCredential.user;
    await setDoc(doc(db, "users", user.uid), { name, email });
    message.innerText = `Registered successfully as ${name}`;
  } catch (err) {
    message.innerText = err.message;
    message.style.color = "red";
  }
});

// === Login Function ===
loginBtn.addEventListener("click", async () => {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  try {
    const userCredential = await signInWithEmailAndPassword(auth, email, password);
    const user = userCredential.user;
    message.innerText = `Welcome back, ${user.email}`;
    message.style.color = "green";
  } catch (err) {
    message.innerText = err.message;
    message.style.color = "red";
  }
});

// === Google Sign-In ===
googleBtn.addEventListener("click", async () => {
  const provider = new GoogleAuthProvider();
  try {
    const result = await signInWithPopup(auth, provider);
    const user = result.user;
    await setDoc(doc(db, "users", user.uid), {
      name: user.displayName,
      email: user.email
    });
    message.innerText = `Signed in as ${user.displayName}`;
    message.style.color = "green";
  } catch (err) {
    message.innerText = err.message;
    message.style.color = "red";
  }
});
