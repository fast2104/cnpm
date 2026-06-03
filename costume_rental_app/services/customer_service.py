from costume_rental_app.dao.customer_dao import CustomerDAO
from costume_rental_app.models.customer import Customer
from costume_rental_app.utils.validators import require_text


class CustomerService:
    def __init__(self, customer_dao: CustomerDAO) -> None:
        self.customer_dao = customer_dao

    def create_customer(self, customer: Customer) -> int:
        customer.name = require_text(customer.name, "Name")
        customer.telephone = require_text(customer.telephone, "Telephone")
        return self.customer_dao.create(customer)

    def update_customer(self, customer: Customer) -> None:
        customer.name = require_text(customer.name, "Name")
        self.customer_dao.update(customer)

    def delete_customer(self, customer_id: int) -> None:
        self.customer_dao.delete(customer_id)

    def find_customers(self, keyword: str = "") -> list[Customer]:
        return self.customer_dao.search(keyword) if keyword.strip() else self.customer_dao.find_all()
