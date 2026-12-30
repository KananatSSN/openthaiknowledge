"""ข้อ 19 — 7 matches and 4 matches.

``check`` plays the rounds; k is the round of 16 teams in the second year."""
PARAMS = {'k': 16}
ANSWER = 3
VARIANTS = [{'k': 8}]


def solve(k=16):
    rounds = (16, 8, 4)
    return (3 + 4) - (3 + rounds.index(k) + 1)


def check(k=16):
    def matches(out, third):
        played, teams = 4 - 1, 16
        while teams >= out:
            played += 1
            teams //= 2
        return played + third
    return matches(4, 1) - matches(k, 0)

