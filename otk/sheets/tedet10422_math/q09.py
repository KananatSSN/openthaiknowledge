"""ข้อ 9 — 3 + 7 = 10 stickers. The answer is the option number.

``check`` takes the candles one by one; o lists the ages."""
PARAMS = {'o': [40, 37, 18, 11, 8]}
ANSWER = 2
VARIANTS = [{'o': [37, 18, 11, 8, 40]}]


def solve(o=[40, 37, 18, 11, 8]):
    n = [x // 10 + x % 10 for x in o]
    assert n.count(max(n)) == 1
    return n.index(max(n)) + 1


def check(o=[40, 37, 18, 11, 8]):
    def stickers(x):
        n = 0
        while x:
            x -= 10 if x > 9 else 1
            n += 1
        return n


    return max(range(1, 6), key=lambda k: stickers(o[k - 1]))

