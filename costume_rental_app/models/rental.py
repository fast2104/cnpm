from dataclasses import dataclass

from .base_model import BaseModel


@dataclass
class Rental(BaseModel):
    rental_day: str = ""
    note: str = ""
    user_id: int = 0
    customer_id: int = 0
    collateral_condition: str = "Tot"
    collateral_deposit: float = 0.0
