"""Length conversions."""

import re

KM_PER_MILE = 1.609344
KM_PER_NAUTICAL_MILE = 1.852


def miles_to_km(miles: float) -> float:
    return miles * KM_PER_MILE


def km_to_miles(km: float) -> float:
    return km / KM_PER_MILE


def yards_to_metres(yards: float) -> float:
    return yards * 0.9144

# A note added to try a second merge arriving while a release is being watched.


def feet_to_metres(feet: float) -> float:
    return feet * 0.3048


def feet_to_inches(feet: float) -> float:
    if isinstance(feet, str):
        raise TypeError("feet must be a number, not text")
    return feet * 12


def furlongs_to_metres(furlongs: float) -> float:
    return furlongs * 201.168


def nautical_miles_to_km(nautical_miles: float) -> float:
    return nautical_miles * KM_PER_NAUTICAL_MILE


def km_to_nautical_miles(km: float) -> float:
    return km / KM_PER_NAUTICAL_MILE


_TEXT_PATTERN = re.compile(r"(-?)(\d+(?:[.,]\d+)?)\s*([^\d\s.,-]*)")


def parse_length(text: str) -> float:
    """Return a length written as text, such as '3 km', in metres."""
    if not isinstance(text, str):
        raise TypeError("length must be text, not " + type(text).__name__)
    match = _TEXT_PATTERN.fullmatch(text.strip())
    if match is None:
        raise ValueError("cannot read a length from %r" % text)
    sign, number, unit = match.groups()
    whole, comma, fraction = number.partition(",")
    if comma and len(fraction) == 3 and int(whole) != 0:
        raise ValueError(
            "ambiguous figure %r: write %s or %s.0 instead"
            % (number, whole + fraction, whole)
        )
    value = float(number.replace(",", "."))
    if sign and value != 0:
        raise ValueError("length must not be negative: %r" % text)
    if not unit:
        raise ValueError("missing unit in %r" % text)
    unit = unit.lower()
    if unit == "km":
        return value * 1000
    if unit == "m":
        return value
    if unit == "mi":
        return miles_to_km(value) * 1000
    if unit == "ft":
        return feet_to_metres(value)
    if unit == "nmi":
        return nautical_miles_to_km(value) * 1000
    raise ValueError("unknown unit %r in %r" % (unit, text))


def inches_to_cm(inches: float) -> float:
    if isinstance(inches, str):
        raise TypeError("inches must be a number, not text")
    return inches * 2.54


def miles_to_feet(miles: float) -> float:
    if isinstance(miles, str):
        raise TypeError("miles must be a number, not text")
    return miles * 5280
