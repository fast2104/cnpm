from dataclasses import dataclass

from .costume import Costume


@dataclass
class CostumeStatistic(Costume):
    number_of_rents: int = 0
    total_amount_collected: float = 0.0
