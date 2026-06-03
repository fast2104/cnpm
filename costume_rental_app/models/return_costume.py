from dataclasses import dataclass

from .base_model import BaseModel


@dataclass
class ReturnCostume(BaseModel):
    return_record_id: int = 0
    rented_costume_id: int = 0
    price: float = 0.0
    amount: int = 1
    deposit: float = 0.0
