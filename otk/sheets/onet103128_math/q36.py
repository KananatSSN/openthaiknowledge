"""ข้อ 36 — Frequencies 10, 16, 4 at the midpoints 39.5, 59.5, 79.5 give 1665/30 = 55.5 kg.

``check`` counts steps of 20 from the middle class."""
PARAMS = {'running': (10, 26, 30), 'lows': (30, 50, 70), 'width': 20}
ANSWER = 55.5
VARIANTS = [{'running': (10, 20, 30)}, {'running': (5, 25, 40)}]


def solve(running=(10, 26, 30), lows=(30, 50, 70), width=20):
    freq = [b - a for a, b in zip((0, *running), running)]
    return sum(f * (low + (width - 1) / 2) for f, low in zip(freq, lows)) / running[-1]


def check(running=(10, 26, 30), lows=(30, 50, 70), width=20):
    first, middle, total = running
    steps = (total - middle) - first      # +1 for each in the last class, −1 for each in the first
    return lows[1] + (width - 1) / 2 + width * steps / total
