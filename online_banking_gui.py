import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime


class BankSystem:
    def __init__(self):
        self.users = {}

    def create_account(self, username, password):
        if username in self.users:
            return False, "Username already exists."
        self.users[username] = {
            "password": password,
            "balance": 0.0,
            "transactions": []
        }
        return True, "Account created successfully."

    def login(self, username, password):
        if username not in self.users:
            return False, "User does not exist."
        if self.users[username]["password"] != password:
            return False, "Incorrect password."
        return True, "Login successful."

    def deposit(self, username, amount):
        if amount <= 0:
            return False, "Deposit amount must be greater than 0."
        self.users[username]["balance"] += amount
        self.users[username]["transactions"].append(
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - Deposited: Rs.{amount:.2f}"
        )
        return True, f"Rs.{amount:.2f} deposited successfully."

    def withdraw(self, username, amount):
        if amount <= 0:
            return False, "Withdrawal amount must be greater than 0."
        if self.users[username]["balance"] < amount:
            return False, "Insufficient funds."
        self.users[username]["balance"] -= amount
        self.users[username]["transactions"].append(
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - Withdrawn: Rs.{amount:.2f}"
        )
        return True, f"Rs.{amount:.2f} withdrawn successfully."

    def get_balance(self, username):
        return self.users[username]["balance"]

    def get_transactions(self, username):
        return self.users[username]["transactions"]


class BankingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Online Banking System")
        self.root.geometry("500x500")
        self.root.configure(bg="#e6f2ff")

        self.bank = BankSystem()
        self.current_user = None

        self.build_login_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def build_login_screen(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text="Online Banking System",
            font=("Arial", 20, "bold"),
            bg="#e6f2ff",
            fg="#003366"
        ).pack(pady=20)

        tk.Label(self.root, text="Username", font=("Arial", 12), bg="#e6f2ff").pack(pady=5)
        self.username_entry = tk.Entry(self.root, font=("Arial", 12))
        self.username_entry.pack(pady=5)

        tk.Label(self.root, text="Password", font=("Arial", 12), bg="#e6f2ff").pack(pady=5)
        self.password_entry = tk.Entry(self.root, font=("Arial", 12), show="*")
        self.password_entry.pack(pady=5)

        tk.Button(
            self.root,
            text="Login",
            font=("Arial", 12),
            bg="#4CAF50",
            fg="white",
            width=15,
            command=self.login_user
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Create Account",
            font=("Arial", 12),
            bg="#2196F3",
            fg="white",
            width=15,
            command=self.create_account
        ).pack(pady=5)

    def login_user(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password.")
            return

        success, message = self.bank.login(username, password)
        if success:
            self.current_user = username
            messagebox.showinfo("Success", message)
            self.build_dashboard()
        else:
            messagebox.showerror("Login Failed", message)

    def create_account(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Please enter username and password to create account.")
            return

        success, message = self.bank.create_account(username, password)
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)

    def build_dashboard(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text=f"Welcome, {self.current_user}",
            font=("Arial", 18, "bold"),
            bg="#e6f2ff",
            fg="#003366"
        ).pack(pady=20)

        tk.Button(
            self.root,
            text="Deposit",
            font=("Arial", 12),
            bg="#4CAF50",
            fg="white",
            width=20,
            command=self.deposit_money
        ).pack(pady=8)

        tk.Button(
            self.root,
            text="Withdraw",
            font=("Arial", 12),
            bg="#f44336",
            fg="white",
            width=20,
            command=self.withdraw_money
        ).pack(pady=8)

        tk.Button(
            self.root,
            text="Check Balance",
            font=("Arial", 12),
            bg="#2196F3",
            fg="white",
            width=20,
            command=self.check_balance
        ).pack(pady=8)

        tk.Button(
            self.root,
            text="Transaction History",
            font=("Arial", 12),
            bg="#9C27B0",
            fg="white",
            width=20,
            command=self.show_transactions
        ).pack(pady=8)

        tk.Button(
            self.root,
            text="Logout",
            font=("Arial", 12),
            bg="#555555",
            fg="white",
            width=20,
            command=self.logout
        ).pack(pady=20)

    def deposit_money(self):
        amount = simpledialog.askfloat("Deposit", "Enter amount to deposit:")
        if amount is None:
            return

        success, message = self.bank.deposit(self.current_user, amount)
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)

    def withdraw_money(self):
        amount = simpledialog.askfloat("Withdraw", "Enter amount to withdraw:")
        if amount is None:
            return

        success, message = self.bank.withdraw(self.current_user, amount)
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)

    def check_balance(self):
        balance = self.bank.get_balance(self.current_user)
        messagebox.showinfo("Balance", f"Current Balance: Rs.{balance:.2f}")

    def show_transactions(self):
        transactions = self.bank.get_transactions(self.current_user)

        transaction_window = tk.Toplevel(self.root)
        transaction_window.title("Transaction History")
        transaction_window.geometry("450x300")

        tk.Label(
            transaction_window,
            text="Transaction History",
            font=("Arial", 14, "bold")
        ).pack(pady=10)

        text_area = tk.Text(transaction_window, width=50, height=12, font=("Arial", 10))
        text_area.pack(pady=10)

        if transactions:
            for transaction in transactions:
                text_area.insert(tk.END, transaction + "\n")
        else:
            text_area.insert(tk.END, "No transactions found.")

        text_area.config(state="disabled")

    def logout(self):
        self.current_user = None
        self.build_login_screen()


if __name__ == "__main__":
    root = tk.Tk()
    app = BankingApp(root)
    root.mainloop()
