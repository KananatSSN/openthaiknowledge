"""ข้อ 14 — Even numbers cover 9 of the 16 half sectors, odd ones 7. The answer is the option number.

``check`` adds the angles; first is the number in the first sector."""
PARAMS = {'first': 2}
ANSWER = 2
VARIANTS = [{'first': 1}]


def solve(first=2):
    even = 7 + 2 * (first % 2 == 0)
    return 2 if even > 16 - even else None


def check(first=2):
    wheel = [(first, 45), (4, 22.5), (1, 22.5), (2, 45), (1, 45), (4, 45), (2, 45), (3, 45), (1, 45)]
    angle = {k: sum(a for n, a in wheel if n == k) for k in (1, 2, 3, 4)}
    assert sum(angle.values()) == 360
    ok = (angle[3] == 0, angle[2] + angle[4] > angle[1] + angle[3], len(set(angle.values())) == 1, angle[2] == 360)
    return next((k for k, w in enumerate(ok, 1) if w), None)

