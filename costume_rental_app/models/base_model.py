from dataclasses import dataclass


@dataclass
class BaseModel:
    id: int | None = None
