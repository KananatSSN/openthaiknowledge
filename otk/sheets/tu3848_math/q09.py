"""ข้อ 9 — P(1) = 0 makes P(x) = (x − 1)(ax + e): 5(6a + e) lies in (40, 50) so 6a + e = 9, and 8(9a + e) in (160, 170) so 9a + e
= 21; a = 4, e = −15 and P(13) = 12 × 37 = 444.

The answer is P(13). ``check`` tries every integer a and b."""

PARAMS = {'r6': (40, 50), 'r9': (160, 170), 'at': 13}
ANSWER = 444
VARIANTS = [{'r6': (30, 40), 'r9': (100, 110)}, {'r6': (50, 60), 'r9': (200, 210)}, {'at': 10}]


def solve(r6=(40, 50), r9=(160, 170), at=13):
    ms = [m for m in range(-1000, 1000) if r6[0] < 5 * m < r6[1]]
    ns = [n for n in range(-1000, 1000) if r9[0] < 8 * n < r9[1]]
    hits = [((n - m) // 3, m - 6 * (n - m) // 3) for m in ms for n in ns if (n - m) % 3 == 0]
    assert len(hits) == 1
    a, e = hits[0]
    return (at - 1) * (a * at + e)


def check(r6=(40, 50), r9=(160, 170), at=13):
    hits = set()
    for a in range(-60, 61):
        for b in range(-400, 401):
            c = -a - b
            P = lambda x: a * x * x + b * x + c
            if r6[0] < P(6) < r6[1] and r9[0] < P(9) < r9[1]:
                hits.add(P(at))
    assert len(hits) == 1
    return hits.pop()
