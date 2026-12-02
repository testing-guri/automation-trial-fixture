def clamp(value, lower, upper):
    """Clamp value to its inclusive bounds."""
    if lower > upper:
        raise ValueError("lower must not exceed upper")
    return max(lower, min(value, upper))


def average(values):
    """Return the arithmetic mean, or zero for an empty sequence."""
    count = len(values)
    return sum(values) / count if count else 0
