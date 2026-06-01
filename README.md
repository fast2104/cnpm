# Costume Rental Management (Python Rewrite)

Python desktop rewrite of the original TypeScript OOP demo for costume rental management.

## Tech stack

- Python 3.11+
- Tkinter / ttk
- SQLite (`sqlite3`)
- `tkcalendar`

## Run

```bash
python -m pip install tkcalendar
python main.py
```

Default manager login:

- Account: `Storemanager`
- Password: `manager`

## Python architecture

```text
costume_rental_app/
├── main.py
├── config/database.py
├── models/
├── dao/
├── services/
├── ui/
└── utils/
```

Layers follow the TypeScript branch design:
- models/entities
- DAO data access with explicit SQL
- services for business logic
- Tkinter UI classes (no SQL in UI)

## Main modules

- Login/authentication
- Customer management (CRUD + search)
- Costume management (CRUD + search)
- Rental management
- Return management + invoice creation
- Costume statistics by date
- Sorting statistics by rent count / total amount descending
- Invoice detail view from statistics flow

## Notes

- SQLite file is auto-created as `costume_rental.db`.
- Database schema and seed data are initialized automatically on first run.
- The original TypeScript code is kept in `src/` as the reference implementation.
