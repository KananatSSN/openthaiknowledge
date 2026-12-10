"""ข้อ 40 — k(k + 1)(2k + 1)/6 = 33511 gives k = 46, so 1 + … + 46 = 1081.

The answer is the sum. ``check`` adds squares until the target."""

PARAMS = {'sq': 33511}
ANSWER = 1081
VARIANTS = [{'sq': 385}, {'sq': 338350}, {'sq': 14}]


def solve(sq=33511):
    k = round((3 * sq) ** (1 / 3))
    while k * (k + 1) * (2 * k + 1) // 6 > sq:
        k -= 1
    while k * (k + 1) * (2 * k + 1) // 6 < sq:
        k += 1
    assert k * (k + 1) * (2 * k + 1) // 6 == sq
    return k * (k + 1) // 2


def check(sq=33511):
    s = k = 0
    while s < sq:
        k += 1
        s += k * k
    return sum(range(k + 1))
