"""ข้อ 28 — with x extra people the takings are (50 + x)(r − 2x), greatest at x = 40, so r = 260 and 100 people pay 160 each.

``check`` tries whole rates until 90 people give the best total."""
PARAMS = {'best': 90, 'ask': 100}
ANSWER = 16000
VARIANTS = [{'best': 80}, {'ask': 70}]


def solve(best=90, ask=100):
    r = 2 * (best - 50) + 2 * best
    return ask * (r - 2 * (ask - 50))


def check(best=90, ask=100):
    def total(r, n):
        return n * (r - 2 * (n - 50))
    # the parabola through the takings is symmetric about the best number
    r = next(r for r in range(1, 2000) if total(r, best - 1) == total(r, best + 1) < total(r, best))
    return total(r, ask)
