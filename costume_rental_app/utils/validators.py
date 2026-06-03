from datetime import datetime


def require_text(value: str, field_name: str) -> str:
    text = value.strip()
    if not text:
        raise ValueError(f"{field_name} is required")
    return text


def parse_ui_date(date_text: str) -> datetime:
    return datetime.strptime(date_text.strip(), "%d/%m/%Y")


def parse_ui_datetime(date_text: str) -> datetime:
    return datetime.strptime(date_text.strip(), "%d/%m/%Y %H:%M")
