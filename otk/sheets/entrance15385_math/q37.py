"""ข้อ 37 — only |x| = 3 gives 4, so the set is {−3, 3}.

``check`` tests quarters."""
PARAMS = {'v': 4}
ANSWER = '3'
VARIANTS = [{'v': 7}]
_O = ((-3, 5), (-6, -1), (-5, 4), (1, 6))


def solve(v=4):
    # for |x| ≥ 2 the solutions are ±(v − 1); below 2 f(|x|) is at most 1
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a < 1 - v and v - 1 < b) or 'ไม่มี'


def check(v=4):
    def f(x):
        return 2 if x <= -1 else (x - 1) ** 2 if x < 2 else x + 1
    s = [k / 4 for k in range(-80, 81) if f(abs(k / 4)) == v]
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if s and all(a < x < b for x in s)) or 'ไม่มี'
