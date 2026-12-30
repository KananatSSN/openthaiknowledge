"""ข้อ 1 — The fence repeats tall pointed, short, short, tall round, short, short. The answer is the option number.

``check`` writes the whole fence down (P pointed, R round, s short); a is the first hidden board 22."""
PARAMS = {'a': 22, 'o': ('ssss', 'sRss', 'sPss', 'RssP', 'PssR')}
ANSWER = 4
VARIANTS = [{'a': 25, 'o': ('ssss', 'sRss', 'sPss', 'RssP', 'PssR')}]


def solve(a=22, o=('ssss', 'sRss', 'sPss', 'RssP', 'PssR')):
    return o.index(''.join('PssRss'[k % 6] for k in range(a - 1, a + 3))) + 1


def check(a=22, o=('ssss', 'sRss', 'sPss', 'RssP', 'PssR')):
    tall = {k: 'PR'[(k - 1) // 3 % 2] for k in range(1, 37, 3)}
    fence = [tall.get(k, 's') for k in range(1, 37)]
    return next(k for k, w in enumerate(o, 1) if list(w) == fence[a - 1:a + 3])

