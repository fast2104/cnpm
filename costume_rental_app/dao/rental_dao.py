from costume_rental_app.dao.base_dao import BaseDAO
from costume_rental_app.models.rental import Rental
from costume_rental_app.models.rented_costume import RentedCostume


class RentalDAO(BaseDAO):
    def create(self, rental: Rental, costume_id: int, amount: int = 1) -> int:
        cursor = self.connection.execute(
            """
            INSERT INTO rentals(rental_day, note, user_id, customer_id, collateral_condition, collateral_deposit)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                rental.rental_day,
                rental.note,
                rental.user_id,
                rental.customer_id,
                rental.collateral_condition,
                rental.collateral_deposit,
            ),
        )
        rental_id = int(cursor.lastrowid)
        costume_row = self.connection.execute(
            "SELECT price FROM costumes WHERE id = ?", (costume_id,)
        ).fetchone()
        if not costume_row:
            raise ValueError("Costume not found")
        self.connection.execute(
            "INSERT INTO rented_costumes(rental_id, costume_id, price, amount) VALUES (?, ?, ?, ?)",
            (rental_id, costume_id, costume_row["price"], amount),
        )
        self.connection.commit()
        return rental_id

    def find_all(self, keyword: str = "", status: str = "All") -> list[dict]:
        query = """
            SELECT r.id, r.rental_day, r.note, c.name AS customer_name,
                   co.code AS costume_code, co.name AS costume_name,
                   rc.amount, rc.price,
                   CASE WHEN EXISTS(
                       SELECT 1 FROM return_costumes rtc WHERE rtc.rented_costume_id = rc.id
                   ) THEN 1 ELSE 0 END AS returned
            FROM rentals r
            JOIN customers c ON c.id = r.customer_id
            JOIN rented_costumes rc ON rc.rental_id = r.id
            JOIN costumes co ON co.id = rc.costume_id
            WHERE 1=1
        """
        params = []
        if keyword:
            query += " AND (c.name LIKE ? OR co.code LIKE ?)"
            params.extend([f"%{keyword}%", f"%{keyword}%"])
            
        if status == "Pending":
            query += " AND NOT EXISTS(SELECT 1 FROM return_costumes rtc WHERE rtc.rented_costume_id = rc.id)"
        elif status == "Returned":
            query += " AND EXISTS(SELECT 1 FROM return_costumes rtc WHERE rtc.rented_costume_id = rc.id)"

        query += " ORDER BY r.id"
        
        rows = self.connection.execute(query, params).fetchall()
        return [dict(row) for row in rows]

    def find_active(self) -> list[dict]:
        rows = self.connection.execute(
            """
            SELECT r.id, c.name AS customer_name, co.code AS costume_code, co.name AS costume_name
            FROM rentals r
            JOIN customers c ON c.id = r.customer_id
            JOIN rented_costumes rc ON rc.rental_id = r.id
            JOIN costumes co ON co.id = rc.costume_id
            LEFT JOIN return_costumes rtc ON rtc.rented_costume_id = rc.id
            WHERE rtc.id IS NULL
            ORDER BY r.id
            """
        ).fetchall()
        return [dict(row) for row in rows]

    def find_by_id(self, rental_id: int) -> Rental | None:
        row = self.connection.execute("SELECT * FROM rentals WHERE id = ?", (rental_id,)).fetchone()
        if not row:
            return None
        return Rental(
            id=row["id"],
            rental_day=row["rental_day"],
            note=row["note"],
            user_id=row["user_id"],
            customer_id=row["customer_id"],
            collateral_condition=row["collateral_condition"],
            collateral_deposit=row["collateral_deposit"],
        )

    def get_open_rented_costume(self, rental_id: int) -> RentedCostume | None:
        row = self.connection.execute(
            """
            SELECT rc.*
            FROM rented_costumes rc
            LEFT JOIN return_costumes rtc ON rtc.rented_costume_id = rc.id
            WHERE rc.rental_id = ? AND rtc.id IS NULL
            LIMIT 1
            """,
            (rental_id,),
        ).fetchone()
        if not row:
            return None
        return RentedCostume(
            id=row["id"],
            rental_id=row["rental_id"],
            costume_id=row["costume_id"],
            price=row["price"],
            amount=row["amount"],
        )

    def get_rental_detail(self, rental_id: int) -> dict | None:
        rental_row = self.connection.execute(
            """
            SELECT r.id, r.rental_day, r.note, r.collateral_condition, r.collateral_deposit,
                   c.name as customer_name, c.telephone as customer_telephone, c.address as customer_address,
                   CASE WHEN NOT EXISTS(
                       SELECT 1 FROM rented_costumes rc 
                       LEFT JOIN return_costumes rtc ON rc.id = rtc.rented_costume_id 
                       WHERE rc.rental_id = r.id AND rtc.id IS NULL
                   ) THEN 'Returned' ELSE 'Pending' END as status
            FROM rentals r
            JOIN customers c ON c.id = r.customer_id
            WHERE r.id = ?
            """,
            (rental_id,)
        ).fetchone()

        if not rental_row:
            return None

        costumes_rows = self.connection.execute(
            """
            SELECT co.code, co.name, rc.price, rc.amount
            FROM rented_costumes rc
            JOIN costumes co ON co.id = rc.costume_id
            WHERE rc.rental_id = ?
            """,
            (rental_id,)
        ).fetchall()

        detail = dict(rental_row)
        detail["costumes"] = [dict(row) for row in costumes_rows]
        return detail
