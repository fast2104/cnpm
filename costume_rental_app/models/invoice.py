from dataclasses import dataclass

from .base_model import BaseModel


@dataclass
class Invoice(BaseModel):
    user_id: int = 0
    customer_id: int = 0
    rental_id: int = 0
    return_record_id: int = 0
