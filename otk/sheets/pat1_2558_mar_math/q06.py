"""ข้อ 6 — f is greatest at a = 2/3. The two terms are cos θ/((1 + cos θ)(1 + sin θ)) and its negative, so the value is 0 for any θ.

f(x) = px − qx² and the second term is taken m times (m = 1 as printed). ``check`` finds a by search and evaluates as
printed."""
import math

PARAMS = {'p': 12, 'q': 9, 'm': 1}
ANSWER = 0
VARIANTS = [{'m': 2}, {'p': 6}, {'p': 10, 'q': 8, 'm': -1}]


def solve(p, q, m):
    s = p / (2 * q)
    c = math.sqrt(1 - s * s)
    return (1 - m) * c / ((1 + c) * (1 + s))


def check(p, q, m):
    f = lambda x: p * x - q * x * x
    lo, hi = 0.0, 1.0
    for _ in range(100):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if f(a) < f(b) else (lo, b)
    t = math.asin(round(lo, 7) if abs(round(lo, 7) - p / (2 * q)) > 1e-7 else p / (2 * q))
    sec, sin, cot = 1 / math.cos(t), math.sin(t), 1 / math.tan(t)
    return cot ** 2 * (sec - 1) / (1 + sin) + m * sec ** 2 * (sin - 1) / (1 + sec)
