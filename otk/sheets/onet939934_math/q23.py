"""ข้อ 23 — Each year leaves 85% of the value: (0.85)ᵗA.

``check`` takes 15% off year by year."""
PARAMS = {'loss': 15}
ANSWER = 4
VARIANTS = [{'loss': 85}]                       # 0.15ᵗA
OPTIONS = ((0.15, -1), (0.15, 0), (0.85, -1), (0.85, 0), (0.85, 1))


def solve(loss=15):
    return OPTIONS.index(((100 - loss) / 100, 0)) + 1


def check(loss=15):
    v, ok = 1.0, {1, 2, 3, 4, 5}
    for t in range(1, 6):
        v -= v * loss / 100
        ok = {i for i in ok if abs(OPTIONS[i - 1][0] ** (t + OPTIONS[i - 1][1]) - v) < 1e-9}
    return ok.pop()
