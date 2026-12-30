"""ข้อ 23 — 7/37 = 0.189189….

``check`` divides digit by digit; s is the sum 18."""
PARAMS = {'s': 18}
ANSWER = 7
VARIANTS = [{'s': 9}]


def solve(s=18):
    return next(n for n in range(1, 37) if sum(map(int, str(27 * n))) == s)


def check(s=18):
    for n in range(1, 37):
        seen, digits, r = [], [], n
        while r not in seen:
            seen.append(r)
            r *= 10
            digits.append(r // 37)
            r %= 37
        if r and sum(digits[seen.index(r):]) == s:
            return n
    return None

