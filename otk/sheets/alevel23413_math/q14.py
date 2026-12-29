"""ข้อ 14 — The first 20 payments of 6,000 grow for 40 to 21 years and the next 20 of 10,000 for 20 to 1 years: option 1.

"Raised to 10,000" means 10,000 in place of 6,000. ``check`` runs the account year by year."""

PARAMS = {'low': 6000, 'high': 10000, 'rate': 24, 'half': 20}
ANSWER = 6000 * sum(1.24 ** k for k in range(21, 41)) + 10000 * sum(1.24 ** k for k in range(1, 21))
VARIANTS = [{'high': 8000}, {'rate': 5}, {'half': 10}]


def solve(low=6000, high=10000, rate=24, half=20):
    q = 1 + rate / 100
    return low * sum(q ** k for k in range(half + 1, 2 * half + 1)) + high * sum(q ** k for k in range(1, half + 1))


def check(low=6000, high=10000, rate=24, half=20):
    money = 0.0
    for year in range(1, 2 * half + 1):
        money += low if year <= half else high
        money *= 1 + rate / 100
    return money
