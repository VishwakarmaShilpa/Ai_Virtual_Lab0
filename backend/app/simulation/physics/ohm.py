def ohms_law(voltage: float, resistance: float) -> dict:
    if resistance <= 0:
        raise ValueError("Resistance must be greater than zero")
    current = voltage / resistance
    power = voltage * current
    return {
        "voltage": voltage,
        "resistance": resistance,
        "current": round(current, 4),
        "power": round(power, 4),
    }