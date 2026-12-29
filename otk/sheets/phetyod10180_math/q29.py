"""ข้อ 29 — At a = 2b the value is 6b³ = 3/4; at a = −2b it is −6b³ = −3/4.

``check`` finds b and divides by a + 2b; the first remainder is r."""
PARAMS = {'r': 0.75}
ANSWER = -0.75
VARIANTS = [{'r': 6}]


def solve(r=0.75):
    return -r


def check(r=0.75):
    b = (r / 6) ** (1 / 3)
    # synthetic division of a³ − b²a by a − c
    def remainder(c):
        value = 0
        for k in (1, 0, -b * b, 0):
            value = value * c + k
        return value
    assert abs(remainder(2 * b) - r) < 1e-9
    return remainder(-2 * b)
