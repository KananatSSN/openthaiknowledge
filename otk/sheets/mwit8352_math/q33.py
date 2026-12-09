"""ข้อ 3.1.1 (รอบ 2) — the pots run 1, 2, 4, 8 up column 1, then 3, 6, 12 and 5, 10, 20: row n, column m holds (2m − 1)·2ⁿ⁻¹, every
positive integer once. Recorded at row 3, column 2 (12).

The answer is the pot number at (n, m). ``solve`` uses the formula; ``check`` places 1, 2, 3, … by splitting each into its power of 2
(row) and odd part (column).
"""

PARAMS = {"n": 3, "m": 2}
ANSWER = 12
VARIANTS = [{"n": 1, "m": 1}, {"n": 4, "m": 1}, {"n": 5, "m": 7}]
NOTE = "The item asks for the formula (2m − 1)·2ⁿ⁻¹; recorded at one cell, read from the drawn part of the figure."


def solve(n=3, m=2):
    return (2 * m - 1) * 2 ** (n - 1)


def check(n=3, m=2):
    k = 0
    while True:
        k += 1
        row, odd = 1, k
        while odd % 2 == 0:
            odd //= 2
            row += 1
        if row == n and (odd + 1) // 2 == m:
            return k
