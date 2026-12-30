"""ข้อ 28 — East, north, east, south differs in 3 places. The answer is the option number.

``check`` compares the numbers in base 2; o lists the ways."""
PARAMS = {'o': ['SNES', 'ENWS', 'SWWS', 'SESE', 'ENES']}
ANSWER = 5
VARIANTS = [{'o': ['ENWS', 'SWWS', 'SESE', 'ENES', 'SNES']}]


def solve(o=['SNES', 'ENWS', 'SWWS', 'SESE', 'ENES']):
    code = {'E': '111000', 'W': '000111', 'S': '101010', 'N': '010101'}
    got = '101010010101101000101010'
    fits = [k for k, w in enumerate(o, 1) if sum(a != b for a, b in zip(got, ''.join(code[c] for c in w))) == 3]
    assert len(fits) == 1
    return fits[0]


def check(o=['SNES', 'ENWS', 'SWWS', 'SESE', 'ENES']):
    code = {'E': 56, 'W': 7, 'S': 42, 'N': 21}
    parts = (42, 21, 40, 42)
    for k, w in enumerate(o, 1):
        if sum(bin(code[c] ^ p).count('1') for c, p in zip(w, parts)) == 3:
            return k

