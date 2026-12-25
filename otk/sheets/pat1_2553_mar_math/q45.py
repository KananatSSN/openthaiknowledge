"""ข้อ 45 — the weekdays of 1, 2 and 3 August come five times, so they are neither Monday nor Friday: Tuesday, Wednesday, Thursday. The 20th is 19 days
after a Tuesday, a Sunday (7).

``day`` is the 20; Monday is 1. ``check`` counts the weekdays of the whole month."""
PARAMS = {'day': 20}
ANSWER = 7
VARIANTS = [{'day': 1}, {'day': 31}, {'day': 15}]


def solve(day):
    return (2 + day - 2) % 7 + 1


def check(day):
    out = []
    for first in range(1, 8):
        names = [(first + k - 1) % 7 + 1 for k in range(31)]
        if names.count(1) == names.count(5) == 4:
            out.append(names[day - 1])
    return out[0] if len(out) == 1 else None
