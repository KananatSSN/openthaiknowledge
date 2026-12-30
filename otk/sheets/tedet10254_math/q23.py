"""ข้อ 23 — Each quarter is turned clockwise: 10 and 18.

``check`` finds the places in table A; a is table A."""
PARAMS = {'a': [[20, 8, 19, 25, 2, 7], [11, 21, 1, 30, 12, 6], [28, 17, 33, 15, 36, 29], [24, 10, 27, 22, 3, 5], [16, 23, 4, 32, 14, 35], [34, 9, 31, 13, 26, 18]]}
ANSWER = 28
VARIANTS = [{'a': [[20, 8, 19, 25, 2, 7], [11, 21, 1, 30, 12, 6], [28, 17, 33, 15, 36, 29], [24, 12, 27, 22, 3, 5], [16, 23, 4, 32, 14, 35], [34, 9, 31, 13, 26, 18]]}]


def solve(a=[[20, 8, 19, 25, 2, 7], [11, 21, 1, 30, 12, 6], [28, 17, 33, 15, 36, 29], [24, 10, 27, 22, 3, 5], [16, 23, 4, 32, 14, 35], [34, 9, 31, 13, 26, 18]]):
    def quarter(r, c):
        part = [row[c:c + 3] for row in a[r:r + 3]]
        return [list(x) for x in zip(*part[::-1])]


    assert quarter(0, 0) == [[28, 11, 20], [17, 21, 8], [33, 1, 19]]
    assert quarter(0, 3) == [[15, 30, 25], [36, 12, 2], [29, 6, 7]]
    assert [r[0] for r in quarter(3, 0)] == [34, 9, 31]
    assert [r[2] for r in quarter(3, 3)] == [22, 3, 5]
    return quarter(3, 0)[1][2] + quarter(3, 3)[2][0]


def check(a=[[20, 8, 19, 25, 2, 7], [11, 21, 1, 30, 12, 6], [28, 17, 33, 15, 36, 29], [24, 10, 27, 22, 3, 5], [16, 23, 4, 32, 14, 35], [34, 9, 31, 13, 26, 18]]):
    # row r and column c of a turned quarter come from row 2 − c and column r
    return a[3 + 2 - 2][1] + a[3 + 2 - 0][3 + 2]

