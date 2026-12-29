"""ข้อ 20 — a² = (a + 3)(a − 2) gives a = 6 and r = 2/3: 6/(1 − 2/3).

``check`` finds a among whole numbers and adds many terms."""
PARAMS = {'p': 3, 'q': 2}
ANSWER = 18
VARIANTS = [{'p': 6, 'q': 3}, {'p': 4, 'q': 3}]


def solve(p=3, q=2):
    a = p * q / (p - q)
    return a / (1 - (a - q) / a)


def check(p=3, q=2):
    a = next(a for a in range(1, 100) if a * a == (a + p) * (a - q))
    s, t = 0.0, float(a)
    for _ in range(2000):
        s, t = s + t, t * (a - q) / a
    return s
