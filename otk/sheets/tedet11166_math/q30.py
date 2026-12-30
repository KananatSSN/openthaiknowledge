"""ข้อ 30 — The piece covers 27, 28, 29 and 36.

``check`` tries all places in the table; s is the sum."""
PARAMS = {'s': 120}
ANSWER = 36
VARIANTS = [{'s': 121}]


def solve(s=120):
    found = set()
    for c in range(1, 101):
        side = [c + 8, c - 8] + [c - 1] * (c % 8 != 1) + [c + 1] * (c % 8 != 0)
        side = [x for x in side if 1 <= x <= 100]
        for p in side:
            # the middle, its two neighbours across from each other, and the patterned square p
            pair = (c - 1, c + 1) if abs(p - c) == 8 else (c - 8, c + 8)
            if all(x in side for x in pair) and c + p + sum(pair) == s:
                found.add(p)
    assert len(found) == 1
    return found.pop()


def check(s=120):
    # the sum is 4 c plus −8, −1, 1 or 8
    fits = []
    for step in (-8, -1, 1, 8):
        c, rest = divmod(s - step, 4)
        row, column = divmod(c - 1, 8)
        if rest == 0 and (0 < column < 7 if abs(step) == 8 else 0 < row < 11) and 1 <= c + step <= 100:
            fits.append(c + step)
    return fits[0] if len(fits) == 1 else None
