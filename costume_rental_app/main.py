import tkinter as tk

from costume_rental_app.config.database import Database
from costume_rental_app.dao.costume_dao import CostumeDAO
from costume_rental_app.dao.customer_dao import CustomerDAO
from costume_rental_app.dao.invoice_dao import InvoiceDAO
from costume_rental_app.dao.rental_dao import RentalDAO
from costume_rental_app.dao.return_dao import ReturnDAO
from costume_rental_app.dao.statistic_dao import StatisticDAO
from costume_rental_app.dao.user_dao import UserDAO
from costume_rental_app.services.auth_service import AuthService
from costume_rental_app.services.costume_service import CostumeService
from costume_rental_app.services.customer_service import CustomerService
from costume_rental_app.services.invoice_service import InvoiceService
from costume_rental_app.services.rental_service import RentalService
from costume_rental_app.services.return_service import ReturnService
from costume_rental_app.services.statistic_service import StatisticService
from costume_rental_app.ui.login_window import LoginWindow
from costume_rental_app.ui.main_window import MainWindow


def run() -> None:
    db = Database()
    db.initialize()

    user_dao = UserDAO(db.connection)
    customer_dao = CustomerDAO(db.connection)
    costume_dao = CostumeDAO(db.connection)
    rental_dao = RentalDAO(db.connection)
    return_dao = ReturnDAO(db.connection)
    invoice_dao = InvoiceDAO(db.connection)
    statistic_dao = StatisticDAO(db.connection)

    auth_service = AuthService(user_dao)
    customer_service = CustomerService(customer_dao)
    costume_service = CostumeService(costume_dao)
    rental_service = RentalService(rental_dao)
    invoice_service = InvoiceService(invoice_dao)
    return_service = ReturnService(return_dao, rental_dao, invoice_dao)
    statistic_service = StatisticService(statistic_dao)

    root = tk.Tk()
    root.title("Costume Rental Management")
    root.geometry("1180x760")
    root.withdraw()

    def on_login_success(current_user):
        root.deiconify()
        MainWindow(
            root,
            current_user=current_user,
            customer_service=customer_service,
            costume_service=costume_service,
            rental_service=rental_service,
            return_service=return_service,
            invoice_service=invoice_service,
            statistic_service=statistic_service,
            customer_dao=customer_dao,
            costume_dao=costume_dao,
        )

    LoginWindow(root, auth_service, on_login_success)

    try:
        root.mainloop()
    finally:
        db.close()


if __name__ == "__main__":
    run()
