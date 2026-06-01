import tkinter as tk
from tkinter import messagebox, ttk

from costume_rental_app.models.customer import Customer
from costume_rental_app.services.customer_service import CustomerService
from costume_rental_app.ui.base_window import BaseTab


class CustomerTab(BaseTab):
    def __init__(self, parent: ttk.Notebook, customer_service: CustomerService) -> None:
        super().__init__(parent)
        self.customer_service = customer_service
        self.selected_id: int | None = None
        self._build_ui()
        self.refresh()

    def _build_ui(self) -> None:
        form = ttk.LabelFrame(self, text="Customer")
        form.pack(fill="x", padx=8, pady=8)

        self.name_var = tk.StringVar()
        self.telephone_var = tk.StringVar()
        self.address_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.id_card_var = tk.StringVar()
        self.search_var = tk.StringVar()

        fields = [
            ("Name", self.name_var),
            ("Telephone", self.telephone_var),
            ("Address", self.address_var),
            ("Email", self.email_var),
            ("ID Card", self.id_card_var),
        ]
        for idx, (label, var) in enumerate(fields):
            ttk.Label(form, text=label).grid(row=idx, column=0, sticky="w", padx=4, pady=2)
            ttk.Entry(form, textvariable=var, width=40).grid(row=idx, column=1, sticky="ew", padx=4, pady=2)

        actions = ttk.Frame(form)
        actions.grid(row=0, column=2, rowspan=5, padx=8)
        ttk.Button(actions, text="Add", command=self.add).pack(fill="x", pady=2)
        ttk.Button(actions, text="Update", command=self.update).pack(fill="x", pady=2)
        ttk.Button(actions, text="Delete", command=self.delete).pack(fill="x", pady=2)
        ttk.Button(actions, text="Clear", command=self.clear_form).pack(fill="x", pady=2)

        search_bar = ttk.Frame(self)
        search_bar.pack(fill="x", padx=8)
        ttk.Entry(search_bar, textvariable=self.search_var).pack(side="left", fill="x", expand=True)
        ttk.Button(search_bar, text="Search", command=self.refresh).pack(side="left", padx=4)
        ttk.Button(search_bar, text="Refresh", command=self._refresh_all).pack(side="left")

        cols = ("id", "name", "tel", "address", "email", "id_card")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=12)
        for col, title, width in [
            ("id", "ID", 60),
            ("name", "Name", 180),
            ("tel", "Telephone", 120),
            ("address", "Address", 220),
            ("email", "Email", 180),
            ("id_card", "ID Card", 120),
        ]:
            self.tree.heading(col, text=title)
            self.tree.column(col, width=width)
        self.tree.pack(fill="both", expand=True, padx=8, pady=8)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def _refresh_all(self) -> None:
        self.search_var.set("")
        self.refresh()

    def refresh(self) -> None:
        self.clear_tree(self.tree)
        customers = self.customer_service.find_customers(self.search_var.get())
        for c in customers:
            self.tree.insert("", "end", values=(c.id, c.name, c.telephone, c.address, c.email, c.identity_card_number))

    def on_select(self, _event) -> None:
        item = self.tree.focus()
        if not item:
            return
        values = self.tree.item(item, "values")
        self.selected_id = int(values[0])
        self.name_var.set(values[1])
        self.telephone_var.set(values[2])
        self.address_var.set(values[3])
        self.email_var.set(values[4])
        self.id_card_var.set(values[5])

    def add(self) -> None:
        try:
            self.customer_service.create_customer(
                Customer(
                    name=self.name_var.get(),
                    telephone=self.telephone_var.get(),
                    address=self.address_var.get(),
                    email=self.email_var.get(),
                    identity_card_number=self.id_card_var.get(),
                )
            )
            self.clear_form()
            self.refresh()
        except Exception as exc:
            messagebox.showerror("Customer", str(exc))

    def update(self) -> None:
        if not self.selected_id:
            return
        try:
            self.customer_service.update_customer(
                Customer(
                    id=self.selected_id,
                    name=self.name_var.get(),
                    telephone=self.telephone_var.get(),
                    address=self.address_var.get(),
                    email=self.email_var.get(),
                    identity_card_number=self.id_card_var.get(),
                )
            )
            self.refresh()
        except Exception as exc:
            messagebox.showerror("Customer", str(exc))

    def delete(self) -> None:
        if not self.selected_id:
            return
        if messagebox.askyesno("Customer", "Delete selected customer?"):
            try:
                self.customer_service.delete_customer(self.selected_id)
                self.clear_form()
                self.refresh()
            except Exception as exc:
                messagebox.showerror("Customer", str(exc))

    def clear_form(self) -> None:
        self.selected_id = None
        self.name_var.set("")
        self.telephone_var.set("")
        self.address_var.set("")
        self.email_var.set("")
        self.id_card_var.set("")
