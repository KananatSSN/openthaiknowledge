"""ข้อ 25 — nd = 6 and (2n − 1)d = 10.5 give d = 1.5, n = 4: 8 terms.

``check`` builds the sequence for each n."""
PARAMS = {'gap': 10.5}
ANSWER = 8
VARIANTS = [{'gap': 10.8}]


def solve(gap=10.5):
    return round(2 * 6 / (2 * 6 - gap))


def check(gap=10.5):
    hits = []
    for n in range(1, 100):
        d = gap / (2 * n - 1)
        a = 24 / n - (n - 1) * d
        terms = [a + k * d for k in range(2 * n)]
        if abs(sum(terms[1::2]) - 30) < 1e-9:
            hits.append(2 * n)
    assert len(hits) == 1
    return hits[0]
