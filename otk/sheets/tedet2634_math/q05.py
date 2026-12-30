"""ข้อ 5 — The group ● ▲ ▲ goes on.

``check`` fills the row; g lists the printed cells."""
PARAMS = {'g': 'CTTCTT...C..'}
ANSWER = 4
VARIANTS = [{'g': 'CTTC........'}]


def solve(g='CTTCTT...C..'):
    return sum(ch == '.' and k % 3 != 0 for k, ch in enumerate(g))


def check(g='CTTCTT...C..'):
    full = 'CTT' * 4
    assert all(a in ('.', b) for a, b in zip(g, full))
    return full.count('T') - g.count('T')

