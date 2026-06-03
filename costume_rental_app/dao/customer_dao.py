from costume_rental_app.dao.base_dao import BaseDAO
from costume_rental_app.models.customer import Customer


class CustomerDAO(BaseDAO):
    def create(self, customer: Customer) -> int:
        cursor = self.connection.execute(
            """
            INSERT INTO customers(name, address, telephone, email, identity_card_number)
            VALUES (?, ?, ?, ?, ?)
            """,
            (customer.name, customer.address, customer.telephone, customer.email, customer.identity_card_number),
        )
        self.connection.commit()
        return int(cursor.lastrowid)

    def update(self, customer: Customer) -> None:
        self.connection.execute(
            """
            UPDATE customers
            SET name = ?, address = ?, telephone = ?, email = ?, identity_card_number = ?
            WHERE id = ?
            """,
            (customer.name, customer.address, customer.telephone, customer.email, customer.identity_card_number, customer.id),
        )
        self.connection.commit()

    def delete(self, customer_id: int) -> None:
        self.connection.execute("DELETE FROM customers WHERE id = ?", (customer_id,))
        self.connection.commit()

    def find_by_id(self, customer_id: int) -> Customer | None:
        row = self.connection.execute("SELECT * FROM customers WHERE id = ?", (customer_id,)).fetchone()
        return self._map_customer(row) if row else None

    def find_all(self) -> list[Customer]:
        rows = self.connection.execute("SELECT * FROM customers ORDER BY id").fetchall()
        return [self._map_customer(row) for row in rows]

    def search(self, keyword: str) -> list[Customer]:
        query = f"%{keyword.strip()}%"
        rows = self.connection.execute(
            """
            SELECT * FROM customers
            WHERE name LIKE ? OR telephone LIKE ? OR identity_card_number LIKE ?
            ORDER BY id
            """,
            (query, query, query),
        ).fetchall()
        return [self._map_customer(row) for row in rows]

    @staticmethod
    def _map_customer(row: object) -> Customer:
        return Customer(
            id=row["id"],
            name=row["name"],
            address=row["address"],
            telephone=row["telephone"],
            email=row["email"],
            identity_card_number=row["identity_card_number"],
        )
