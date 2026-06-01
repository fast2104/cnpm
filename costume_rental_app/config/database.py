from __future__ import annotations

import sqlite3
from datetime import datetime
from pathlib import Path

from costume_rental_app.utils.constants import DATETIME_FMT, DB_FILE


class Database:
    def __init__(self, db_path: str | None = None) -> None:
        base = Path(__file__).resolve().parents[2]
        self.db_path = str(base / (db_path or DB_FILE))
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys = ON")

    def initialize(self) -> None:
        cursor = self.connection.cursor()
        cursor.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                account TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                role TEXT NOT NULL,
                name TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                role TEXT NOT NULL,
                user_id INTEGER,
                FOREIGN KEY(user_id) REFERENCES users(id)
            );

            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                address TEXT NOT NULL,
                telephone TEXT NOT NULL,
                email TEXT NOT NULL,
                identity_card_number TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS costumes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE,
                name TEXT NOT NULL,
                model TEXT NOT NULL,
                genre TEXT NOT NULL,
                color TEXT NOT NULL,
                price REAL NOT NULL
            );

            CREATE TABLE IF NOT EXISTS rentals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                rental_day TEXT NOT NULL,
                note TEXT NOT NULL,
                user_id INTEGER NOT NULL,
                customer_id INTEGER NOT NULL,
                collateral_condition TEXT NOT NULL,
                collateral_deposit REAL NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id),
                FOREIGN KEY(customer_id) REFERENCES customers(id)
            );

            CREATE TABLE IF NOT EXISTS rented_costumes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                rental_id INTEGER NOT NULL,
                costume_id INTEGER NOT NULL,
                price REAL NOT NULL,
                amount INTEGER NOT NULL,
                FOREIGN KEY(rental_id) REFERENCES rentals(id),
                FOREIGN KEY(costume_id) REFERENCES costumes(id)
            );

            CREATE TABLE IF NOT EXISTS return_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                return_day TEXT NOT NULL,
                note TEXT NOT NULL,
                user_id INTEGER NOT NULL,
                customer_id INTEGER NOT NULL,
                condition_of_costume TEXT NOT NULL,
                compensation_fee REAL NOT NULL,
                rental_id INTEGER NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id),
                FOREIGN KEY(customer_id) REFERENCES customers(id),
                FOREIGN KEY(rental_id) REFERENCES rentals(id)
            );

            CREATE TABLE IF NOT EXISTS return_costumes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                return_record_id INTEGER NOT NULL,
                rented_costume_id INTEGER NOT NULL UNIQUE,
                price REAL NOT NULL,
                amount INTEGER NOT NULL,
                deposit REAL NOT NULL,
                FOREIGN KEY(return_record_id) REFERENCES return_records(id),
                FOREIGN KEY(rented_costume_id) REFERENCES rented_costumes(id)
            );

            CREATE TABLE IF NOT EXISTS invoices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                customer_id INTEGER NOT NULL,
                rental_id INTEGER NOT NULL,
                return_record_id INTEGER NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id),
                FOREIGN KEY(customer_id) REFERENCES customers(id),
                FOREIGN KEY(rental_id) REFERENCES rentals(id),
                FOREIGN KEY(return_record_id) REFERENCES return_records(id)
            );
            """
        )
        self.connection.commit()
        self.seed_if_empty()

    def seed_if_empty(self) -> None:
        cursor = self.connection.cursor()
        if cursor.execute("SELECT COUNT(*) FROM users").fetchone()[0] > 0:
            return

        users = [
            ("Storemanager", "manager", "manager", "Store Manager"),
            ("Admin", "admin", "admin", "Administrative Manager"),
            ("Salesagent", "saleagent", "sale", "Sales Agent"),
            ("Accountstaff", "accountstaff", "staff", "Account Staff"),
            ("Warehousemanager", "warehousemanager", "warehouse", "Warehouse Manager"),
        ]
        cursor.executemany(
            "INSERT INTO users(account, password, role, name) VALUES (?, ?, ?, ?)", users
        )
        cursor.executemany(
            "INSERT INTO accounts(username, password, role, user_id) VALUES (?, ?, ?, ?)",
            [(u[0], u[1], u[2], idx + 1) for idx, u in enumerate(users)],
        )

        costumes = [
            ("AD001", "Ao Dai", "AD-2023", "Traditional", "White", 300000),
            ("VD002", "Evening Gown", "VD-2024", "Modern", "Red", 500000),
            ("AV003", "Suit", "AV-2022", "Office", "Black", 320000),
        ]
        cursor.executemany(
            "INSERT INTO costumes(code, name, model, genre, color, price) VALUES (?, ?, ?, ?, ?, ?)",
            costumes,
        )

        customers = [
            ("Nguyen Dieu Anh", "Thuy Khue, Ha Noi", "0834022701", "dieuanhnguyen@gmail.com", "0012042701"),
            ("Trinh Hoang Anh", "Hoang Mai, Ha Noi", "0838020112", "hoanganhtrinh@gmail.com", "0012080112"),
            ("Nguyen Ha Anh", "O Cho Dua, Ha Noi", "0834022506", "haanhnguyen@gmail.com", "0012042506"),
            ("Tran Anh Dung", "To Huu, Ha Noi", "0337588200", "dungtrananh@gmail.com", "0012043009"),
            ("Nguyen Viet Tu", "Ba Dinh, Ha Noi", "0337588201", "tunguyenviet@gmail.com", "0012041204"),
            ("Do Hai Long", "Hoang Mai, Ha Noi", "0337588202", "longdohai@gmail.com", "0012041205"),
            ("Do Tien Anh", "Hai Ba Trung, Ha Noi", "0337588203", "tienanhdo@gmail.com", "0012041206"),
            ("Dang Tran Tien", "Cau Giay, Ha Noi", "0337588204", "tiendangtran@gmail.com", "0012041207"),
            ("Do Thuy Anh", "Tay Ho, Ha Noi", "0337588205", "thuyanhdo@gmail.com", "0012041208"),
            ("Tran Binh An", "Giai Phong, Ha Noi", "0337588206", "antranbinh@gmail.com", "0012041209"),
            ("Pham Thi Ngoc", "Kim Ma, Ha Noi", "0337588207", "ngocphamthi@gmail.com", "0012041210"),
            ("Nguyen Ngoc Linh", "Co Nhue, Ha Noi", "0337588208", "linhnguyenngoc@gmail.com", "0012041211"),
        ]
        cursor.executemany(
            "INSERT INTO customers(name, address, telephone, email, identity_card_number) VALUES (?, ?, ?, ?, ?)",
            customers,
        )

        rental_rows = [
            ("01-01-2024 18:25", 9, 2, 400000),
            ("12-02-2024 13:20", 10, 2, 400000),
            ("06-04-2024 06:40", 11, 2, 400000),
            ("29-09-2024 12:15", 12, 2, 400000),
            ("01-10-2024 14:00", 2, 1, 500000),
            ("25-10-2024 16:15", 3, 1, 500000),
            ("27-10-2024 10:30", 1, 1, 500000),
            ("23-11-2024 08:30", 4, 3, 300000),
            ("26-11-2024 08:35", 5, 3, 300000),
            ("01-12-2024 10:20", 6, 3, 300000),
            ("09-12-2024 13:50", 7, 3, 300000),
            ("20-12-2024 14:00", 8, 3, 300000),
        ]

        return_rows = [
            ("02-01-2024 20:25", "Tot", 0, ""),
            ("13-02-2024 13:00", "Binh thuong", 0, ""),
            ("07-04-2024 08:20", "Binh thuong", 0, ""),
            ("30-09-2024 12:30", "Bung chi", 0, ""),
            ("02-10-2024 10:30", "Dinh ban", 0, ""),
            ("26-10-2025 12:00", "Binh thuong", 0, ""),
            ("28-10-2024 09:45", "Binh thuong", 0, ""),
            ("24-11-2024 10:00", "Tot", 0, ""),
            ("27-11-2024 10:35", "Binh thuong", 0, ""),
            ("02-12-2024 10:50", "Rach nhe", 200000, "Den bu 200,000"),
            ("10-12-2024 12:50", "Binh thuong", 0, ""),
            ("21-12-2024 17:00", "Dinh ban", 0, ""),
        ]

        for idx, row in enumerate(rental_rows, start=1):
            rental_day = datetime.strptime(row[0], DATETIME_FMT).strftime("%Y-%m-%d %H:%M")
            cursor.execute(
                """
                INSERT INTO rentals(rental_day, note, user_id, customer_id, collateral_condition, collateral_deposit)
                VALUES (?, '', 1, ?, 'Tot', ?)
                """,
                (rental_day, row[1], row[3]),
            )
            rental_id = cursor.lastrowid
            costume_id = row[2]
            price = cursor.execute("SELECT price FROM costumes WHERE id = ?", (costume_id,)).fetchone()[0]
            cursor.execute(
                "INSERT INTO rented_costumes(rental_id, costume_id, price, amount) VALUES (?, ?, ?, 1)",
                (rental_id, costume_id, price),
            )
            rented_costume_id = cursor.lastrowid
            ret = return_rows[idx - 1]
            return_day = datetime.strptime(ret[0], DATETIME_FMT).strftime("%Y-%m-%d %H:%M")
            cursor.execute(
                """
                INSERT INTO return_records(return_day, note, user_id, customer_id, condition_of_costume, compensation_fee, rental_id)
                VALUES (?, ?, 1, ?, ?, ?, ?)
                """,
                (return_day, ret[3], row[1], ret[1], ret[2], rental_id),
            )
            return_record_id = cursor.lastrowid
            cursor.execute(
                """
                INSERT INTO return_costumes(return_record_id, rented_costume_id, price, amount, deposit)
                VALUES (?, ?, ?, 1, ?)
                """,
                (return_record_id, rented_costume_id, price, row[3]),
            )
            cursor.execute(
                "INSERT INTO invoices(user_id, customer_id, rental_id, return_record_id) VALUES (1, ?, ?, ?)",
                (row[1], rental_id, return_record_id),
            )

        self.connection.commit()

    def close(self) -> None:
        self.connection.close()
