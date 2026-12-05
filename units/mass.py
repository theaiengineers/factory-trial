"""Mass conversions: stones and kilograms."""

KG_PER_STONE = 6.35029318  # 14 pounds


def stones_to_kg(stones: float) -> float:  # 1 stone is about 6.35 kg
    """Stones to kilograms."""
    return stones * KG_PER_STONE


def kg_to_stones(kg: float) -> float:  # the inverse of stones_to_kg
    """Kilograms to stones."""
    return kg / KG_PER_STONE
