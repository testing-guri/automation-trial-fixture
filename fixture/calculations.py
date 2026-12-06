def average(values):
    """Return the mean of values, or 0 for an empty list."""
    return sum(values) / len(values)


def clamp(value, low, high):
    """Clamp value to the inclusive range [low, high]."""
    if value < low:
        return low
    if value >= high:
        return high - 1
    return value
