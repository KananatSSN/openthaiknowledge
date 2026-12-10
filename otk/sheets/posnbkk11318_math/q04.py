"""ข้อ 4 — t = √(x − 7) and u = √(t² − at + 10) turn the equation into u² + 2u − 3 = 0, so u = 1 and t² − at + 9 = 0; two distinct roots
t ≥ 0 need a² > 36: the least a is 7.

The answer is the least a for x + 2√(x + c − a√(x − s)) − a√(x − s) = 0. ``check`` counts real roots by scanning t."""

PARAMS = {'s': 7, 'c': 3}
ANSWER = 7
VARIANTS = [{'s': 14}, {'c': 8}, {'s': 2}]


def solve(s=7, c=3):
    import math
    u = -1 + math.sqrt(1 + c)
    P = s + c - u * u
    a = 1
    while not (a * a > 4 * P + 1e-12):
        a += 1
    return a


def check(s=7, c=3):
    import math
    def roots(a):
        n = 0
        prev = None
        T = [i * 0.001 for i in range(0, 60001)]
        for t in T:
            arg = t * t - a * t + s + c
            if arg < 0:
                prev = None
                continue
            g = t * t + s - a * t + 2 * math.sqrt(arg)
            if g == 0 or (prev is not None and prev * g < 0):
                n += 1
            prev = g
        return n
    a = 1
    while roots(a) != 2:
        a += 1
        assert a < 40
    return a
