from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk

from tkcalendar import DateEntry

from costume_rental_app.models.user import User
from costume_rental_app.services.return_service import ReturnService
from costume_rental_app.services.rental_service import RentalService
from costume_rental_app.ui.base_window import BaseTab


class ReturnTab(BaseTab):
    def __init__(self, parent: ttk.Notebook, return_service: ReturnService, rental_service: RentalService, current_user: User) -> None:
        super().__init__(parent)
        self.return_service = return_service
        self.rental_service = rental_service
        self.current_user = current_user
        self.rental_map: dict[str, int] = {}
        self._build_ui()
        self.refresh()

    def _build_ui(self) -> None:
        form = ttk.LabelFrame(self, text="Return costume")
        form.pack(fill="x", padx=8, pady=8)

        self.renting_var = tk.StringVar()
        self.condition_var = tk.StringVar(value="Tot")
        self.compensation_var = tk.StringVar(value="0")
        self.note_var = tk.StringVar()
        self.hour_var = tk.StringVar(value="10")
        self.minute_var = tk.StringVar(value="00")

        ttk.Label(form, text="Renting").grid(row=0, column=0, sticky="w", padx=4, pady=2)
        self.renting_combo = ttk.Combobox(form, textvariable=self.renting_var, state="readonly", width=48)
        self.renting_combo.grid(row=0, column=1, sticky="ew", padx=4, pady=2)

        ttk.Label(form, text="Return date").grid(row=1, column=0, sticky="w", padx=4, pady=2)
        self.date_entry = DateEntry(form, date_pattern="dd/mm/yyyy")
        self.date_entry.grid(row=1, column=1, sticky="w", padx=4, pady=2)
        time_frame = ttk.Frame(form)
        time_frame.grid(row=1, column=1, sticky="e", padx=4)
        ttk.Entry(time_frame, textvariable=self.hour_var, width=3).pack(side="left")
        ttk.Label(time_frame, text=":").pack(side="left")
        ttk.Entry(time_frame, textvariable=self.minute_var, width=3).pack(side="left")

        ttk.Label(form, text="Condition").grid(row=2, column=0, sticky="w", padx=4, pady=2)
        ttk.Entry(form, textvariable=self.condition_var).grid(row=2, column=1, sticky="ew", padx=4, pady=2)

        ttk.Label(form, text="Compensation fee").grid(row=3, column=0, sticky="w", padx=4, pady=2)
        ttk.Entry(form, textvariable=self.compensation_var).grid(row=3, column=1, sticky="ew", padx=4, pady=2)

        ttk.Label(form, text="Note").grid(row=4, column=0, sticky="w", padx=4, pady=2)
        ttk.Entry(form, textvariable=self.note_var).grid(row=4, column=1, sticky="ew", padx=4, pady=2)

        ttk.Button(form, text="Create return", command=self.create_return).grid(row=0, column=2, rowspan=2, padx=8)

        cols = ("id", "customer", "costume", "day", "condition", "fee", "note")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=14)
        for col, title, width in [
            ("id", "ID", 60), ("customer", "Customer", 170), ("costume", "Costume", 100),
            ("day", "Return day", 130), ("condition", "Condition", 110), ("fee", "Compensation", 110), ("note", "Note", 180),
        ]:
            self.tree.heading(col, text=title)
            self.tree.column(col, width=width)
        self.tree.pack(fill="both", expand=True, padx=8, pady=8)

    def _load_active_rentals(self) -> None:
        active = self.rental_service.list_active_rentals()
        self.rental_map = {
            f"#{item['id']} - {item['customer_name']} - {item['costume_code']} {item['costume_name']}": item["id"]
            for item in active
        }
        self.renting_combo["values"] = list(self.rental_map.keys())
        if self.renting_combo["values"]:
            self.renting_combo.current(0)

    def create_return(self) -> None:
        if not self.renting_var.get():
            messagebox.showwarning("Return", "No active renting")
            return
        try:
            rental_id = self.rental_map[self.renting_var.get()]
            return_dt = datetime.strptime(
                f"{self.date_entry.get()} {int(self.hour_var.get()):02d}:{int(self.minute_var.get()):02d}",
                "%d/%m/%Y %H:%M",
            )
            return_id, invoice_id = self.return_service.create_return(
                return_day=return_dt.strftime("%Y-%m-%d %H:%M"),
                note=self.note_var.get().strip(),
                user_id=int(self.current_user.id),
                rental_id=rental_id,
                condition_of_costume=self.condition_var.get().strip() or "Tot",
                compensation_fee=float(self.compensation_var.get()),
            )
            messagebox.showinfo("Return", f"Created return #{return_id} and invoice #{invoice_id}")
            self.refresh()
        except Exception as exc:
            messagebox.showerror("Return", str(exc))

    def refresh(self) -> None:
        self._load_active_rentals()
        self.clear_tree(self.tree)
        for row in self.return_service.list_returns():
            self.tree.insert(
                "",
                "end",
                values=(
                    row["id"],
                    row["customer_name"],
                    row["costume_code"],
                    row["return_day"],
                    row["condition_of_costume"],
                    f"{row['compensation_fee']:,.0f}",
                    row["note"],
                ),
            )
