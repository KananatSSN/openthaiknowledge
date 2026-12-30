"""ข้อ 5 — Two dotted stars and one zigzag square.

``check`` fills the whole table; s lists the stickers (s square, t star, c circle; d dots, l stripes, z zigzag)."""
PARAMS = {'s': ('sl', 'tz', 'td', 'cz', 'tl', 'sz', 'cd', 'td', 'sd', 'cl', 'tl', 'sd', 'cl', 'tz')}
ANSWER = 2
VARIANTS = [{'s': ('sz', 'tz', 'td', 'cz', 'tl', 'sz', 'cd', 'td', 'sd', 'cl', 'tl', 'sd', 'cl', 'tz')}]


def solve(s=('sl', 'tz', 'td', 'cz', 'tl', 'sz', 'cd', 'td', 'sd', 'cl', 'tl', 'sd', 'cl', 'tz')):
    return s.count('td') * s.count('sz')


def check(s=('sl', 'tz', 'td', 'cz', 'tl', 'sz', 'cd', 'td', 'sd', 'cl', 'tl', 'sd', 'cl', 'tz')):
    table = {shape + look: 0 for shape in 'tsc' for look in 'dlz'}
    for x in s:
        table[x] += 1
    assert sum(table.values()) == 14
    return table['td'] * table['sz']

