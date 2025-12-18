from tkinter import *
from tkinter import messagebox, ttk

class ViewPasswordGUI:
    def __init__(self, root, vault):
        self.root = root
        self.vault = vault
        self.root.title("View Passwords")
        self.root.geometry("550x400")
        self.root.config(bg="#0078D7")

        Label(root, text="🔐 View Saved Passwords", font=("Arial", 16, "bold"),
              bg="#0078D7", fg="#FFFFFF").pack(pady=20)

        # Treeview columns
        columns = ("ID", "Website", "Username", "Password")
        self.tree = ttk.Treeview(root, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
        self.tree.column("ID", width=40)
        self.tree.column("Website", width=140)
        self.tree.column("Username", width=140)
        self.tree.column("Password", width=140)
        self.tree.pack(pady=10, fill=BOTH, expand=True)

        # Show/Hide toggle
        self.showing = False
        Button(root, text="Show/Hide Passwords", bg="#2ecc71", fg="#FFFFFF", width=20,
               command=self.toggle_passwords).pack(pady=5)

        # Copy button
        Button(root, text="Copy Selected Password", bg="#3498db", fg="#FFFFFF", width=25,
               command=self.copy_selected_password).pack(pady=5)

        # Refresh button
        Button(root, text="Refresh", bg="#2ecc71", fg="#FFFFFF", width=15,
               command=self.load_passwords).pack(pady=5)

        # Load passwords initially
        self.load_passwords()

    def load_passwords(self):
        # Clear Treeview
        for row in self.tree.get_children():
            self.tree.delete(row)

        try:
            records = self.vault.get_all_passwords()  # returns list of tuples (id, website, username, password)
            for rec in records:
                display_password = rec[3] if self.showing else "*" * len(rec[3])
                self.tree.insert("", END, values=(rec[0], rec[1], rec[2], display_password))
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def toggle_passwords(self):
        self.showing = not self.showing
        self.load_passwords()

    def copy_selected_password(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Select", "Please select a record first!")
            return

        rec_id = self.tree.item(selected)["values"][0]  # get ID
        try:
            record = self.vault.get_password_by_id(rec_id)  # fetch actual password
            if record:
                actual_password = record[3]  # index 3 = password
                self.root.clipboard_clear()
                self.root.clipboard_append(actual_password)
                messagebox.showinfo("Copied", "Password copied to clipboard!")
        except Exception as e:
            messagebox.showerror("Error", f"Unable to copy password!\n{e}")