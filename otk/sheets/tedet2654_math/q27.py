"""ข้อ 27 — (41 + 49 − 22) ÷ 2.

``check`` tries the places of B and C; c is the 22."""
PARAMS = {'c': 22}
ANSWER = 34
VARIANTS = [{'c': 24}]


def solve(c=22):
    return (41 + 49 - c) // 2


def check(c=22):
    found = set()
    for x in range(42):
        y = 41 - x                     # B: x to the right, y down
        for right in range(x + 1, 50):
            down = 49 - right
            if down < y and right - x + y - down == c:
                found.add(x + down)
    return found.pop() if len(found) == 1 else None

