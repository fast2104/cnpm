import tkinter as tk
from tkinter import ttk

from costume_rental_app.dao.costume_dao import CostumeDAO
from costume_rental_app.dao.customer_dao import CustomerDAO
from costume_rental_app.models.user import User
from costume_rental_app.services.costume_service import CostumeService
from costume_rental_app.services.customer_service import CustomerService
from costume_rental_app.services.invoice_service import InvoiceService
from costume_rental_app.services.rental_service import RentalService
from costume_rental_app.services.return_service import ReturnService
from costume_rental_app.services.statistic_service import StatisticService
from costume_rental_app.ui.costume_tab import CostumeTab
from costume_rental_app.ui.customer_tab import CustomerTab
from costume_rental_app.ui.rental_tab import RentalTab
from costume_rental_app.ui.return_tab import ReturnTab
from costume_rental_app.ui.statistic_tab import StatisticTab


class MainWindow(ttk.Frame):
    def __init__(
        self,
        master: tk.Tk,
        current_user: User,
        customer_service: CustomerService,
        costume_service: CostumeService,
        rental_service: RentalService,
        return_service: ReturnService,
        invoice_service: InvoiceService,
        statistic_service: StatisticService,
        customer_dao: CustomerDAO,
        costume_dao: CostumeDAO,
    ) -> None:
        super().__init__(master)
        self.pack(fill="both", expand=True)

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True)

        customer_tab = CustomerTab(notebook, customer_service)
        costume_tab = CostumeTab(notebook, costume_service)
        rental_tab = RentalTab(
            notebook, rental_service, customer_dao, costume_dao, current_user
        )
        return_tab = ReturnTab(notebook, return_service, rental_service, current_user)
        statistic_tab = StatisticTab(notebook, statistic_service, invoice_service)

        notebook.add(customer_tab, text="Customers")
        notebook.add(costume_tab, text="Costumes")
        notebook.add(rental_tab, text="Rentals")
        notebook.add(return_tab, text="Returns / Invoices")
        notebook.add(statistic_tab, text="Statistics")

        def refresh_selected_tab(_event: tk.Event) -> None:
            selected_tab = notebook.select()
            if selected_tab == str(rental_tab):
                rental_tab.refresh()
            elif selected_tab == str(return_tab):
                return_tab.refresh()

        notebook.bind("<<NotebookTabChanged>>", refresh_selected_tab)
