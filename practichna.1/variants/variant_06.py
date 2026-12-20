import math

ERROR_MESSAGE = "Помилка: маса та відстань мають бути додатними."

LIGHT_MAX_KG = 2.0        # до 2 кг включно
MEDIUM_MAX_KG = 10.0      # до 10 кг включно
LIGHT_TARIFF = 40.00
MEDIUM_TARIFF = 70.00
HEAVY_TARIFF = 100.00

FREE_DISTANCE_KM = 100.0  # відстань без надбавки
SURCHARGE_PER_KM = 2.50   # грн за кожен км понад 100
MIN_COST = 50.00


def _parse_number(raw: str) -> float | None:
    """Перетворює рядок на скінченне число; None, якщо це неможливо."""
    if not isinstance(raw, str):
        return None
    try:
        value = float(raw.strip().replace(",", "."))
    except ValueError:
        return None
    return value if math.isfinite(value) else None


def solve(mass_str: str, distance_str: str) -> str:
    """Обчислює вартість доставки за масою (кг) та відстанню (км)."""
    mass = _parse_number(mass_str)
    distance = _parse_number(distance_str)

    if mass is None or distance is None or mass <= 0 or distance <= 0:
        return ERROR_MESSAGE

    # Базовий тариф за масою (межі включно: 2 кг і 10 кг)
    if mass <= LIGHT_MAX_KG:
        cost = LIGHT_TARIFF
    elif mass <= MEDIUM_MAX_KG:
        cost = MEDIUM_TARIFF
    else:
        cost = HEAVY_TARIFF

    # Надбавка нараховується лише за кілометри понад 100
    if distance > FREE_DISTANCE_KM:
        cost += (distance - FREE_DISTANCE_KM) * SURCHARGE_PER_KM

    # Мінімальна вартість замовлення
    cost = max(cost, MIN_COST)

    return f"Вартість доставки: {cost:.2f} грн"


if __name__ == "__main__":
    mass_input = input("Введіть масу (кг): ")
    distance_input = input("Введіть відстань (км): ")
    print(solve(mass_input, distance_input))
