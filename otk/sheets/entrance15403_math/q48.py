"""ข้อ 48 — The standard marks are −2/3, −2 and −1: best on Monday, worst on Wednesday.

``check`` compares them as whole numbers of sixths."""
PARAMS = {'did': (47, 48, 45)}
ANSWER = '1'
VARIANTS = [{'did': (47, 50, 45)}, {'did': (47, 49, 45)}]
_M, _S = (49, 50, 47), (3, 1, 2)


def _pick(m, w, f):
    t = (m > max(w, f), m > w > f, w > max(m, f), f < w < m, w == f < m)
    if t[1]:                                    # 2 and 4 say more than 1
        return '2, 4'
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v and not (i == 1 and t[4]))


def solve(did=(47, 48, 45)):
    return _pick(*((x - m) / s for x, m, s in zip(did, _M, _S)))


def check(did=(47, 48, 45)):
    return _pick(*(6 * (x - m) // s for x, m, s in zip(did, _M, _S)))
