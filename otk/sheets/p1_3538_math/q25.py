"""ข้อ 25 — the left circle holds 5 + 4 + 3 + shared = 20, so the shared number is 8; then 2 + ? + 7 + 8 = 20 gives ? = 3 (option 1).

Each red circle's four numbers add to `total`. The left circle shows `left`, the right circle `right` besides the unknown; both share one number. The answer is the unknown. ``check`` tries values for both blanks."""

PARAMS = {'left': [5, 4, 3], 'right': [2, 7], 'total': 20}
ANSWER = 3
VARIANTS = [{'total': 22}, {'left': [6, 4, 3]}, {'left': [1, 2, 3], 'right': [1, 2], 'total': 16}]


def solve(left=[5, 4, 3], right=[2, 7], total=20):
    shared = total - sum(left)
    return total - sum(right) - shared


def check(left=[5, 4, 3], right=[2, 7], total=20):
    for shared in range(0, 100):
        if sum(left) + shared == total:
            for x in range(0, 100):
                if sum(right) + x + shared == total:
                    return x
    return None
