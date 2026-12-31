"""
Cybersecurity Capstone: Password Strength Checker
Runs on Windows with Python 3. No third-party packages required.

Privacy note: Passwords are checked locally in memory. They are never saved,
logged, or sent over the internet.
"""
import tkinter as tk
from tkinter import ttk

COMMON_PASSWORDS = {
    "password", "password123", "123456", "123456789", "qwerty",
    "admin", "letmein", "welcome", "iloveyou", "abc123"
}

def assess_password(password):
    """Return a strength label, score, and improvement suggestions."""
    checks = {
        "At least 8 characters": len(password) >= 8,
        "At least 12 characters (recommended)": len(password) >= 12,
        "Contains an uppercase letter": any(c.isupper() for c in password),
        "Contains a lowercase letter": any(c.islower() for c in password),
        "Contains a number": any(c.isdigit() for c in password),
        "Contains a special character": any(not c.isalnum() and not c.isspace() for c in password),
    }

    score = sum(checks.values())
    suggestions = [name for name, passed in checks.items() if not passed]

    if not password:
        return "Not entered", 0, ["Enter a password to check its strength."]
    if password.lower() in COMMON_PASSWORDS:
        return "Very weak", 0, ["Avoid common or easily guessed passwords."]
    if len(password) < 8:
        return "Weak", score, suggestions
    if score >= 5:
        return "Strong", score, suggestions
    if score >= 3:
        return "Medium", score, suggestions
    return "Weak", score, suggestions


class PasswordCheckerApp:
    def __init__(self, root):
        self.root = root
        root.title("Password Strength Checker")
        root.geometry("540x430")
        root.minsize(480, 390)

        main = ttk.Frame(root, padding=24)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="Password Strength Checker",
                  font=("Segoe UI", 18, "bold")).pack(anchor="w")
        ttk.Label(main, text="A simple offline cybersecurity awareness tool",
                  font=("Segoe UI", 10)).pack(anchor="w", pady=(3, 20))

        ttk.Label(main, text="Enter a password:").pack(anchor="w")
        self.password_var = tk.StringVar()
        self.entry = ttk.Entry(main, textvariable=self.password_var,
                               show="*", font=("Segoe UI", 12), width=42)
        self.entry.pack(fill="x", pady=(6, 8))
        self.entry.focus()

        self.show_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(main, text="Show password", variable=self.show_var,
                        command=self.toggle_password).pack(anchor="w")

        buttons = ttk.Frame(main)
        buttons.pack(anchor="w", pady=14)
        ttk.Button(buttons, text="Check Strength",
                   command=self.check).pack(side="left")
        ttk.Button(buttons, text="Clear",
                   command=self.clear).pack(side="left", padx=8)

        self.result_var = tk.StringVar(value="Strength: Not checked")
        ttk.Label(main, textvariable=self.result_var,
                  font=("Segoe UI", 13, "bold")).pack(anchor="w", pady=(8, 5))

        self.progress = ttk.Progressbar(main, maximum=6, mode="determinate")
        self.progress.pack(fill="x", pady=(0, 12))

        ttk.Label(main, text="Suggestions:", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.suggestions = tk.Listbox(main, height=5, font=("Segoe UI", 9),
                                      activestyle="none")
        self.suggestions.pack(fill="both", expand=True, pady=(5, 10))

        ttk.Label(main, text="Privacy: Passwords are checked on this computer only; "
                             "the app does not save or transmit them.",
                  wraplength=480, font=("Segoe UI", 8)).pack(anchor="w")

        self.entry.bind("<Return>", lambda event: self.check())

    def toggle_password(self):
        self.entry.configure(show="" if self.show_var.get() else "*")

    def check(self):
        password = self.password_var.get()
        label, score, suggestions = assess_password(password)
        self.result_var.set(f"Strength: {label}")
        self.progress["value"] = score
        self.suggestions.delete(0, tk.END)
        for item in suggestions:
            self.suggestions.insert(tk.END, "• " + item)
        if not suggestions:
            self.suggestions.insert(tk.END, "• Good work. Keep using unique passwords.")

    def clear(self):
        self.password_var.set("")
        self.result_var.set("Strength: Not checked")
        self.progress["value"] = 0
        self.suggestions.delete(0, tk.END)
        self.entry.focus()


if __name__ == "__main__":
    window = tk.Tk()
    app = PasswordCheckerApp(window)
    window.mainloop()
