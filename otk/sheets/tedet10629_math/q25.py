"""ข้อ 25 — Ten in the ones and ten in the tens.

``check`` counts place by place; n is the last number."""
PARAMS = {'n': 100}
ANSWER = 20
VARIANTS = [{'n': 130}]


def solve(n=100):
    return sum(str(x).count('3') for x in range(1, n + 1))


def check(n=100):
    claps = 0
    for x in range(1, n + 1):
        while x:
            claps += x % 10 == 3
            x //= 10
    return claps

