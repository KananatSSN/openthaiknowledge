"""ข้อ 12 — for |x| ≤ 100 the expression is |2x|, for |x| > 100 it is 200: so |x| < 50, the 99 integers −49 … 49.

||a + x| − |a − x|| < c. ``check`` tests every integer in a wide window."""

PARAMS = {'a': 100, 'c': 100}
ANSWER = 99
VARIANTS = [{'c': 101}, {'a': 30, 'c': 50}, {'a': 7, 'c': 10}]


def solve(a=100, c=100):
    if 2 * a < c:
        return None                # every |x| > a works too: infinitely many
    # |2x| < c with |x| ≤ a
    m = (c - 1) // 2 if c % 2 else c // 2 - 1
    m = min(m, a)
    return 2 * m + 1


def check(a=100, c=100):
    R = 4 * (a + c) + 10
    xs = [x for x in range(-R, R + 1) if abs(abs(a + x) - abs(a - x)) < c]
    if xs and (xs[0] == -R or xs[-1] == R):
        return None
    return len(xs)
