from dataclasses import dataclass

from .base_model import BaseModel


@dataclass
class Costume(BaseModel):
    code: str = ""
    name: str = ""
    model: str = ""
    genre: str = ""
    color: str = ""
    price: float = 0.0
