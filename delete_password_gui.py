from tkinter import *
from tkinter import messagebox

class DeletePasswordGUI:
    def __init__(self, root, vault):
        self.root = root
        self.vault = vault
        self.root.title("Delete Password")
        self.root.geometry("400x300")
        self.root.config(bg="#0078D7")

        Label(root, text="🔐 Delete Password", font=("Arial", 16, "bold"), bg="#0078D7", fg="#FFFFFF").pack(pady=20)

        Label(root, text="Record ID:", bg="#0078D7", fg="#FFFFFF", font=("Arial", 10, "bold")).pack(pady=5)
        self.id_entry = Entry(root, width=25)
        self.id_entry.pack(pady=5)

        Button(root, text="Delete Password", width=20, bg="#2ecc71", fg="#FFFFFF", command=self.delete_password).pack(pady=10)

    def delete_password(self):
        rec_id = self.id_entry.get()
        if not rec_id:
            messagebox.showerror("Error", "Record ID is required!")
            return
        try:
            self.vault.delete_password(int(rec_id))
            messagebox.showinfo("Success", "Password deleted successfully!")
        except Exception as e:
            messagebox.showerror("Error", str(e))