"""ข้อ 22 — a 9-column table (row r, column c holds 9(r − 1) + c); a V from a goes down-right twice and up-right twice: a, a + 10, a + 20,
a + 12, a + 4, sum 5a + 46 = 421, a = 75 (row 9, column 3, so the V fits), largest a + 20 = 95.

The answer is the largest entry. ``check`` slides the V over the table.
"""

PARAMS = {"S": 421, "cols": 9}
ANSWER = 95
VARIANTS = [{"S": 51}, {"S": 1001}, {"S": 96}]
NOTE = "The 9 columns follow from the row starts 1, 10, 19; the page does not print the column count."


def solve(S=421, cols=9):
    if (S - 2 * (cols + 1) - (2 * cols + 2) - (cols + 3) - 4) % 5:
        return None
    a = (S - (cols + 1) - (2 * cols + 2) - (cols + 3) - 4) // 5
    c = (a - 1) % cols + 1
    return a + 2 * cols + 2 if c + 4 <= cols and a >= 1 else None


def check(S=421, cols=9):
    def v(r, c):
        return cols * (r - 1) + c
    for r in range(1, S):
        for c in range(1, cols - 3):
            vals = [v(r, c), v(r + 1, c + 1), v(r + 2, c + 2), v(r + 1, c + 3), v(r, c + 4)]
            if sum(vals) == S:
                return max(vals)
    return None
