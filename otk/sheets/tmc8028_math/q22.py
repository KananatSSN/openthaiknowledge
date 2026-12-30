"""ข้อ 22 — 2025 = 5 · 5 · 9 · 9 needs four digits, so N = 5599: 5 < 9 and the digit sum is 28. All three are right.

The answer is the option letter; ``check`` goes up from 1; total is the 28."""
PARAMS = {'total': 28}
ANSWER = 'E'
VARIANTS = [{'total': 27}]


def letter(n, total):
    s = str(n)
    good = (len(s) == 4, int(s[-3]) < int(s[-2]), sum(map(int, s)) == total)
    return {(True, True, False): 'A', (True, False, True): 'B', (False, True, True): 'C', (True, True, True): 'E'}.get(good, 'D')


def solve(total=28):
    rest, digits = 2025, []
    for d in range(9, 1, -1):
        while rest % d == 0:
            digits.append(d)
            rest //= d
    return letter(int(''.join(map(str, sorted(digits)))), total)


def check(total=28):
    n = 1
    while True:
        v = 1
        for d in str(n):
            v *= int(d)
        if v == 2025:
            return letter(n, total)
        n += 1

