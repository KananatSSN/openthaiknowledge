"""ข้อ 22 — BACDE, BADCE, BDACE, BDEAC, EBDAC, DEBAC. The answer is the option number.

``check`` follows every horse that could make the move; o lists the orders."""
PARAMS = {'o': ['ACEDB', 'EBDAC', 'BACDE', 'DEBAC', 'CEBAD']}
ANSWER = 4
VARIANTS = [{'o': ['EBDAC', 'BACDE', 'DEBAC', 'CEBAD', 'ACEDB']}]


def solve(o=['ACEDB', 'EBDAC', 'BACDE', 'DEBAC', 'CEBAD']):
    white = 'BD'
    order = 'BACDE'


    def over(s, by, past):
        for i in range(len(past), 5):
            if by(s[i]) and all(p(s[i - 1 - k]) for k, p in enumerate(past)):
                j = i - len(past)
                yield s[:j] + s[i] + s[j:i] + s[i + 1:]


    w, b, either = (lambda c: c in white), (lambda c: c not in white), (lambda c: True)
    orders = {order}
    for by, past in ((w, [b]), (w, [b]), (b, [b, b]), (b, [w, w]), (either, [w, b])):
        orders = {t for s in orders for t in over(s, by, past)}
    return next(k for k, x in enumerate(o, 1) if x in orders)


def check(o=['ACEDB', 'EBDAC', 'BACDE', 'DEBAC', 'CEBAD']):
    # move horses back one step at a time from each option
    colour = {'A': 'b', 'B': 'w', 'C': 'b', 'D': 'w', 'E': 'b'}
    moves = [('b', 'w'), ('w', 'b'), ('w', 'b'), ('b', 'bb'), ('b', 'ww'), ('bw', 'bw')]


    def reaches(s, k):
        if k == 0:
            return s == 'BACDE'
        by, past = moves[k]
        for i in range(5 - len(past)):
            jumped = s[i + 1:i + 1 + len(past)]
            # the horse nearest to its old place was passed first
            if colour[s[i]] in by and ''.join(colour[x] for x in jumped) == past:
                if reaches(s[:i] + jumped + s[i] + s[i + 1 + len(past):], k - 1):
                    return True
        return False


    return next(k for k, x in enumerate(o, 1) if reaches(x, 5))

