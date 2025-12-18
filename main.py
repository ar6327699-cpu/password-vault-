from tkinter import *
from tkinter import messagebox
from auth_system import AuthSystem
from dashboard_gui import DashboardGUI
from vault_manager import VaultManager
from PIL import Image, ImageTk
import os

class AuthGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Vault - Login")
        self.root.geometry("400x500")
        self.root.config(bg="#0078D7")
        self.auth = AuthSystem()
        self.vault = VaultManager()

        # Logo
        logo_path = os.path.join(os.path.dirname(__file__), "ssslogo.png")
        if os.path.exists(logo_path):
            img = Image.open(logo_path).resize((120,120))
            self.logo_photo = ImageTk.PhotoImage(img)
            Label(root, image=self.logo_photo, bg="#0078D7").pack(pady=40)

        Label(root, text="🔐 Password Vault", font=("Arial", 16, "bold"), bg="#0078D7", fg="white").pack(pady=10)

        Label(root, text="Username:", bg="#0078D7", fg="white").pack(pady=5)
        self.username = Entry(root)
        self.username.pack(pady=5)

        Label(root, text="Password:", bg="#0078D7", fg="white").pack(pady=5)
        self.password = Entry(root, show="*")
        self.password.pack(pady=5)

        Button(root, text="Login", width=20, bg="#2ecc71", fg="white", command=self.login).pack(pady=10)
        Button(root, text="Register", width=20, bg="#3498db", fg="white", command=self.register).pack(pady=5)

    def login(self):
        u = self.username.get()
        p = self.password.get()
        if self.auth.verify_user(u, p):
            messagebox.showinfo("Success", "Login successful!")
            self.root.destroy()
            root_dash = Tk()
            DashboardGUI(root_dash, self.vault)
            root_dash.mainloop()
        else:
            messagebox.showerror("Error", "Invalid credentials!")

    def register(self):
        u = self.username.get()
        p = self.password.get()
        if self.auth.register_user(u, p):
            messagebox.showinfo("Success", "Registration successful!")
        else:
            messagebox.showerror("Error", "Username already exists!")

if __name__ == "__main__":
    root = Tk()
    AuthGUI(root)
    root.mainloop()