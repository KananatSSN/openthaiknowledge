"""ข้อ 1 — the largest three-digit palindrome divisible by 4 and 3 is 888; its digits add to 24.

The answer is the digit sum. ``solve`` runs down the palindromes aba; ``check`` runs down every number."""

PARAMS = {'divs': (4, 3), 'digits': 3}
ANSWER = 24
VARIANTS = [{'divs': (4, 7)}, {'divs': (5, 3)}, {'digits': 5}]


def solve(divs=(4, 3), digits=3):
    import math
    L = math.lcm(*divs)
    half = (digits + 1) // 2
    for h in range(10 ** half - 1, 10 ** (half - 1) - 1, -1):
        s = str(h)
        p = int(s + s[:digits // 2][::-1])
        if p % L == 0:
            return sum(int(c) for c in str(p))
    return None


def check(divs=(4, 3), digits=3):
    for n in range(10 ** digits - 1, 10 ** (digits - 1) - 1, -1):
        if str(n) == str(n)[::-1] and all(n % d == 0 for d in divs):
            return sum(int(c) for c in str(n))
    return None
