from dataclasses import dataclass

from .base_model import BaseModel


@dataclass
class ReturnRecord(BaseModel):
    return_day: str = ""
    note: str = ""
    user_id: int = 0
    customer_id: int = 0
    condition_of_costume: str = "Tot"
    compensation_fee: float = 0.0
    rental_id: int = 0
