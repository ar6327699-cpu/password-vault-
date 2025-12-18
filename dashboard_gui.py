from tkinter import *
from add_password_gui import AddPasswordGUI
from view_password_gui import ViewPasswordGUI
from update_password_gui import UpdatePasswordGUI
from delete_password_gui import DeletePasswordGUI


class DashboardGUI:
    def __init__(self, root, vault):
        self.root = root
        self.vault = vault
        self.root.title("Password Vault - Dashboard")
        self.root.geometry("400x450")
        self.root.config(bg="#0078D7")

        # ---------------- HEADER ---------------- #
        Label(root, text="🔐 Password Vault Dashboard", font=("Arial", 16, "bold"),
              bg="#0078D7", fg="#FFFFFF").pack(pady=30)

        # ---------------- BUTTONS ---------------- #
        button_width = 25
        button_pad = 10
        button_bg = "#2ecc71"
        button_fg = "#FFFFFF"

        Button(root, text="Add Password", width=button_width, bg=button_bg, fg=button_fg,
               font=("Arial", 12, "bold"), command=self.open_add_password).pack(pady=button_pad)

        Button(root, text="View Passwords", width=button_width, bg=button_bg, fg=button_fg,
               font=("Arial", 12, "bold"), command=self.open_view_password).pack(pady=button_pad)

        Button(root, text="Update Password", width=button_width, bg=button_bg, fg=button_fg,
               font=("Arial", 12, "bold"), command=self.open_update_password).pack(pady=button_pad)

        Button(root, text="Delete Password", width=button_width, bg=button_bg, fg=button_fg,
               font=("Arial", 12, "bold"), command=self.open_delete_password).pack(pady=button_pad)

        Button(root, text="Logout", width=button_width, bg="#e74c3c", fg=button_fg,
               font=("Arial", 12, "bold"), command=self.logout).pack(pady=20)

    # ---------------- OPEN SCREENS ---------------- #
    def open_add_password(self):
        top = Toplevel(self.root)
        AddPasswordGUI(top, self.vault)

    def open_view_password(self):
        top = Toplevel(self.root)
        ViewPasswordGUI(top, self.vault)

    def open_update_password(self):
        top = Toplevel(self.root)
        UpdatePasswordGUI(top, self.vault)

    def open_delete_password(self):
        top = Toplevel(self.root)
        DeletePasswordGUI(top, self.vault)

    # ---------------- LOGOUT ---------------- #
    def logout(self):
        self.root.destroy()