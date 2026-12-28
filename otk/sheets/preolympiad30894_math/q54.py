"""ข้อ 54 — A probability is at most 1, so (i) holds; probability 0 means impossible, not unlikely.

A die with ``faces`` faces is the test case; the answer lists the true statements. ``check`` goes
through its events."""
from fractions import Fraction

PARAMS = {'faces': 6}
ANSWER = 'i'
VARIANTS = [{'faces': 4}, {'faces': 5}, {'faces': 8}]


def solve(faces=6):
    first = Fraction(faces, faces) <= 1          # the largest event is the whole space
    second = Fraction(0, faces) > 0              # "small chance" would need a positive probability
    return ', '.join(k for k, t in (('i', first), ('ii', second)) if t)


def check(faces=6):
    events = [[f for f in range(faces) if mask >> f & 1] for mask in range(2 ** faces)]
    first = all(Fraction(len(e), faces) <= 1 for e in events)
    second = any(len(e) == 0 and any(f in e for f in range(faces)) for e in events)
    return ', '.join(k for k, t in (('i', first), ('ii', second)) if t)
