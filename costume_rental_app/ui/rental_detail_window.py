import tkinter as tk
from tkinter import ttk
from costume_rental_app.services.rental_service import RentalService

class RentalDetailWindow(tk.Toplevel):
    def __init__(self, parent: tk.Widget, rental_service: RentalService, rental_id: int) -> None:
        super().__init__(parent)
        self.rental_service = rental_service
        self.rental_id = rental_id
        
        self.title(f"Renting Detail #{rental_id}")
        self.geometry("700x500")
        self.transient(parent)
        self.grab_set()

        self.detail_data = self.rental_service.get_rental_detail(rental_id)
        self._build_ui()

    def _build_ui(self) -> None:
        if not self.detail_data:
            ttk.Label(self, text="Rental not found.").pack(padx=20, pady=20)
            return

        main_frame = ttk.Frame(self, padding=10)
        main_frame.pack(fill="both", expand=True)

        # General info
        general_frame = ttk.LabelFrame(main_frame, text="General Information")
        general_frame.pack(fill="x", pady=5)
        
        ttk.Label(general_frame, text="Renting ID:").grid(row=0, column=0, sticky="w", padx=5, pady=2)
        ttk.Label(general_frame, text=self.detail_data["id"]).grid(row=0, column=1, sticky="w", padx=5, pady=2)
        
        ttk.Label(general_frame, text="Rental Day:").grid(row=1, column=0, sticky="w", padx=5, pady=2)
        ttk.Label(general_frame, text=self.detail_data["rental_day"]).grid(row=1, column=1, sticky="w", padx=5, pady=2)
        
        ttk.Label(general_frame, text="Status:").grid(row=2, column=0, sticky="w", padx=5, pady=2)
        status_label = ttk.Label(general_frame, text=self.detail_data["status"], font=("", 10, "bold"))
        status_label.grid(row=2, column=1, sticky="w", padx=5, pady=2)

        # Customer Info
        customer_frame = ttk.LabelFrame(main_frame, text="Customer Information")
        customer_frame.pack(fill="x", pady=5)

        ttk.Label(customer_frame, text="Name:").grid(row=0, column=0, sticky="w", padx=5, pady=2)
        ttk.Label(customer_frame, text=self.detail_data["customer_name"]).grid(row=0, column=1, sticky="w", padx=5, pady=2)
        
        ttk.Label(customer_frame, text="Telephone:").grid(row=1, column=0, sticky="w", padx=5, pady=2)
        ttk.Label(customer_frame, text=self.detail_data["customer_telephone"]).grid(row=1, column=1, sticky="w", padx=5, pady=2)

        ttk.Label(customer_frame, text="Address:").grid(row=2, column=0, sticky="w", padx=5, pady=2)
        ttk.Label(customer_frame, text=self.detail_data["customer_address"]).grid(row=2, column=1, sticky="w", padx=5, pady=2)

        # Collateral Info
        collateral_frame = ttk.LabelFrame(main_frame, text="Collateral Information")
        collateral_frame.pack(fill="x", pady=5)

        ttk.Label(collateral_frame, text="Condition:").grid(row=0, column=0, sticky="w", padx=5, pady=2)
        ttk.Label(collateral_frame, text=self.detail_data["collateral_condition"]).grid(row=0, column=1, sticky="w", padx=5, pady=2)

        ttk.Label(collateral_frame, text="Deposit:").grid(row=1, column=0, sticky="w", padx=5, pady=2)
        ttk.Label(collateral_frame, text=f"{self.detail_data['collateral_deposit']:,.0f} VND").grid(row=1, column=1, sticky="w", padx=5, pady=2)

        # Costumes Table
        table_frame = ttk.Frame(main_frame)
        table_frame.pack(fill="both", expand=True, pady=10)

        cols = ("code", "name", "price", "amount", "total")
        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings", height=5)
        for col, title, width in [
            ("code", "Code", 80), 
            ("name", "Costume Name", 200), 
            ("price", "Unit Price", 100), 
            ("amount", "Quantity", 80), 
            ("total", "Total", 100)
        ]:
            self.tree.heading(col, text=title)
            self.tree.column(col, width=width)
        self.tree.pack(fill="both", expand=True)

        for costume in self.detail_data.get("costumes", []):
            total = costume["price"] * costume["amount"]
            self.tree.insert("", "end", values=(
                costume["code"],
                costume["name"],
                f"{costume['price']:,.0f}",
                costume["amount"],
                f"{total:,.0f}"
            ))

        # Bottom buttons
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill="x", pady=10)
        ttk.Button(btn_frame, text="Back to List", command=self.destroy).pack(side="right")
