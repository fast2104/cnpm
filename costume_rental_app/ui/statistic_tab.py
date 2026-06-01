from datetime import datetime
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

from tkcalendar import DateEntry

from costume_rental_app.services.invoice_service import InvoiceService
from costume_rental_app.services.statistic_service import StatisticService
from costume_rental_app.ui.base_window import BaseTab
from costume_rental_app.ui.invoice_detail_window import InvoiceDetailWindow


class StatisticTab(BaseTab):
    def __init__(self, parent: ttk.Notebook, statistic_service: StatisticService, invoice_service: InvoiceService) -> None:
        super().__init__(parent)
        self.statistic_service = statistic_service
        self.invoice_service = invoice_service
        self.stats = []
        self.start: datetime | None = None
        self.end: datetime | None = None
        self.code_to_invoice_rows: dict[str, list[dict]] = {}
        self._build_ui()

    def _build_ui(self) -> None:
        controls = ttk.Frame(self)
        controls.pack(fill="x", padx=8, pady=8)

        ttk.Label(controls, text="Start date").pack(side="left")
        self.start_picker = DateEntry(controls, date_pattern="dd/mm/yyyy")
        self.start_picker.pack(side="left", padx=4)

        ttk.Label(controls, text="End date").pack(side="left")
        self.end_picker = DateEntry(controls, date_pattern="dd/mm/yyyy")
        self.end_picker.pack(side="left", padx=4)

        ttk.Button(controls, text="Filter", command=self.filter_stats).pack(side="left", padx=4)
        ttk.Button(controls, text="Sort rents ↓", command=self.sort_rents).pack(side="left", padx=4)
        ttk.Button(controls, text="Sort total ↓", command=self.sort_amount).pack(side="left", padx=4)
        ttk.Button(controls, text="View invoice details", command=self.open_invoice_detail).pack(side="left", padx=4)

        cols = ("id", "code", "name", "model", "genre", "color", "price", "rents", "total")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=16)
        for col, title, width in [
            ("id", "ID", 50), ("code", "Code", 80), ("name", "Name", 140), ("model", "Model", 90),
            ("genre", "Genre", 90), ("color", "Color", 90), ("price", "Price", 90), ("rents", "Number of rents", 120), ("total", "Total amount", 120),
        ]:
            self.tree.heading(col, text=title)
            self.tree.column(col, width=width)
        self.tree.pack(fill="both", expand=True, padx=8, pady=8)

    def filter_stats(self) -> None:
        try:
            self.start = datetime.strptime(self.start_picker.get(), "%d/%m/%Y")
            self.end = datetime.strptime(self.end_picker.get(), "%d/%m/%Y")
            self.stats = self.statistic_service.get_statistics(self.start, self.end)
            self._refresh_tree()
            self._load_invoices_for_codes()
        except Exception as exc:
            messagebox.showerror("Statistics", str(exc))

    def _load_invoices_for_codes(self) -> None:
        self.code_to_invoice_rows = {}
        if not self.start or not self.end:
            return
        start_ts = self.start.strftime("%Y-%m-%d 00:00")
        end_ts = self.end.strftime("%Y-%m-%d 23:59")
        for stat in self.stats:
            self.code_to_invoice_rows[stat.code] = self.invoice_service.list_for_costume_period(stat.code, start_ts, end_ts)

    def sort_rents(self) -> None:
        self.stats = self.statistic_service.sort_by_rents(self.stats)
        self._refresh_tree()

    def sort_amount(self) -> None:
        self.stats = self.statistic_service.sort_by_amount(self.stats)
        self._refresh_tree()

    def _refresh_tree(self) -> None:
        self.clear_tree(self.tree)
        for s in self.stats:
            self.tree.insert(
                "",
                "end",
                values=(s.id, s.code, s.name, s.model, s.genre, s.color, f"{s.price:,.0f}", s.number_of_rents, f"{s.total_amount_collected:,.0f}"),
            )

    def open_invoice_detail(self) -> None:
        selected = self.tree.focus()
        if not selected:
            return
        code = self.tree.item(selected, "values")[1]
        invoice_rows = self.code_to_invoice_rows.get(code, [])
        if not invoice_rows:
            messagebox.showinfo("Invoice", "No invoices in selected period")
            return
        invoice_id = invoice_rows[0]["id"]
        if len(invoice_rows) > 1:
            options = ", ".join(str(row["id"]) for row in invoice_rows)
            picked = simpledialog.askinteger(
                "Invoice",
                f"Multiple invoices found ({options}). Enter invoice id:",
                parent=self,
            )
            if picked is None:
                return
            if picked not in {row["id"] for row in invoice_rows}:
                messagebox.showerror("Invoice", "Invoice id is not in selected statistic period")
                return
            invoice_id = picked
        InvoiceDetailWindow(self, self.invoice_service, invoice_id=invoice_id)
