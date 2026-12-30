"""ข้อ 7 — 1.17 kg and 3.85 kg. The answer is the option number.

``check`` goes back from the options in grams."""
PARAMS = {'o': [4920, 5020, 5120, 5200, 5300]}
ANSWER = 2
VARIANTS = [{'o': [5020, 5120, 5200, 5300, 4920]}]


def solve(o=[4920, 5020, 5120, 5200, 5300]):
    return o.index((7800 + 3900) // 10 + 3850) + 1


def check(o=[4920, 5020, 5120, 5200, 5300]):
    return next(k for k, g in enumerate(o, 1) if 10 * (g - 3850) - 7800 == 3900)

