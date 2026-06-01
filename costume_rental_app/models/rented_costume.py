from dataclasses import dataclass

from .base_model import BaseModel


@dataclass
class RentedCostume(BaseModel):
    rental_id: int = 0
    costume_id: int = 0
    price: float = 0.0
    amount: int = 1
