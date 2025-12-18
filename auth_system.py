import sqlite3
from encryption_manager import EncryptionManager

class AuthSystem:
    def __init__(self):
        self.conn = sqlite3.connect("users.db")
        self.cursor = self.conn.cursor()
        self.crypto = EncryptionManager()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def register_user(self, username, password):
        try:
            encrypted = self.crypto.encrypt(password)
            self.cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, encrypted))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def verify_user(self, username, password):
        self.cursor.execute("SELECT password FROM users WHERE username=?", (username,))
        row = self.cursor.fetchone()
        if row:
            decrypted = self.crypto.decrypt(row[0])
            return decrypted == password
        return False