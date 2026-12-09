"""ข้อ 9 — on a 10 × 10 board a knight has all 8 moves only on squares at least 2 from every edge: 6 × 6 = 36.

The answer is the count. ``check`` tries each square's 8 moves.
"""

PARAMS = {"n": 10}
ANSWER = 36
VARIANTS = [{"n": 8}, {"n": 5}, {"n": 4}]
NOTE = "Read as squares from which all eight red-arrow moves stay on the board, as the transcriber did."
MOVES = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]


def solve(n=10):
    return max(n - 4, 0) ** 2


def check(n=10):
    return sum(1 for r in range(n) for c in range(n) if all(0 <= r + dr < n and 0 <= c + dc < n for dr, dc in MOVES))
