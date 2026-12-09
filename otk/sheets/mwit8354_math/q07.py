"""ข้อ 8 — daily sales 75, 80, 100, 75, 95 pieces at 60 baht: 25,500 baht, a mean of 5,100 above 5,000, so the bonus is 10%: 2,550 baht.

The answer is the bonus. ``check`` adds the takings day by day.
"""

PARAMS = {"sales": (75, 80, 100, 75, 95), "price": 60, "bar": 5000, "pct": 10}
ANSWER = 2550.0
VARIANTS = [{"price": 50}, {"sales": (75, 80, 100, 75, 70)}, {"pct": 5, "bar": 4000}]
TOL = 1e-9


def solve(sales=(75, 80, 100, 75, 95), price=60, bar=5000, pct=10):
    total = sum(sales) * price
    return total * pct / 100 if total / len(sales) > bar else 0.0


def check(sales=(75, 80, 100, 75, 95), price=60, bar=5000, pct=10):
    takings = [s * price for s in sales]
    over = sum(takings) > bar * len(takings)
    return float(sum(t * pct for t in takings) / 100) if over else 0.0
