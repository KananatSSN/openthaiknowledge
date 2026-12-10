"""ข้อ 3 — in baht, euros are twice the dollars and pounds half the euros, so 4x = 31,500, x = 7,875 baht = 225 dollars.

The answer is the dollars. ``check`` tries dollar amounts."""

from fractions import Fraction

PARAMS = {'thb': 31500, 'usd': 35, 'eur_k': 2, 'gbp_k': (1, 2)}
ANSWER = 225
VARIANTS = [{'thb': 42000}, {'usd': 25}, {'eur_k': 3, 'thb': 38500}]


def solve(thb=31500, usd=35, eur_k=2, gbp_k=(1, 2)):
    x = Fraction(thb) / (1 + eur_k + eur_k * Fraction(*gbp_k))
    v = x / usd
    return int(v) if v.denominator == 1 else float(v)


def check(thb=31500, usd=35, eur_k=2, gbp_k=(1, 2)):
    return next((d for d in range(1, 10 ** 5) if d * usd * (1 + eur_k + eur_k * gbp_k[0] / gbp_k[1]) == thb), None)
