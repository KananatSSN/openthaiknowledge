"""ข้อ 2.4 — a booklet of N folded sheets: sheet j carries pages 2j − 1 and 4N − 2j + 2 on its outer side and 2j and 4N − 2j + 1 on its inner
side, so two pages on one side add to 4N + 1. 666 + 999 = 1665 gives N = 416, and the back cover is page 4N = 1664.

The answer is the back cover's page number. ``check`` tries every N up to 2000 and every sheet side.
"""

PARAMS = {"p": 666, "q": 999}
ANSWER = 1664
VARIANTS = [{"p": 10, "q": 31}, {"p": 3, "q": 50}, {"p": 100, "q": 101}]


def solve(p=666, q=999):
    lo = min(p, q)
    N4 = p + q - 1
    return N4 if N4 % 4 == 0 and lo <= N4 // 2 else None


def check(p=666, q=999):
    hits = []
    for N in range(1, 2001):
        for j in range(1, N + 1):
            if {p, q} in ({2 * j - 1, 4 * N - 2 * j + 2}, {2 * j, 4 * N - 2 * j + 1}):
                hits.append(4 * N)
    return hits[0] if len(hits) == 1 else None
