"""ข้อ 19 — None of the numbers is divisible by 5, so they are 10k ± 1 and 10k ± 3 and N = (100k² − 1)(100k² − 9) ends in 09.

``check`` multiplies many groups; unit is the 9."""
PARAMS = {'unit': 9}
ANSWER = (0,)
VARIANTS = [{'unit': 5}]


def solve(unit=9):
    # n, n + 2, n + 4, n + 6 modulo 100
    ends = {n * (n + 2) * (n + 4) * (n + 6) % 100 for n in range(1, 100, 2)}
    return tuple(sorted({e // 10 for e in ends if e % 10 == unit}))


def check(unit=9):
    tens = set()
    for n in range(1, 2001, 2):
        v = 1
        for k in range(4):
            v *= n + 2 * k
        if str(v)[-1] == str(unit):
            tens.add(int(str(v)[-2]))
    return tuple(sorted(tens))

