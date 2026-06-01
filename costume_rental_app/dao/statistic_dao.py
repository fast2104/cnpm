from costume_rental_app.dao.base_dao import BaseDAO
from costume_rental_app.models.costume_statistic import CostumeStatistic


class StatisticDAO(BaseDAO):
    def get_costume_statistics(self, start_ts: str, end_ts: str) -> list[CostumeStatistic]:
        rows = self.connection.execute(
            """
            SELECT co.id, co.code, co.name, co.model, co.genre, co.color, co.price,
                   SUM(rc.amount) AS number_of_rents,
                   SUM(rc.amount * rc.price) AS total_amount_collected
            FROM rentals r
            JOIN rented_costumes rc ON rc.rental_id = r.id
            JOIN costumes co ON co.id = rc.costume_id
            WHERE r.rental_day BETWEEN ? AND ?
            GROUP BY co.id, co.code, co.name, co.model, co.genre, co.color, co.price
            ORDER BY co.id
            """,
            (start_ts, end_ts),
        ).fetchall()
        return [
            CostumeStatistic(
                id=row["id"],
                code=row["code"],
                name=row["name"],
                model=row["model"],
                genre=row["genre"],
                color=row["color"],
                price=row["price"],
                number_of_rents=row["number_of_rents"] or 0,
                total_amount_collected=row["total_amount_collected"] or 0,
            )
            for row in rows
        ]
