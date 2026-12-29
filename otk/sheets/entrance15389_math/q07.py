"""ข้อ 7 — g(x) = 4(x − 1)² − 1 is 0 at ½ and 3/2.

``check`` puts f(x) into the given composition and tests quarters."""
PARAMS = {'k': 1}                               # f(x) = x − k
ANSWER = '3'
VARIANTS = [{'k': 5}, {'k': -0.5}]
_O = ((-4, -1), (-1, 0), (0, 4), (4, 6))


def solve(k=1):
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a <= k - 0.5 and k + 0.5 <= b)


def check(k=1):
    def composed(t):                            # g(f⁻¹(t))
        return 4 * t * t - 1
    zeros = [q / 4 for q in range(-80, 81) if composed(q / 4 - k) == 0]
    assert len(zeros) == 2
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if all(a <= x <= b for x in zeros))
