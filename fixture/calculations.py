def clamp(value, lower, upper):
    """Clamp value to its inclusive bounds."""
    if lower > upper:
        raise ValueError("lower must not exceed upper")
    return max(lower, min(value, upper))


def average(values):
    """Return the arithmetic mean, or zero for an empty sequence."""
    if len(values) == 0:
        return 0
    return sum(values) / len(values)


# production-live-steer-117008-233921
