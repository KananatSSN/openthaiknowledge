"""ข้อ 19 — Only in number 5 do Taehan and Minkuk differ, and Minkuk has one more right, so number 5 is ✗.

``check`` tries all answer keys; a lists the answers of the three and s their right answers."""
from itertools import product

PARAMS = {'a': ('0100111100', '0100011100', '1110101001'), 's': (4, 5, 9)}
ANSWER = 5
VARIANTS = [{'a': ('0110011100', '0100011100', '1110101001')}]


def solve(a=('0100111100', '0100011100', '1110101001'), s=(4, 5, 9)):
    found = []
    for wrong in range(10):
        key = [c if k != wrong else '10'[int(c)] for k, c in enumerate(a[2])]
        if all(sum(x == y for x, y in zip(key, b)) == n for b, n in zip(a, s)):
            found.append(wrong + 1)
    return found[0] if len(found) == 1 else None


def check(a=('0100111100', '0100011100', '1110101001'), s=(4, 5, 9)):
    wrong = set()
    for key in product('01', repeat=10):
        if [sum(x == y for x, y in zip(key, b)) for b in a] == list(s):
            wrong |= {k for k in range(1, 11) if key[k - 1] != a[2][k - 1]}
    return wrong.pop() if len(wrong) == 1 else None

