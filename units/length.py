"""Length conversions."""

KM_PER_MILE = 1.609344


def miles_to_km(miles: float) -> float:
    return miles * KM_PER_MILE


def km_to_miles(km: float) -> float:
    return km / KM_PER_MILE


def yards_to_metres(yards: float) -> float:
    return yards * 0.9144

# A note added to try a second merge arriving while a release is being watched.


def feet_to_metres(feet: float) -> float:
    return feet * 0.3048


def miles_to_feet(miles: float) -> float:
    return miles * 5820
