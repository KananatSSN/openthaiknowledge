"""ข้อ 1 — n(P(A)) = 2ⁿ ends in 8, 6, 2, 4 in turn from n = 19: 8 + 6 + 2 + 4 = 20.

``check`` works the powers out."""
PARAMS = {'top': 25}
ANSWER = 20
VARIANTS = [{'top': 20}]


def solve(top=25):
    return sum({(6, 2, 4, 8)[n % 4] for n in range(19, top + 1)})


def check(top=25):
    seen = []
    for n in range(19, top + 1):
        d = int(str(2 ** n)[-1])
        if d not in seen:
            seen.append(d)
    return sum(seen)
