import tkinter as tk
from tkinter import messagebox, ttk

from costume_rental_app.services.auth_service import AuthService


class LoginWindow(tk.Toplevel):
    def __init__(self, master: tk.Tk, auth_service: AuthService, on_success) -> None:
        super().__init__(master)
        self.auth_service = auth_service
        self.on_success = on_success
        self.title("Login")
        self.geometry("360x180")
        self.resizable(False, False)
        self.protocol("WM_DELETE_WINDOW", master.destroy)

        container = ttk.Frame(self, padding=16)
        container.pack(fill="both", expand=True)

        ttk.Label(container, text="Account").grid(row=0, column=0, sticky="w")
        self.account_var = tk.StringVar()
        ttk.Entry(container, textvariable=self.account_var).grid(row=0, column=1, sticky="ew", pady=4)

        ttk.Label(container, text="Password").grid(row=1, column=0, sticky="w")
        self.password_var = tk.StringVar()
        ttk.Entry(container, textvariable=self.password_var, show="*").grid(row=1, column=1, sticky="ew", pady=4)

        ttk.Button(container, text="Login", command=self._login).grid(row=2, column=0, columnspan=2, pady=10)
        container.columnconfigure(1, weight=1)

    def _login(self) -> None:
        user = self.auth_service.login(self.account_var.get(), self.password_var.get())
        if user is None:
            messagebox.showerror("Login", "Invalid account, please log in again")
            return
        self.on_success(user)
        self.destroy()
