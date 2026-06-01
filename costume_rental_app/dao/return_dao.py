from costume_rental_app.dao.base_dao import BaseDAO


class ReturnDAO(BaseDAO):
    def create_return(self, *, return_day: str, note: str, user_id: int, customer_id: int, rental_id: int,
                      condition_of_costume: str, compensation_fee: float) -> int:
        cursor = self.connection.execute(
            """
            INSERT INTO return_records(return_day, note, user_id, customer_id, condition_of_costume, compensation_fee, rental_id)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (return_day, note, user_id, customer_id, condition_of_costume, compensation_fee, rental_id),
        )
        self.connection.commit()
        return int(cursor.lastrowid)

    def create_return_costume(self, *, return_record_id: int, rented_costume_id: int, price: float,
                              amount: int, deposit: float) -> int:
        cursor = self.connection.execute(
            """
            INSERT INTO return_costumes(return_record_id, rented_costume_id, price, amount, deposit)
            VALUES (?, ?, ?, ?, ?)
            """,
            (return_record_id, rented_costume_id, price, amount, deposit),
        )
        self.connection.commit()
        return int(cursor.lastrowid)

    def find_all(self) -> list[dict]:
        rows = self.connection.execute(
            """
            SELECT rr.id, rr.return_day, rr.note, rr.condition_of_costume, rr.compensation_fee,
                   c.name AS customer_name, co.code AS costume_code
            FROM return_records rr
            JOIN customers c ON c.id = rr.customer_id
            JOIN rentals r ON r.id = rr.rental_id
            JOIN rented_costumes rc ON rc.rental_id = r.id
            JOIN costumes co ON co.id = rc.costume_id
            ORDER BY rr.id
            """
        ).fetchall()
        return [dict(row) for row in rows]
