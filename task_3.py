import re


def normalize_phone(phone_number: str) -> str:
    phone_number = phone_number.strip()
    if phone_number.startswith("+"):
        digits = re.sub(r"\D", "", phone_number[1:])
        return "+" + digits
    digits = re.sub(r"\D", "", phone_number)
    if digits.startswith("380"):
        return "+" + digits
    return "+38" + digits

