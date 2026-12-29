"""ข้อ 14 — The deposit of month n is 3000(1.05)ⁿ⁻¹ and earns 0.25% for 12 − n months, which is option 1.

The answer is the balance in baht. ``solve`` sums the geometric series; ``check`` runs the account."""

PARAMS = {'first': 3000, 'grow': 5, 'rate': 3, 'months': 12}
ANSWER = sum(3000 * 1.05 ** (n - 1) * 1.0025 ** (12 - n) for n in range(1, 13))
VARIANTS = [{'rate': 6}, {'months': 24}, {'first': 1000, 'grow': 2}]


def solve(first=3000, grow=5, rate=3, months=12):
    g, i = 1 + grow / 100, 1 + rate / 1200
    return first * (g ** months - i ** months) / (g - i)


def check(first=3000, grow=5, rate=3, months=12):
    balance, deposit = 0.0, float(first)
    for _ in range(months):
        balance += balance * rate / 1200 + deposit
        deposit += deposit * grow / 100
    return balance
