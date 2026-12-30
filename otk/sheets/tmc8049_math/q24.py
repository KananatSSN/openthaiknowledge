"""ข้อ 24 — With 28 right answers the score is 140, 141 or 142; 143, 144, 147 and 139 cannot be reached: only Wipha's 141.

``check`` lists all results; q is the number of questions. The answer holds the possible scores."""
PARAMS = {'q': 30}
ANSWER = (141,)
VARIANTS = [{'q': 31}]


def solve(q=30):
    # score s with c = s // 5 right answers at most needs s − 5c blanks
    return tuple(s for s in (147, 144, 143, 141, 139) if s // 5 + s % 5 <= q)


def check(q=30):
    scores = {5 * c + u for c in range(q + 1) for u in range(q + 1 - c)}
    return tuple(s for s in (147, 144, 143, 141, 139) if s in scores)
