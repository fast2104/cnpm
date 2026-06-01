from dataclasses import dataclass

from .base_model import BaseModel


@dataclass
class User(BaseModel):
    account: str = ""
    password: str = ""
    role: str = ""
    name: str = ""
