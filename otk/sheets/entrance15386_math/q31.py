"""ข้อ 31 — the three unions add to 246 = 3n − (a + b + c) with a + b + c = n − 58.

``check`` tries n and takes the parts from the unions."""
PARAMS = {'u': (92, 79, 75), 'in2': (18, 6, 2), 'in3': 32}
ANSWER = 94
VARIANTS = [{'u': (90, 80, 72)}, {'in3': 30}]


def solve(u=(92, 79, 75), in2=(18, 6, 2), in3=32):
    return (sum(u) - sum(in2) - in3) / 2


def check(u=(92, 79, 75), in2=(18, 6, 2), in3=32):
    for n in range(max(u), sum(u)):
        ones = [n - v for v in u]
        if min(ones) >= 0 and sum(ones) + sum(in2) + in3 == n:
            return n
