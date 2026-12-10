"""ข้อ 2.7 — PR = 9 with different counting numbers: P = 1, R = 9 (P = 9, R = 1 makes Q negative); Q = R − P + 7 = 15, and
1 + 225 − 81 = 145.

The answer is P + Q² − R². ``check`` tries every triple."""

PARAMS = {'pr': 9, 'g': 7}
ANSWER = 145
VARIANTS = [{'pr': 15}, {'g': 5}, {'pr': 21, 'g': 3}]


def solve(pr=9, g=7):
    out = set()
    for P in range(1, pr + 1):
        if pr % P == 0:
            R = pr // P
            Q = R - P + g
            if Q > 0 and len({P, Q, R}) == 3:
                out.add(P + Q * Q - R * R)
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(pr=9, g=7):
    out = set()
    for P in range(1, 100):
        for Q in range(1, 200):
            for R in range(1, 100):
                if len({P, Q, R}) == 3 and R - P - Q == -g and P * R == pr and P + Q - R == g:
                    out.add(P + Q * Q - R * R)
    return out.pop() if len(out) == 1 else tuple(sorted(out))
