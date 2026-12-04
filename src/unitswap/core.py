"""Simple unit converter: length, mass, time, data size and temperature."""

# category -> {unit: size in the category's base unit}
_FACTORS = {
    "length": {"mm": 0.001, "cm": 0.01, "m": 1, "km": 1000,
               "in": 0.0254, "ft": 0.3048, "yd": 0.9144, "mi": 1609.344},
    "mass": {"mg": 1e-6, "g": 0.001, "kg": 1,
             "lb": 0.45359237, "oz": 0.028349523125},
    "time": {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800},
    "data": {"b": 1, "kb": 1000, "mb": 1000**2, "gb": 1000**3,
             "kib": 1024, "mib": 1024**2, "gib": 1024**3},
}
_TEMPS = {"c", "f", "k"}

_CATEGORY = {unit: cat for cat, units in _FACTORS.items() for unit in units}
_CATEGORY.update({t: "temperature" for t in _TEMPS})


def supported_units() -> dict:
    """Return {category: [units]}."""
    out = {cat: list(units) for cat, units in _FACTORS.items()}
    out["temperature"] = sorted(_TEMPS)
    return out


def _to_celsius(value: float, unit: str) -> float:
    if unit == "c":
        return value
    if unit == "f":
        return (value - 32) * 5 / 9
    return value - 273.15


def _from_celsius(value: float, unit: str) -> float:
    if unit == "c":
        return value
    if unit == "f":
        return value * 9 / 5 + 32
    return value + 273.15


def convert(value: float, from_unit: str, to_unit: str) -> float:
    """Convert `value` between units, e.g. convert(5, 'km', 'mi')."""
    src, dst = from_unit.strip().lower(), to_unit.strip().lower()
    for u in (src, dst):
        if u not in _CATEGORY:
            raise ValueError(f"Unknown unit: {u!r}")
    if _CATEGORY[src] != _CATEGORY[dst]:
        raise ValueError(f"Cannot convert {_CATEGORY[src]} to {_CATEGORY[dst]}")
    if _CATEGORY[src] == "temperature":
        result = _from_celsius(_to_celsius(value, src), dst)
    else:
        factors = _FACTORS[_CATEGORY[src]]
        result = value * factors[src] / factors[dst]
    return round(result, 6)
