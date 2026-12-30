"""ข้อ 12 — Pictures 1 (left–right) and 5 (upside down) are mirror images.

``check`` turns the pictures and compares them with the mirrored dog; s lists the pictures looked at."""
PARAMS = {'s': (1, 2, 3, 4, 5, 6)}
ANSWER = 2
VARIANTS = [{'s': (1, 2, 3, 4)}]


def solve(s=(1, 2, 3, 4, 5, 6)):
    dog = ('..B.', '..WB', 'BWB.', 'W.WB')
    pics = ('.B.. BW.. .BWB BW.W', '..W. ..BW WBW. B.BW', '.W.. WB.. .WBW WB.B', '.BW. BW.. .B.B .WBW', 'W.WB BWB. ..WB ..B.', 'BW.W .BWB BW.. .B..')
    across = tuple(r[::-1] for r in dog)
    down = dog[::-1]
    return sum(tuple(pics[k - 1].split()) in (across, down) for k in s)


def check(s=(1, 2, 3, 4, 5, 6)):
    read = lambda text: {(r, c): v for r, row in enumerate(text.split()) for c, v in enumerate(row) if v != '.'}
    dog = read('..B. ..WB BWB. W.WB')
    pics = ('.B.. BW.. .BWB BW.W', '..W. ..BW WBW. B.BW', '.W.. WB.. .WBW WB.B', '.BW. BW.. .B.B .WBW', 'W.WB BWB. ..WB ..B.', 'BW.W .BWB BW.. .B..')
    mirrors = (lambda r, c: (r, 3 - c), lambda r, c: (3 - r, c), lambda r, c: (c, r), lambda r, c: (3 - c, 3 - r))
    n = 0
    for k in s:
        p = read(pics[k - 1])
        n += any(all(dog.get(f(r, c)) == v for (r, c), v in p.items()) and len(p) == len(dog) for f in mirrors)
    return n

