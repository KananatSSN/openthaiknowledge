"""ข้อ 2 — 41 students join something, so 11 are outside maths; 5 + 10 − 11 = 4 are in board games and athletics only.

Board games: 10 less 6 without athletics less those 4 leaves nobody in all three clubs.
``check`` tries every size of the overlaps."""

PARAMS = {'none': 9, 'b_not_t': 6}
ANSWER = 0
VARIANTS = [{'none': 8}, {'b_not_t': 5}, {'none': 7}]


def solve(none=9, b_not_t=6):
    maths, board, b_not_m, t_not_m = 30, 10, 5, 10
    only_bt = b_not_m + t_not_m - (50 - none - maths)
    return board - b_not_t - only_bt


def check(none=9, b_not_t=6):
    found = {mbt for mb in range(11) for bt in range(11) for mbt in range(11) for mt in range(21)
             if (b := 10 - mb - bt - mbt) >= 0 and (t := 20 - mt - bt - mbt) >= 0
             and (m := 30 - mb - mt - mbt) >= 0 and b + bt == 5 and t + bt == 10 and b + mb == b_not_t
             and m + b + t + mb + mt + bt + mbt + none == 50}
    size, = found
    return size
