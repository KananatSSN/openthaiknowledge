"""ข้อ 26 — The two lengths are the length and the width together.

``check`` tries sides of the square; a is AH."""
PARAMS = {'a': 8}
ANSWER = 36
VARIANTS = [{'a': 9}]


def solve(a=8):
    return 2 * (a + 10)


def check(a=8):
    rounds = set()
    for s in range(1, min(a, 10)):
        # A at 0: E at a − s, H at a, and D is 10 to the right of E
        wide = a - s + 10
        rounds.add(wide + s + wide + s)
    assert len(rounds) == 1
    return rounds.pop()

