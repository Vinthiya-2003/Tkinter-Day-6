import tkinter as tk
from tkinter import messagebox

class DynamicForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Dynamic Form with Enable/Disable States")
        self.root.geometry("400x250")
        self.root.config(bg="#f4f4f4")

        # --- Title ---
        tk.Label(root, text="User Registration Form", font=("Arial", 14, "bold"), bg="#f4f4f4").pack(pady=10)

        # --- Name Field ---
        frame_name = tk.Frame(root, bg="#f4f4f4")
        frame_name.pack(pady=5)
        tk.Label(frame_name, text="Name:", font=("Arial", 11), bg="#f4f4f4").pack(side=tk.LEFT, padx=5)
        self.entry_name = tk.Entry(frame_name, font=("Arial", 11), width=30)
        self.entry_name.pack(side=tk.LEFT)
        self.entry_name.bind("<KeyRelease>", self.validate_form)

        # --- Email Field ---
        frame_email = tk.Frame(root, bg="#f4f4f4")
        frame_email.pack(pady=5)
        tk.Label(frame_email, text="Email:", font=("Arial", 11), bg="#f4f4f4").pack(side=tk.LEFT, padx=5)
        self.entry_email = tk.Entry(frame_email, font=("Arial", 11), width=30)
        self.entry_email.pack(side=tk.LEFT)
        self.entry_email.bind("<KeyRelease>", self.validate_form)

        # --- Status Message ---
        self.status_label = tk.Label(root, text="", fg="red", bg="#f4f4f4", font=("Arial", 10))
        self.status_label.pack(pady=5)

        # --- Submit Button ---
        self.submit_btn = tk.Button(root, text="Submit", state=tk.DISABLED, bg="#4CAF50", fg="white",
                                    font=("Arial", 11, "bold"), width=15, command=self.submit_form)
        self.submit_btn.pack(pady=10)

    # --- Validation Function ---
    def validate_form(self, event=None):
        name = self.entry_name.get().strip()
        email = self.entry_email.get().strip()

        if not name:
            self.status_label.config(text="Name cannot be empty.")
            self.submit_btn.config(state=tk.DISABLED)
            return

        if not email or "@" not in email or "." not in email:
            self.status_label.config(text="Enter a valid email address.")
            self.submit_btn.config(state=tk.DISABLED)
            return

        # If valid
        self.status_label.config(text="")
        self.submit_btn.config(state=tk.NORMAL)

    # --- Submit Function ---
    def submit_form(self):
        name = self.entry_name.get().strip()
        email = self.entry_email.get().strip()
        if name and email:
            messagebox.showinfo("Success", f"Form submitted successfully!\n\nName: {name}\nEmail: {email}")
            self.entry_name.delete(0, tk.END)
            self.entry_email.delete(0, tk.END)
            self.submit_btn.config(state=tk.DISABLED)
        else:
            messagebox.showerror("Error", "Please fill all fields correctly.")

# --- Run App ---
if __name__ == "__main__":
    root = tk.Tk()
    app = DynamicForm(root)
    root.mainloop()
