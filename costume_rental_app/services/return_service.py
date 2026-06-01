from costume_rental_app.dao.invoice_dao import InvoiceDAO
from costume_rental_app.dao.rental_dao import RentalDAO
from costume_rental_app.dao.return_dao import ReturnDAO


class ReturnService:
    def __init__(self, return_dao: ReturnDAO, rental_dao: RentalDAO, invoice_dao: InvoiceDAO) -> None:
        self.return_dao = return_dao
        self.rental_dao = rental_dao
        self.invoice_dao = invoice_dao

    def create_return(
        self,
        *,
        return_day: str,
        note: str,
        user_id: int,
        rental_id: int,
        condition_of_costume: str,
        compensation_fee: float,
    ) -> tuple[int, int]:
        rental = self.rental_dao.find_by_id(rental_id)
        if rental is None:
            raise ValueError("Rental not found")
        rented = self.rental_dao.get_open_rented_costume(rental_id)
        if rented is None:
            raise ValueError("This renting is already returned")

        return_record_id = self.return_dao.create_return(
            return_day=return_day,
            note=note,
            user_id=user_id,
            customer_id=rental.customer_id,
            rental_id=rental_id,
            condition_of_costume=condition_of_costume,
            compensation_fee=compensation_fee,
        )
        self.return_dao.create_return_costume(
            return_record_id=return_record_id,
            rented_costume_id=int(rented.id),
            price=rented.price,
            amount=rented.amount,
            deposit=rental.collateral_deposit,
        )
        invoice_id = self.invoice_dao.create(user_id, rental.customer_id, rental_id, return_record_id)
        return return_record_id, invoice_id

    def list_returns(self) -> list[dict]:
        return self.return_dao.find_all()
