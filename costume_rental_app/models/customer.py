from dataclasses import dataclass

from .base_model import BaseModel


@dataclass
class Customer(BaseModel):
    name: str = ""
    address: str = ""
    telephone: str = ""
    email: str = ""
    identity_card_number: str = ""
