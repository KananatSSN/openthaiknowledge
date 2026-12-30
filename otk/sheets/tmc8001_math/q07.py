"""ข้อ 7 — I ∪ T = {i, n, t, e, r, a, o, l, d} and M ∪ C = {m, a, t, h, e, i, c, s, n, v, o, l}: seven common letters.

``check`` counts the letters of the alphabet one by one; second is the word of T."""
PARAMS = {'second': 'talented'}
ANSWER = 7
VARIANTS = [{'second': 'mathematician'}]


def solve(second='talented'):
    return len((set('international') | set(second)) & (set('mathematics') | set('invitational')))


def check(second='talented'):
    return sum((ch in 'international' or ch in second) and (ch in 'mathematics' or ch in 'invitational')
               for ch in 'abcdefghijklmnopqrstuvwxyz')
