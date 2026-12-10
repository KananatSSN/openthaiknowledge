"""ข้อ 22 — row r ends at r², so row 51 starts after 50² = 2,500 and its 3rd number is 2,503 (option 3).

The answer is the k-th number of row r. ``check`` writes the rows out."""

PARAMS = {'r': 51, 'k': 3}
ANSWER = 2503
VARIANTS = [{'r': 40}, {'k': 7}, {'r': 12, 'k': 20}]


def solve(r=51, k=3):
    return (r - 1) ** 2 + k


def check(r=51, k=3):
    n = 0
    for row in range(1, r + 1):
        for j in range(1, 2 * row):
            n += 1
            if row == r and j == k:
                return n
    return None
