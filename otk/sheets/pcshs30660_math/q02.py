"""ข้อ 1.2 — 1/21 = 0.047619 047619 …, period 6; 2016 is a multiple of 6, so the digit is 9.

The answer is the digit. ``solve`` uses the period; ``check`` runs long division."""

PARAMS = {'d': 21, 'pos': 2016}
ANSWER = 9
VARIANTS = [{'pos': 2017}, {'d': 7}, {'d': 13, 'pos': 100}]


def solve(d=21, pos=2016):
    r, digits, seen = 1, [], {}
    while r not in seen:
        seen[r] = len(digits)
        r *= 10
        digits.append(r // d)
        r %= d
    start = seen[r]
    if pos <= start:
        return digits[pos - 1]
    per = digits[start:]
    return per[(pos - start - 1) % len(per)]


def check(d=21, pos=2016):
    r = 1
    for _ in range(pos):
        r *= 10
        dig = r // d
        r %= d
    return dig
