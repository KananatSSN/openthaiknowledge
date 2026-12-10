"""ข้อ 1.2 — 1, 5/2, 4, 11/2, … is arithmetic with d = 3/2 (the printed fifth term 6 breaks the pattern, which needs 7):
aₙ = 1 + (3/2)(n − 1) = 100 gives n = 67.

The answer is n. ``check`` walks the sequence until it reaches the target.
"""

PARAMS = {"target": 100.0}
ANSWER = 67
VARIANTS = [{"target": 7.0}, {"target": 31.0}, {"target": 1.0}]
NOTE = "The printed fifth term 6 breaks the arithmetic pattern 1, 5/2, 4, 11/2 (which needs 7), and the transcriber left the item blank; read with d = 3/2."


def solve(target=100.0):
    return round((target - 1) / 1.5) + 1


def check(target=100.0):
    n, a = 1, 1.0
    while a < target - 1e-9:
        n, a = n + 1, a + 1.5
    return n
