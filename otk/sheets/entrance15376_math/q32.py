"""ข้อ 32 — P(A − B) = 1 − 0.7 = 0.3 and P(A ∩ B) = 0.5 − 0.2 = 0.3; test the four stated values.

``check`` tries every split of ten equal outcomes into the four regions."""
PARAMS = {'said': (8, 2, 3, 3)}
ANSWER = '1'
VARIANTS = [{'said': (7, 3, 3, 3)}, {'said': (8, 2, 7, 4)}]


def _pick(only_a, both, only_b, said):
    values = (only_a + both + only_b, both, 10 - only_a, 10 - only_a - both)
    return ', '.join(str(i) for i, (v, s) in enumerate(zip(values, said), 1) if v == s) or 'ไม่มี'


def solve(said=(8, 2, 3, 3)):
    return _pick(10 - 7, 5 - 2, 2, said)


def check(said=(8, 2, 3, 3)):
    found = [(a, m, b) for a in range(11) for m in range(11 - a) for b in range(11 - a - m)
             if 10 - a == 7 and b == 2 and m + b == 5]
    assert len(found) == 1
    return _pick(*found[0], said)
