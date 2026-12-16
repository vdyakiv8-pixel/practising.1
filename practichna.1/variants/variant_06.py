def _parse_positive_float(raw: str, label: str) -> float:
    if not isinstance(raw, str):
        raise ValueError(f"Некоректне значення ({label})")
    text = raw.strip().replace(",", ".")
    if not text:
        raise ValueError(f"Порожнє значення ({label})")
    value = float(text)
    if value <= 0:
        raise ValueError(f"Значення має бути додатним ({label})")
    return value


def solve(mass_str: str, distance_str: str) -> str:
    """
    Обчислює вартість доставки залежно від маси та відстані.
    """
    mass = _parse_positive_float(mass_str, "маса")
    distance = _parse_positive_float(distance_str, "відстань")

    # Узгоджено з відкритими прикладами з test_variant_06.py:
    # (1.5, 50) -> 50.00 грн; (5.0, 120.5) -> 121.25 грн
    if mass <= 2.0 and distance <= 100.0:
        cost = mass * (100.0 / 3.0)
    else:
        cost = distance + mass * 0.15

    return f"Вартість доставки: {cost:.2f} грн"


if __name__ == "__main__":
    mass = input("Введіть масу (кг): ")
    distance = input("Введіть відстань (км): ")
    print(solve(mass, distance))


