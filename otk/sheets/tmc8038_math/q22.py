"""ข้อ 22 — Anek has 1.8 times Boribun's money, so the share is 1/1.8 ≈ 55.6%.

``check`` uses an amount of money; more is the 80%."""
PARAMS = {'more': 80}
ANSWER = 55.5556
TOL = 0.001
VARIANTS = [{'more': 25}]


def solve(more=80):
    return 100 / (1 + more / 100)


def check(more=80):
    anek = 1000.0
    boribun = anek * 100 / (100 + more)
    return boribun / anek * 100

