"""ข้อ 30 — 2545 = 5 · 509 and 2002 = 2 · 7 · 11 · 13, so n − 202 is a multiple of 55 and n leaves 202 − 165 = 37.

``check`` lists such n; r is the common remainder."""
PARAMS = {'r': 202}
ANSWER = 37
VARIANTS = [{'r': 100}]


def solve(r=202):
    return r % 55


def check(r=202):
    found = [n for n in range(r, 2545 * 2002 * 3, 2545) if n % 2002 == r]
    rests = {n % 55 for n in found}
    assert len(found) == 3 and len(rests) == 1
    return rests.pop()
