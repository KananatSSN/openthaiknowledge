"""ข้อ 11 — All but the yin-yang sign and the N.

``check`` folds small pictures of the signs; s lists the signs."""
PARAMS = {'s': ('3', 'yin', '8', 'ring', 'N', 'A', 'butterfly', 'O')}
ANSWER = 6
VARIANTS = [{'s': ('3', 'yin', 'N', 'A', 'butterfly', 'O')}]


def solve(s=('3', 'yin', '8', 'ring', 'N', 'A', 'butterfly', 'O')):
    axes = {'3': 1, 'yin': 0, '8': 2, 'ring': 1, 'N': 0, 'A': 1, 'butterfly': 1, 'O': 2}
    return sum(axes[x] > 0 for x in s)


def check(s=('3', 'yin', '8', 'ring', 'N', 'A', 'butterfly', 'O')):
    picture = {'3': '111 001 111 001 111', 'yin': '01110 11101 11001 10001 01110', '8': '111 101 111 101 111', 'ring': '01110 10001 10001 01010 11011',
               'N': '1001 1101 1011 1001', 'A': '010 101 111 101 101', 'butterfly': '10001 11011 01110 11011', 'O': '111 101 101 111'}
    count = 0
    for x in s:
        rows = picture[x].split()
        count += rows == rows[::-1] or rows == [r[::-1] for r in rows]
    return count

