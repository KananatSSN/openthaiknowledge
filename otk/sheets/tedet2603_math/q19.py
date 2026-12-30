"""ข้อ 19 — The period is 9 with 6 black stones; 41 stones are 4 periods and the places 2 to 6 of the next: 24 + 3.

``check`` writes the row of stones; a is the 200."""
PARAMS = {'a': 200}
ANSWER = 27
VARIANTS = [{'a': 190}]


def solve(a=200):
    def black(n):
        return n // 9 * 6 + (0, 1, 2, 3, 3, 3, 4, 5, 6)[n % 9]
    return black(240) - black(a - 1)


def check(a=200):
    row = '***oo***o' * 30
    return row[a - 1:240].count('*')

