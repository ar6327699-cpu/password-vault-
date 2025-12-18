from tkinter import *
from tkinter import messagebox
import random, string



class AddPasswordGUI:
    def __init__(self, root, vault):
        self.root = root
        self.vault = vault
        self.root.title("Add New Password")
        self.root.geometry("400x400")
        self.root.config(bg="#0078D7")

        Label(root, text="🔐 Add New Password", font=("Arial", 16, "bold"),
              bg="#0078D7", fg="#FFFFFF").pack(pady=20)

        # Website
        Label(root, text="Website:", bg="#0078D7", fg="#FFFFFF").pack(pady=5)
        self.website_entry = Entry(root, width=30)
        self.website_entry.pack(pady=5)

        # Username
        Label(root, text="Username:", bg="#0078D7", fg="#FFFFFF").pack(pady=5)
        self.username_entry = Entry(root, width=30)
        self.username_entry.pack(pady=5)

        # Password
        Label(root, text="Password:", bg="#0078D7", fg="#FFFFFF").pack(pady=5)
        self.password_entry = Entry(root, width=30, show="*")
        self.password_entry.pack(pady=5)

        # Show/Hide toggle
        self.showing = False
        Button(root, text="Show/Hide Password", bg="#2ecc71", fg="#FFFFFF",
               width=20, command=self.toggle_password).pack(pady=5)

        # Strength Indicator
        self.strength_label = Label(root, text="", bg="#0078D7", fg="#FFFFFF", font=("Arial", 10, "bold"))
        self.strength_label.pack(pady=5)
        self.password_entry.bind("<KeyRelease>", self.check_strength)

        # Buttons
        Button(root, text="Add Password", bg="#2ecc71", fg="#FFFFFF", width=20, command=self.add_password).pack(pady=10)
        Button(root, text="Auto-Generate Password", bg="#2ecc71", fg="#FFFFFF", width=20,
               command=self.generate_password).pack(pady=5)


    def toggle_password(self):
        if self.showing:
            self.password_entry.config(show="*")
        else:
            self.password_entry.config(show="")
        self.showing = not self.showing

    def check_strength(self, event=None):
        password = self.password_entry.get()
        self.strength_label.config(text=f"Strength: {self.evaluate_strength(password)}")

    def evaluate_strength(self, password):
        length = len(password)
        upper = sum(1 for c in password if c.isupper())
        lower = sum(1 for c in password if c.islower())
        digit = sum(1 for c in password if c.isdigit())
        special = sum(1 for c in password if c in string.punctuation)
        score = 0
        if length >= 8: score += 1
        if upper >= 1: score += 1
        if lower >= 1: score += 1
        if digit >= 1: score += 1
        if special >= 1: score += 1

        if score <= 2: return "Weak"
        elif score <= 4: return "Medium"
        else: return "Strong"

    def generate_password(self):
        chars = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(chars) for _ in range(12))
        self.password_entry.delete(0, END)
        self.password_entry.insert(0, password)
        self.check_strength()

    def add_password(self):
        website = self.website_entry.get()
        username = self.username_entry.get()
        password = self.password_entry.get()
        if not website or not username or not password:
            messagebox.showerror("Error", "All fields are required!")
            return
        try:
            self.vault.add_password(website, username, password)
            messagebox.showinfo("Success", "Password added successfully!")
            self.website_entry.delete(0, END)
            self.username_entry.delete(0, END)
            self.password_entry.delete(0, END)
            self.strength_label.config(text="")
        except Exception as e:
            messagebox.showerror("Error", str(e))