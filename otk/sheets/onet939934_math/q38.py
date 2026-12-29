"""ข้อ 38 — b = 74 + 18 = 92 and (80 + a)/2 = 85 gives a = 90: 674/8 = 84.25.

``check`` tries the pairs a, b."""
PARAMS = {'median': 85}
ANSWER = 84.25
VARIANTS = [{'median': 83}]


def solve(median=85):
    a, b = 2 * median - 80, 74 + 18
    return (74 + 78 + 80 + 80 + a + 90 + 90 + b) / 8


def check(median=85):
    found = set()
    for a in range(80, 91):
        for b in range(90, 120):
            d = [74, 78, 80, 80, a, 90, 90, b]
            if d[-1] - d[0] == 18 and d[3] + d[4] == 2 * median:
                found.add(sum(d) / 8)
    assert len(found) == 1
    return found.pop()
