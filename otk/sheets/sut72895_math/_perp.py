"""Options of ข้อ 21–22 and the perpendicular test."""

OPTIONS = {1: (10.0, -5.0, -10.0), 2: (0.0, 1.0, 3.0), 3: (1.0, 2.0, 0.0), 4: (1.0, 3.0, -1.0), 5: (2.0, 1.0, -2.0)}


def perpendicular(direction):
    return tuple(k for k, w in OPTIONS.items() if sum(a * b for a, b in zip(w, direction)) == 0)


def perpendicular_numeric(point, direction):
    """Points of the line at t = 0 and t = 1; an option is perpendicular if moving along it keeps the distance
    to the second point equal to its distance to the first."""
    p0 = point
    p1 = tuple(a + b for a, b in zip(point, direction))
    out = []
    for k, w in OPTIONS.items():
        q = tuple(a + b for a, b in zip(p0, w))
        d0 = sum((a - b) ** 2 for a, b in zip(q, p0)) + sum((a - b) ** 2 for a, b in zip(p1, p0))
        if abs(sum((a - b) ** 2 for a, b in zip(q, p1)) - d0) < 1e-9:
            out.append(k)
    return tuple(out)
