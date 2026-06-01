from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk

from tkcalendar import DateEntry

from costume_rental_app.dao.costume_dao import CostumeDAO
from costume_rental_app.dao.customer_dao import CustomerDAO
from costume_rental_app.models.rental import Rental
from costume_rental_app.models.user import User
from costume_rental_app.services.rental_service import RentalService
from costume_rental_app.ui.base_window import BaseTab


class RentalTab(BaseTab):
    def __init__(
        self,
        parent: ttk.Notebook,
        rental_service: RentalService,
        customer_dao: CustomerDAO,
        costume_dao: CostumeDAO,
        current_user: User,
    ) -> None:
        super().__init__(parent)
        self.rental_service = rental_service
        self.customer_dao = customer_dao
        self.costume_dao = costume_dao
        self.current_user = current_user
        self.customer_map: dict[str, int] = {}
        self.costume_map: dict[str, int] = {}
        self._build_ui()
        self.refresh()

    def _build_ui(self) -> None:
        form = ttk.LabelFrame(self, text="Rent costume")
        form.pack(fill="x", padx=8, pady=8)

        self.customer_var = tk.StringVar()
        self.costume_var = tk.StringVar()
        self.deposit_var = tk.StringVar(value="300000")
        self.condition_var = tk.StringVar(value="Tot")
        self.note_var = tk.StringVar()
        self.hour_var = tk.StringVar(value="10")
        self.minute_var = tk.StringVar(value="00")

        ttk.Label(form, text="Customer").grid(row=0, column=0, sticky="w", padx=4, pady=2)
        self.customer_combo = ttk.Combobox(form, textvariable=self.customer_var, state="readonly", width=35)
        self.customer_combo.grid(row=0, column=1, sticky="ew", padx=4, pady=2)

        ttk.Label(form, text="Costume").grid(row=1, column=0, sticky="w", padx=4, pady=2)
        self.costume_combo = ttk.Combobox(form, textvariable=self.costume_var, state="readonly", width=35)
        self.costume_combo.grid(row=1, column=1, sticky="ew", padx=4, pady=2)

        ttk.Label(form, text="Rental date").grid(row=2, column=0, sticky="w", padx=4, pady=2)
        self.date_entry = DateEntry(form, date_pattern="dd/mm/yyyy")
        self.date_entry.grid(row=2, column=1, sticky="w", padx=4, pady=2)

        time_frame = ttk.Frame(form)
        time_frame.grid(row=2, column=1, sticky="e", padx=4)
        ttk.Entry(time_frame, textvariable=self.hour_var, width=3).pack(side="left")
        ttk.Label(time_frame, text=":").pack(side="left")
        ttk.Entry(time_frame, textvariable=self.minute_var, width=3).pack(side="left")

        ttk.Label(form, text="Collateral condition").grid(row=3, column=0, sticky="w", padx=4, pady=2)
        ttk.Entry(form, textvariable=self.condition_var).grid(row=3, column=1, sticky="ew", padx=4, pady=2)

        ttk.Label(form, text="Deposit").grid(row=4, column=0, sticky="w", padx=4, pady=2)
        ttk.Entry(form, textvariable=self.deposit_var).grid(row=4, column=1, sticky="ew", padx=4, pady=2)

        ttk.Label(form, text="Note").grid(row=5, column=0, sticky="w", padx=4, pady=2)
        ttk.Entry(form, textvariable=self.note_var).grid(row=5, column=1, sticky="ew", padx=4, pady=2)

        ttk.Button(form, text="Create renting", command=self.create_renting).grid(row=0, column=2, rowspan=2, padx=8)

        cols = ("id", "customer", "costume", "day", "total", "status")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=14)
        for col, title, width in [
            ("id", "ID", 50), ("customer", "Customer", 180), ("costume", "Costume", 180),
            ("day", "Rental day", 130), ("total", "Total amount", 110), ("status", "Status", 90),
        ]:
            self.tree.heading(col, text=title)
            self.tree.column(col, width=width)
        self.tree.pack(fill="both", expand=True, padx=8, pady=8)

    def _load_options(self) -> None:
        self.customer_map = {f"{c.name} - {c.telephone}": int(c.id) for c in self.customer_dao.find_all() if c.id is not None}
        self.costume_map = {f"{c.code} - {c.name}": int(c.id) for c in self.costume_dao.find_all() if c.id is not None}
        self.customer_combo["values"] = list(self.customer_map.keys())
        self.costume_combo["values"] = list(self.costume_map.keys())
        if self.customer_combo["values"]:
            self.customer_combo.current(0)
        if self.costume_combo["values"]:
            self.costume_combo.current(0)

    def create_renting(self) -> None:
        try:
            customer_id = self.customer_map[self.customer_var.get()]
            costume_id = self.costume_map[self.costume_var.get()]
            rental_dt = datetime.strptime(
                f"{self.date_entry.get()} {int(self.hour_var.get()):02d}:{int(self.minute_var.get()):02d}",
                "%d/%m/%Y %H:%M",
            )
            rental_id = self.rental_service.create_rental(
                Rental(
                    rental_day=rental_dt.strftime("%Y-%m-%d %H:%M"),
                    note=self.note_var.get().strip(),
                    user_id=int(self.current_user.id),
                    customer_id=customer_id,
                    collateral_condition=self.condition_var.get().strip() or "Tot",
                    collateral_deposit=float(self.deposit_var.get()),
                ),
                costume_id,
            )
            messagebox.showinfo("Renting", f"Created renting #{rental_id}")
            self.refresh()
        except Exception as exc:
            messagebox.showerror("Renting", str(exc))

    def refresh(self) -> None:
        self._load_options()
        self.clear_tree(self.tree)
        for row in self.rental_service.list_rentals():
            status = "Returned" if row["returned"] else "Renting"
            self.tree.insert(
                "",
                "end",
                values=(
                    row["id"],
                    row["customer_name"],
                    f"{row['costume_code']} - {row['costume_name']}",
                    row["rental_day"],
                    f"{row['price'] * row['amount']:,.0f}",
                    status,
                ),
            )
