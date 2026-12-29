"""ข้อ 29 — 40 − 27 − 21 + 10 = 2 members of A lie outside B and C.

``check`` fills the four parts of A."""

PARAMS = {'a': 40, 'ab': 27, 'ac': 21, 'abc': 10}
ANSWER = 2
VARIANTS = [{'a': 50}, {'ab': 20}, {'ac': 15, 'abc': 8}]


def solve(a=40, ab=27, ac=21, abc=10):
    return a - ab - ac + abc


def check(a=40, ab=27, ac=21, abc=10):
    members = set(range(a))
    B = set(range(ab))
    C = set(range(ab - abc, ab - abc + ac))
    assert len(B & C) == abc and C <= members
    return len(members - (B | C))
