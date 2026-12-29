"""ข้อ 11 — p(1) = p(−1) = 0 gives a = 3 and b = −1, and p(2) = 21.

``check`` tries whole a and b and divides by long division."""
PARAMS = {'lead': 3, 'sq': 1}
ANSWER = 21
VARIANTS = [{'lead': 4}, {'sq': 2}]


def solve(lead=3, sq=1):
    a, b = lead, -sq
    t = a + b
    return lead * t ** 3 + sq * t * t - a * t + b


def check(lead=3, sq=1):
    def rest(coeffs, t):
        r = 0
        for c in coeffs:
            r = r * t + c
        return r
    (a, b), = [(a, b) for a in range(-20, 21) for b in range(-20, 21)
               if rest((lead, sq, -a, b), 1) == rest((lead, sq, -a, b), -1) == 0]
    return rest((lead, sq, -a, b), a + b)
