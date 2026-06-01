from costume_rental_app.dao.rental_dao import RentalDAO
from costume_rental_app.models.rental import Rental


class RentalService:
    def __init__(self, rental_dao: RentalDAO) -> None:
        self.rental_dao = rental_dao

    def create_rental(self, rental: Rental, costume_id: int) -> int:
        return self.rental_dao.create(rental, costume_id, amount=1)

    def list_rentals(self) -> list[dict]:
        return self.rental_dao.find_all()

    def list_active_rentals(self) -> list[dict]:
        return self.rental_dao.find_active()
