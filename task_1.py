from datetime import datetime


def get_days_from_today(date: str) -> int:
    try:
        target_date = datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Неправильний формат дати, очікується 'YYYY-MM-DD'")
    today = datetime.today().date()
    delta = today - target_date
    return delta.days

