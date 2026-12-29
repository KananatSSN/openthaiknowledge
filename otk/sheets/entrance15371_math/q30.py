"""ข้อ 30 — the prices of 2541 add to 2,400, so A = 600, and 481,500/500,000.

``check`` finds A by trying whole baht and buys the basket item by item."""
PARAMS = {'index': 96}
ANSWER = 96.3
VARIANTS = [{'index': 100}, {'index': 98}]


def solve(index=96):
    A = 25 * index - 400 - 450 - 950
    return 100 * (300 * 400 + 220 * 450 + 200 * A + 150 * 950) / 500000


def check(index=96):
    q, old = (300, 220, 200, 150), (400, 500, 600, 1000)
    new = next((400, 450, a, 950) for a in range(1, 2000) if (1800 + a) * 100 == index * sum(old))
    return 100 * sum(n * p for n, p in zip(q, new)) / sum(n * p for n, p in zip(q, old))
