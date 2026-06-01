from costume_rental_app.dao.base_dao import BaseDAO


class InvoiceDAO(BaseDAO):
    def create(self, user_id: int, customer_id: int, rental_id: int, return_record_id: int) -> int:
        cursor = self.connection.execute(
            "INSERT INTO invoices(user_id, customer_id, rental_id, return_record_id) VALUES (?, ?, ?, ?)",
            (user_id, customer_id, rental_id, return_record_id),
        )
        self.connection.commit()
        return int(cursor.lastrowid)

    def find_by_id(self, invoice_id: int) -> dict | None:
        row = self.connection.execute(
            """
            SELECT i.id, c.name AS borrower_name, c.telephone, c.address,
                   r.rental_day AS borrowed_datetime, rr.return_day AS payment_datetime,
                   rc.amount, (rc.amount * rc.price + rr.compensation_fee) AS total_amount, rr.note
            FROM invoices i
            JOIN customers c ON c.id = i.customer_id
            JOIN rentals r ON r.id = i.rental_id
            JOIN return_records rr ON rr.id = i.return_record_id
            JOIN rented_costumes rc ON rc.rental_id = r.id
            WHERE i.id = ?
            LIMIT 1
            """,
            (invoice_id,),
        ).fetchone()
        return dict(row) if row else None

    def list_for_costume_period(self, costume_code: str, start_ts: str, end_ts: str) -> list[dict]:
        rows = self.connection.execute(
            """
            SELECT i.id, c.name AS borrower_name, r.rental_day, rr.return_day,
                   (rc.amount * rc.price + rr.compensation_fee) AS total_amount
            FROM invoices i
            JOIN rentals r ON r.id = i.rental_id
            JOIN return_records rr ON rr.id = i.return_record_id
            JOIN customers c ON c.id = i.customer_id
            JOIN rented_costumes rc ON rc.rental_id = r.id
            JOIN costumes co ON co.id = rc.costume_id
            WHERE co.code = ? AND r.rental_day BETWEEN ? AND ?
            ORDER BY i.id
            """,
            (costume_code, start_ts, end_ts),
        ).fetchall()
        return [dict(row) for row in rows]
