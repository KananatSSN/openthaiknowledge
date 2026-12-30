"""ข้อ 17 — Two rows hold 8 numbers, and 876 is 4 more than a multiple of 8.

``check`` fills the table row by row; n is the number."""
PARAMS = {'n': 876}
ANSWER = 1
VARIANTS = [{'n': 878}]


def solve(n=876):
    return {1: 2, 2: 3, 3: 4, 4: 1, 5: 2, 6: 3, 7: 4, 0: 5}[n % 8]


def check(n=876):
    x, row = 0, 0
    while True:
        row += 1
        for column in ((2, 3, 4) if row % 2 else (1, 2, 3, 4, 5)):
            x += 1
            if x == n:
                return column

