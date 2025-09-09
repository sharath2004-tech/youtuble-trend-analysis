import { initializeApp } from 'firebase/app';
import { getAuth } from 'firebase/auth';
import { getFirestore } from 'firebase/firestore';

firebaseConfig = {
    "apiKey": "AIzaSyCiDlWkYlCgfYJYsQVMNPrLwLmFUaUUaf0",
    "authDomain": "ewde-23aa4.firebaseapp.com",
    "projectId": "ewde-23aa4",
    "storageBucket": "ewde-23aa4.firebasestorage.app",
    "messagingSenderId": "453306204148",
    "appId": "1:453306204148:web:3e5c9069ab3d31fdbcc3a1",
    "measurementId": "",
    "databaseURL": ""
};

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);
export const db = getFirestore(app);