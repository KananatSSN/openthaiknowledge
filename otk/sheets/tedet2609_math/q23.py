"""ข้อ 23 — The second and fourth coin turn over: H, T, T, T, T.

``check`` turns the coins one flip at a time; f lists the flips."""
PARAMS = {'f': (8, 3, 6, 7, 10)}
ANSWER = 4
VARIANTS = [{'f': (8, 4, 6, 7, 10)}]


def solve(f=(8, 3, 6, 7, 10)):
    return sum((side == 'T') ^ (n % 2 == 1) for side, n in zip('HHTHT', f))


def check(f=(8, 3, 6, 7, 10)):
    coins = list('HHTHT')
    for k, n in enumerate(f):
        for _ in range(n):
            coins[k] = 'T' if coins[k] == 'H' else 'H'
    return coins.count('T')

