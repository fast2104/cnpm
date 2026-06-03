import tkinter as tk
from tkinter import ttk

from costume_rental_app.services.invoice_service import InvoiceService


class InvoiceDetailWindow(tk.Toplevel):
    def __init__(self, master: tk.Misc, invoice_service: InvoiceService, invoice_id: int) -> None:
        super().__init__(master)
        self.title(f"Invoice #{invoice_id}")
        self.geometry("900x240")

        detail = invoice_service.invoice_detail(invoice_id)
        cols = (
            "borrower", "tel", "address", "borrowed", "payment", "amount", "total", "note"
        )
        tree = ttk.Treeview(self, columns=cols, show="headings", height=1)
        for col, heading in zip(cols, [
            "Name of borrower", "Tel", "Address", "Borrowed date and time",
            "Payment date and time", "Amount", "Total amount", "Note"
        ]):
            tree.heading(col, text=heading)
            tree.column(col, width=110)
        tree.pack(fill="both", expand=True, padx=8, pady=8)

        if detail:
            tree.insert(
                "",
                "end",
                values=(
                    detail["borrower_name"],
                    detail["telephone"],
                    detail["address"],
                    detail["borrowed_datetime"],
                    detail["payment_datetime"],
                    detail["amount"],
                    f"{detail['total_amount']:,.0f}",
                    detail["note"],
                ),
            )
