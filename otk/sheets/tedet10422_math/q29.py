"""ข้อ 29 — The pages are 1, 8, 7, 2, 3, 6, 5, 4.

``check`` works with the order of the four layers; f lists the front and b the back of the sheet."""
PARAMS = {'f': (4, 1, 3, 2), 'b': (5, 8, 6, 7)}
ANSWER = 236
VARIANTS = [{'f': (3, 1, 4, 2), 'b': (6, 8, 5, 7)}]


def solve(f=(4, 1, 3, 2), b=(5, 8, 6, 7)):
    # the right half, from the front: upper layer, then the lower one folded behind; the left half is folded behind it
    book = [f[1], b[1], b[3], f[3], f[2], b[2], b[0], f[0]]
    assert book[0] == 1
    egg, larva, *pupa = book[1:6]
    return int(''.join(map(str, pupa)))


def check(f=(4, 1, 3, 2), b=(5, 8, 6, 7)):
    # leaves by their two sides; neighbours in the book touch: first the two halves of a fold, then the next pair
    leaves = {f[k]: b[k] for k in range(4)} | {b[k]: f[k] for k in range(4)}
    side = {b[1]: b[3], f[3]: f[2], b[2]: b[0]}
    page, book = f[1], []
    for _ in range(4):
        book += [page, leaves[page]]
        page = side.get(leaves[page])
    return 100 * book[3] + 10 * book[4] + book[5]

