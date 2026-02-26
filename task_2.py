from random import sample


def get_numbers_ticket(min: int, max: int, quantity: int) -> list[int]:
    if not (1 <= min <= max <= 1000):
        return []
    if not (0 < quantity <= max - min + 1):
        return []
    numbers = sample(range(min, max + 1), quantity)
    return sorted(numbers)

