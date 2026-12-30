"""ข้อ 19 — k(k + 1)/2 is divisible by 5 for k = 5m − 1 and 5m; the 500th is k = 1250 and the 501st k = 1254, so n = 1253 with the digit sum 11.
The printed key gives 13.

``check`` adds the numbers one by one; count is the 500."""
PARAMS = {'count': 500}
ANSWER = 11
VARIANTS = [{'count': 300}]


def solve(count=500):
    following = 5 * ((count + 2) // 2) - (1 if count % 2 == 0 else 0)
    return sum(map(int, str(following - 1)))


def check(count=500):
    t, k, seen = 0, 0, 0
    while True:
        k += 1
        t += k
        seen += t % 5 == 0
        if seen > count:
            break
    n, s = k - 1, 0
    while n:
        n, d = divmod(n, 10)
        s += d
    return s

