# factory-trial

A throwaway project used to try out the setup guide of [theaiengineers/factory](https://github.com/theaiengineers/factory) on a repository that has never had a factory. The program itself is a tiny unit converter and is not meant to be used.

Run the tests: `python3 -m unittest discover -s tests`

## Use

```python
from units import temperature, length
temperature.c_to_f(20)
length.miles_to_km(5)
length.parse_length('2,5 km')  # 2500.0 (metres)
```

`parse_length` refuses a figure like `'1,000 km'` as ambiguous; write `'1000 km'` or `'1.0 km'`.

This project is also the first to have a hosted factory floor.

The factory's gates here start after a small pull request workflow (since 3 December 2026).
