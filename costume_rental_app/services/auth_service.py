from costume_rental_app.dao.user_dao import UserDAO
from costume_rental_app.models.user import User


class AuthService:
    def __init__(self, user_dao: UserDAO) -> None:
        self.user_dao = user_dao

    def login(self, account: str, password: str) -> User | None:
        return self.user_dao.authenticate_manager(account.strip(), password)
