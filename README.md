# temp-converter

A simple Python utility for converting temperatures between Celsius, Fahrenheit, and Kelvin.

## Usage

```python
from converter import celsius_to_fahrenheit, fahrenheit_to_celsius

print(celsius_to_fahrenheit(100))  # 212.0
print(fahrenheit_to_celsius(32))   # 0.0
```

## Functions

- `celsius_to_fahrenheit(celsius)` — Converts Celsius to Fahrenheit
- `fahrenheit_to_celsius(fahrenheit)` — Converts Fahrenheit to Celsius
- `celsius_to_kelvin(celsius)` — Converts Celsius to Kelvin
- `kelvin_to_celsius(kelvin)` — Converts Kelvin to Celsius

## Running Tests

```bash
pytest test_converter.py
```
