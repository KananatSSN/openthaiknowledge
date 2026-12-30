"""ข้อ 25 — The 154th number written is 4.

``check`` writes the numbers round and round; k is the place."""
PARAMS = {'k': 20}
ANSWER = 4
VARIANTS = [{'k': 19}]


def solve(k=20):
    return (2 + 8 * (k - 1) - 1) % 15 + 1


def check(k=20):
    number, seen, sector = 0, [], 0
    while len(seen) < k:
        number = number + 1 if number < 15 else 1
        if sector % 8 == 1:
            seen.append(number)
        sector += 1
    return seen[-1]

