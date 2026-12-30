"""ข้อ 14 — The third picture is the first turned by half. The answer is the option number.

``check`` compares the shaded corners; o lists the shaded parts of the options (t top, b bottom, l left, r right)."""
PARAMS = {'o': (('tr',), ('br',), ('bl',), ('tl',), ('tl', 'br'))}
ANSWER = 4
VARIANTS = [{'o': (('tl',), ('br',), ('bl',), ('tr',), ('tl', 'br'))}]


def solve(o=(('tr',), ('br',), ('bl',), ('tl',), ('tl', 'br'))):
    half = {'t': 'b', 'b': 't', 'l': 'r', 'r': 'l'}
    assert ''.join(half[c] for c in 'tl') == 'br'
    return o.index((''.join(half[c] for c in 'br'),)) + 1


def check(o=(('tr',), ('br',), ('bl',), ('tl',), ('tl', 'br'))):
    # the three pictures of a row shade all four parts once
    rest = {'tl', 'tr', 'bl', 'br'} - {'br'} - {'tr', 'bl'}
    return [set(x) for x in o].index(rest) + 1

