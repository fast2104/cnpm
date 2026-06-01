import sqlite3


class BaseDAO:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self.connection = connection
