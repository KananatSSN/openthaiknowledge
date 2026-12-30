"""ข้อ 28 — A big picture is 50 trees and a small one 10.

``check`` tries the values of the pictures; r is the 320."""
PARAMS = {'r': 320}
ANSWER = 740
VARIANTS = [{'r': 250}]


def solve(r=320):
    # three times the second row less twice the first: 5 small pictures
    small = (3 * 130 - r) // 7
    big = (130 - 3 * small) // 2
    return 13 * big + 9 * small


def check(r=320):
    for big in range(1, 200):
        for small in range(1, 200):
            if 6 * big + 2 * small == r and 2 * big + 3 * small == 130:
                return r + 130 + big + 4 * small + 4 * big
    return None

