"""ข้อ 13 — 3p + 2n = 44 and 2p + 4n = 48 give p = 10, n = 7 and N = 17.

``check`` tries the prices; a and b are the two sums."""
PARAMS = {'a': 44, 'b': 48}
ANSWER = 17
VARIANTS = [{'a': 31, 'b': 34}]


def solve(a=44, b=48):
    return (2 * a + b) // 8


def check(a=44, b=48):
    for p in range(1, a):
        for n in range(1, b):
            if 3 * p + 2 * n == a and 2 * p + 4 * n == b:
                return p + n

