from cryptography.fernet import Fernet
import os

class EncryptionManager:
    def __init__(self):
        self.key_file = "secret.key"
        if not os.path.exists(self.key_file):
            self.generate_key()
        self.key = self.load_key()
        self.fernet = Fernet(self.key)

    def generate_key(self):
        key = Fernet.generate_key()
        with open(self.key_file, "wb") as f:
            f.write(key)

    def load_key(self):
        return open(self.key_file, "rb").read()

    def encrypt(self, text):
        return self.fernet.encrypt(text.encode()).decode()

    def decrypt(self, token):
        return self.fernet.decrypt(token.encode()).decode()
    print("Encryption manager ran successfully")
