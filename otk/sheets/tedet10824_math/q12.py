"""ข้อ 12 — The turned number is 9168.

``check`` turns digit by digit; n is the 8916."""
PARAMS = {'n': 8916}
ANSWER = 252
VARIANTS = [{'n': 6891}]


def solve(n=8916):
    s = str(n)[::-1].translate(str.maketrans('69', '96'))
    return abs(int(s) - n)


def check(n=8916):
    turn = {0: 0, 1: 1, 8: 8, 6: 9, 9: 6}
    m, x = 0, n
    while x:
        m = 10 * m + turn[x % 10]
        x //= 10
    return abs(m - n)

