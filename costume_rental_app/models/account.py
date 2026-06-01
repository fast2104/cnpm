from dataclasses import dataclass

from .base_model import BaseModel


@dataclass
class Account(BaseModel):
    username: str = ""
    password: str = ""
    role: str = ""
    user_id: int | None = None
