"""ข้อ 15 — Every row with an odd number of stones has one more of the same colour: 50 rows.

``check`` lays the stones; n is the 100."""
PARAMS = {'n': 100}
ANSWER = 50
VARIANTS = [{'n': 75}]


def solve(n=100):
    return (n + 1) // 2


def check(n=100):
    stones = [0, 0]
    for row in range(1, n + 1):
        for place in range(row):
            # the first stone of a row is white in the last row and changes from row to row
            stones[(n - row + place) % 2] += 1
    return abs(stones[0] - stones[1])

