import sqlite3
from encryption_manager import EncryptionManager

class VaultManager:
    def __init__(self):
        self.conn = sqlite3.connect("vault.db")
        self.cursor = self.conn.cursor()
        self.crypto = EncryptionManager()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS passwords (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                website TEXT NOT NULL,
                username TEXT NOT NULL,
                password TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def add_password(self, website, username, password):
        encrypted = self.crypto.encrypt(password)
        self.cursor.execute(
            "INSERT INTO passwords (website, username, password) VALUES (?, ?, ?)",
            (website, username, encrypted)
        )
        self.conn.commit()

    def get_all_passwords(self):
        self.cursor.execute("SELECT id, website, username, password FROM passwords")
        rows = self.cursor.fetchall()
        decrypted_rows = []
        for r in rows:
            decrypted_password = self.crypto.decrypt(r[3])
            decrypted_rows.append((r[0], r[1], r[2], decrypted_password))
        return decrypted_rows

    def update_password(self, rec_id, new_password):
        encrypted = self.crypto.encrypt(new_password)
        self.cursor.execute(
            "UPDATE passwords SET password=? WHERE id=?",
            (encrypted, rec_id)
        )
        self.conn.commit()

    def delete_password(self, rec_id):
        self.cursor.execute("DELETE FROM passwords WHERE id=?", (rec_id,))
        self.conn.commit()

    def get_password_by_id(self, rec_id):
        """Return a single decrypted password record by ID."""
        self.cursor.execute("SELECT id, website, username, password FROM passwords WHERE id=?", (rec_id,))
        record = self.cursor.fetchone()
        if record:
            decrypted_password = self.crypto.decrypt(record[3])
            return (record[0], record[1], record[2], decrypted_password)
        return None