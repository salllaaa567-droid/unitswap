# unitswap

A tiny, dependency-free unit converter for homework and labs.

## Install

```bash
pip install unitswap-CHANGE-ME
```

## Usage

```python
from unitswap import convert, supported_units

convert(5, "km", "mi")      # 3.106856
convert(100, "C", "F")      # 212.0
convert(2, "kg", "lb")      # 4.409245
convert(1, "GiB", "MB")     # 1073.741824
convert(90, "min", "h")     # 1.5

supported_units()           # all categories and units
```

Supported categories: length, mass, time, data size, temperature.
Unit names are case-insensitive. Converting between different categories (e.g. `kg` to `m`) raises `ValueError`.

## Development

```bash
pip install -e . pytest
pytest
```

## License

MIT
