"""ข้อ 31 — A = {2, a, d}, B = {2, 3, b, c, d}, C = {3, b}: B ∩ (A ∪ C) = {2, 3, b, d}, 4 members.

``check`` tests each letter and number."""

PARAMS = {'a': ('12abd', '1bc'), 'b': ('23c', '2bd'), 'c': ('123b', '3ab')}
ANSWER = 4
VARIANTS = [{'a': ('12abd', '2bc')}, {'b': ('13c', 'ab')}, {'c': ('12b', '3a'), 'a': ('1abd', 'ab')}]


def solve(a=('12abd', '1bc'), b=('23c', '2bd'), c=('123b', '3ab')):
    A = set(a[0]) - set(a[1])
    B = set(b[0]) | set(b[1])
    C = set(c[0]) & set(c[1])
    return len(B & (A | C))


def check(a=('12abd', '1bc'), b=('23c', '2bd'), c=('123b', '3ab')):
    return sum((x in b[0] or x in b[1]) and ((x in a[0] and x not in a[1]) or (x in c[0] and x in c[1]))
               for x in '123abcd')
