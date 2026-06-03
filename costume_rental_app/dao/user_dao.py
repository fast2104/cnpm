import sqlite3

from costume_rental_app.dao.base_dao import BaseDAO
from costume_rental_app.models.user import User


class UserDAO(BaseDAO):
    def authenticate_manager(self, account: str, password: str) -> User | None:
        row = self.connection.execute(
            "SELECT * FROM users WHERE account = ? AND password = ? AND role = 'manager'",
            (account, password),
        ).fetchone()
        return self._map_user(row) if row else None

    def find_all(self) -> list[User]:
        rows = self.connection.execute("SELECT * FROM users ORDER BY id").fetchall()
        return [self._map_user(row) for row in rows]

    def create(self, user: User) -> int:
        cursor = self.connection.execute(
            "INSERT INTO users(account, password, role, name) VALUES (?, ?, ?, ?)",
            (user.account, user.password, user.role, user.name),
        )
        self.connection.execute(
            "INSERT INTO accounts(username, password, role, user_id) VALUES (?, ?, ?, ?)",
            (user.account, user.password, user.role, cursor.lastrowid),
        )
        self.connection.commit()
        if cursor.lastrowid is None:
            raise RuntimeError("Failed to create user: missing lastrowid")
        return int(cursor.lastrowid)

    @staticmethod
    def _map_user(row: sqlite3.Row) -> User:
        return User(
            id=row["id"],
            account=row["account"],
            password=row["password"],
            role=row["role"],
            name=row["name"],
        )
