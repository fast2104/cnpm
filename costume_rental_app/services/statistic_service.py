from datetime import datetime

from costume_rental_app.dao.statistic_dao import StatisticDAO
from costume_rental_app.models.costume_statistic import CostumeStatistic


class StatisticService:
    def __init__(self, statistic_dao: StatisticDAO) -> None:
        self.statistic_dao = statistic_dao

    def get_statistics(self, start: datetime, end: datetime) -> list[CostumeStatistic]:
        if start > end:
            raise ValueError("Invalid date entered, please re-enter")
        start_ts = start.strftime("%Y-%m-%d 00:00")
        end_ts = end.strftime("%Y-%m-%d 23:59")
        return self.statistic_dao.get_costume_statistics(start_ts, end_ts)

    @staticmethod
    def sort_by_rents(stats: list[CostumeStatistic]) -> list[CostumeStatistic]:
        return sorted(stats, key=lambda item: item.number_of_rents, reverse=True)

    @staticmethod
    def sort_by_amount(stats: list[CostumeStatistic]) -> list[CostumeStatistic]:
        return sorted(stats, key=lambda item: item.total_amount_collected, reverse=True)
