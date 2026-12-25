"""ข้อ 50 — 6 + b + 9 is a multiple of 9 for b = 3, and 639 − 454 = 185, a = 8: 11.

454 is ``diff``. ``check`` tries the digits."""
PARAMS = {'diff': 454}
ANSWER = 11
VARIANTS = [{'diff': 464}, {'diff': 494}, {'diff': 504}]


def solve(diff):
    b = -15 % 9
    a = (609 + 10 * b - diff - 105) // 10
    return a + b


def check(diff):
    out = [a + b for a in range(10) for b in range(10) if int(f'6{b}9') - int(f'1{a}5') == diff and int(f'6{b}9') % 9 == 0]
    return out[0] if len(out) == 1 else None
