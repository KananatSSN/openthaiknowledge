"""ข้อ 14 — 5, 6 and 7.

``check`` tries the digits; m is the number to stay below."""
PARAMS = {'m': 7765}
ANSWER = 18
VARIANTS = [{'m': 7665}]


def solve(m=7765):
    top = 7 if m % 1000 > 731 else 6
    return sum(range(5, top + 1))


def check(m=7765):
    return sum(d for d in range(1, 10) if int(f'{d}483') > 5052 and int(f'7{d}31') < m)

