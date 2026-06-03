from costume_rental_app.dao.invoice_dao import InvoiceDAO


class InvoiceService:
    def __init__(self, invoice_dao: InvoiceDAO) -> None:
        self.invoice_dao = invoice_dao

    def invoice_detail(self, invoice_id: int) -> dict | None:
        return self.invoice_dao.find_by_id(invoice_id)

    def list_for_costume_period(self, costume_code: str, start_ts: str, end_ts: str) -> list[dict]:
        return self.invoice_dao.list_for_costume_period(costume_code, start_ts, end_ts)
