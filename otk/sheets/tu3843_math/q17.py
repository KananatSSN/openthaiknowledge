"""ข้อ 17 — 3 rai 80 square wa is 1280 square wa = 5120 m²; the 35% garden (1792 m²) grows by 25% to 2240 m², needing 2240 × 2/5 = 896 L.

The answer is the litres. ``check`` converts through square wa step by step."""

from fractions import Fraction

PARAMS = {'rai': 3, 'wa': 80, 'pct': 35, 'grow': 25, 'rate': (2, 5)}
ANSWER = 896
VARIANTS = [{'grow': 50}, {'pct': 25}, {'rai': 2, 'wa': 0}]


def solve(rai=3, wa=80, pct=35, grow=25, rate=(2, 5)):
    m2 = (rai * 400 + wa) * 4
    v = Fraction(m2 * pct * (100 + grow), 100 * 100) * Fraction(*rate)
    return int(v) if v.denominator == 1 else float(v)


def check(rai=3, wa=80, pct=35, grow=25, rate=(2, 5)):
    wa_total = rai * 4 * 100 + wa
    m2 = wa_total * 4.0
    garden = m2 * pct / 100
    garden += garden * grow / 100
    v = garden / rate[1] * rate[0]
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
