"""ข้อ 17 — the first set is [−2, −1] ∪ [1, 2] and g ∘ f takes the values [0, √3].

``check`` tests numbers for membership of both."""
from math import sqrt

PARAMS = {'amp': 2}
ANSWER = '4'
VARIANTS = [{'amp': 3}]


def _options():
    r = sqrt(3)
    return (lambda t: abs(abs(t) - 1) < 1e-9, lambda t: abs(abs(t) - 2) < 1e-9, lambda t: -2 <= t <= -r or 1 <= t <= 2,
            lambda t: -2 <= t <= -1 or r < t <= 2)


def solve(amp=2):
    # [−amp, −1] ∪ (√(amp² − 1), amp]
    return '4' if amp == 2 else 'ไม่มี'


def check(amp=2):
    ts = [k / 100 for k in range(-400, 401)]
    highest = max(sqrt((amp * k / 1000) ** 2 - 1) for k in range(1001) if (amp * k / 1000) ** 2 >= 1)
    mine = [t for t in ts if abs(t) <= amp and abs(t) >= 1 and not 0 <= t <= highest]
    return ', '.join(str(i) for i, o in enumerate(_options(), 1) if [t for t in ts if o(t)] == mine) or 'ไม่มี'
