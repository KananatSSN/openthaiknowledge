"""ข้อ 5 — b − a > 0, so ก holds; a = −3, b = 1 breaks ข and ค.

``check`` looks for counterexamples."""
PARAMS = {'low': -3}
ANSWER = 1
VARIANTS = [{'low': 1}]                         # whole numbers from 1 up: all three hold


def solve(low=-3):
    return 1 if low < 0 else 0


def check(low=-3):
    pairs = [(a, b) for a in range(low, 4) for b in range(a + 1, 5)]
    t = (all(1 / (b - a) > 0 for a, b in pairs), all(abs(a) < abs(b) for a, b in pairs), all((a * a) ** 0.5 < b * b for a, b in pairs))
    return {(True, False, False): 1, (False, True, False): 2, (False, False, True): 3, (True, False, True): 4, (False, True, True): 5}.get(t, 0)
