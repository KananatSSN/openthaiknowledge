"""ข้อ 15 — 20 baht from a 20-baht note and 10, 5, 2, 1-baht coins: 40 ways in coins plus the note itself, 41.

The answer is the number of ways. ``solve`` uses the coin-change recurrence; ``check`` loops over the counts of each piece.
"""

PARAMS = {"amount": 20, "pieces": (20, 10, 5, 2, 1)}
ANSWER = 41
VARIANTS = [{"amount": 10}, {"amount": 15}, {"pieces": (10, 5, 1), "amount": 20}]
NOTE = "The single 20-baht note counts as one way, as the transcriber did (coins only: 40)."


def solve(amount=20, pieces=(20, 10, 5, 2, 1)):
    ways = [1] + [0] * amount
    for p in pieces:
        for v in range(p, amount + 1):
            ways[v] += ways[v - p]
    return ways[amount]


def check(amount=20, pieces=(20, 10, 5, 2, 1)):
    def count(i, left):
        if i == len(pieces) - 1:
            return 1 if left % pieces[i] == 0 else 0
        return sum(count(i + 1, left - k * pieces[i]) for k in range(left // pieces[i] + 1))
    return count(0, amount)
