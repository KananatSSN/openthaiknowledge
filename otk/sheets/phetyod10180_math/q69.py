"""ข้อ 69 — A is cheaper for both but holds 160 of the 190; sending N's last 30 from B costs only 2 more each: 3000 + 60 = 3060.

``check`` tries every split; the stock of A is a parameter."""
PARAMS = {'stock': 160}
ANSWER = 3060
VARIANTS = [{'stock': 150}]


def solve(stock=160):
    return 70 * 12 + 120 * 18 + (190 - stock) * min(15 - 12, 20 - 18)


def check(stock=160):
    return min(12 * m + 18 * n + 15 * (70 - m) + 20 * (120 - n) for m in range(71) for n in range(121)
               if m + n <= stock and 190 - m - n <= 140)
