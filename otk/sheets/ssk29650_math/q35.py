"""ข้อ 1.35 — the first term is 312 − 59 × 4 = 76, so the 24th is 76 + 23 × 4 = 168.

The answer is the 24th term. ``check`` steps back term by term."""

PARAMS = {'val': 312, 'pos': 60, 'step': 4, 'want': 24}
ANSWER = 168
VARIANTS = [{'want': 10}, {'step': 5}, {'val': 400, 'pos': 50}]


def solve(val=312, pos=60, step=4, want=24):
    return val - (pos - want) * step


def check(val=312, pos=60, step=4, want=24):
    x = val
    for _ in range(pos - want):
        x -= step
    return x
