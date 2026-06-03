import sqlite3

from costume_rental_app.dao.base_dao import BaseDAO
from costume_rental_app.models.costume import Costume


class CostumeDAO(BaseDAO):
    def create(self, costume: Costume) -> int:
        cursor = self.connection.execute(
            """
            INSERT INTO costumes(code, name, model, genre, color, price)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                costume.code,
                costume.name,
                costume.model,
                costume.genre,
                costume.color,
                costume.price,
            ),
        )
        self.connection.commit()
        if cursor.lastrowid is None:
            raise RuntimeError("Failed to create costume: missing lastrowid")
        return int(cursor.lastrowid)

    def update(self, costume: Costume) -> None:
        self.connection.execute(
            """
            UPDATE costumes
            SET code = ?, name = ?, model = ?, genre = ?, color = ?, price = ?
            WHERE id = ?
            """,
            (
                costume.code,
                costume.name,
                costume.model,
                costume.genre,
                costume.color,
                costume.price,
                costume.id,
            ),
        )
        self.connection.commit()

    def delete(self, costume_id: int) -> None:
        self.connection.execute("DELETE FROM costumes WHERE id = ?", (costume_id,))
        self.connection.commit()

    def find_by_id(self, costume_id: int) -> Costume | None:
        row = self.connection.execute(
            "SELECT * FROM costumes WHERE id = ?", (costume_id,)
        ).fetchone()
        return self._map_costume(row) if row else None

    def find_all(self) -> list[Costume]:
        rows = self.connection.execute("SELECT * FROM costumes ORDER BY id").fetchall()
        return [self._map_costume(row) for row in rows]

    def search(self, keyword: str) -> list[Costume]:
        query = f"%{keyword.strip()}%"
        rows = self.connection.execute(
            """
            SELECT * FROM costumes
            WHERE code LIKE ? OR name LIKE ? OR model LIKE ? OR genre LIKE ?
            ORDER BY id
            """,
            (query, query, query, query),
        ).fetchall()
        return [self._map_costume(row) for row in rows]

    @staticmethod
    def _map_costume(row: sqlite3.Row) -> Costume:
        return Costume(
            id=row["id"],
            code=row["code"],
            name=row["name"],
            model=row["model"],
            genre=row["genre"],
            color=row["color"],
            price=row["price"],
        )
