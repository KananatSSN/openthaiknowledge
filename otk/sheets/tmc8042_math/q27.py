"""ข้อ 27 — |u| = 73, so |v| ≥ 2555/73 = 35 and the least value is 1225.

``check`` walks downhill on the plane u · v = p; p is the product 2555."""
PARAMS = {'p': 2555}
ANSWER = 1225
VARIANTS = [{'p': 1460}]


def solve(p=2555):
    return p * p / (144 + 1089 + 4096)


def check(p=2555):
    # c = (p − 12a − 33b)/64: normal equations of the sum of squares in a and b
    a = b = 0.0
    for _ in range(4000):
        c = (p - 12 * a - 33 * b) / 64
        a -= 0.5 * (a - 12 / 64 * c)
        b -= 0.5 * (b - 33 / 64 * c)
    c = (p - 12 * a - 33 * b) / 64
    return round(a * a + b * b + c * c, 6)
