from costume_rental_app.dao.costume_dao import CostumeDAO
from costume_rental_app.models.costume import Costume
from costume_rental_app.utils.validators import require_text


class CostumeService:
    def __init__(self, costume_dao: CostumeDAO) -> None:
        self.costume_dao = costume_dao

    def create_costume(self, costume: Costume) -> int:
        costume.code = require_text(costume.code, "Code")
        costume.name = require_text(costume.name, "Name")
        return self.costume_dao.create(costume)

    def update_costume(self, costume: Costume) -> None:
        costume.code = require_text(costume.code, "Code")
        self.costume_dao.update(costume)

    def delete_costume(self, costume_id: int) -> None:
        self.costume_dao.delete(costume_id)

    def find_costumes(self, keyword: str = "") -> list[Costume]:
        return self.costume_dao.search(keyword) if keyword.strip() else self.costume_dao.find_all()
