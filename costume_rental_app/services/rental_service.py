from costume_rental_app.dao.rental_dao import RentalDAO
from costume_rental_app.models.rental import Rental

class RentalService:
    def __init__(self, rental_dao: RentalDAO) -> None:
        self.rental_dao = rental_dao

    def create_rental(self, rental: Rental, costume_id: int) -> int:
        return self.rental_dao.create(rental, costume_id, amount=1)

    def list_rentals(self, keyword: str = "", status: str = "All") -> list[dict]:
        return self.rental_dao.find_all(keyword, status)

    def list_active_rentals(self) -> list[dict]:
        return self.rental_dao.find_active()

    def get_summary(self, rentals: list[dict]) -> dict:
        total_rentings = len(rentals)
        pending_return = len([r for r in rentals if not r.get("returned")])
        total_revenue = sum(r.get("price", 0) * r.get("amount", 0) for r in rentals)
        return {
            "total_rentings": total_rentings,
            "pending_return": pending_return,
            "total_revenue": total_revenue
        }

    def get_rental_detail(self, rental_id: int) -> dict | None:
        return self.rental_dao.get_rental_detail(rental_id)
