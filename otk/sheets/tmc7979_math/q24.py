"""ข้อ 24 — x = 251720146 and y = 2211157, so x + y = 253931303, which has no 7.

``check`` adds digit by digit; the words are the parameter."""
PARAMS = {'words': ('WORLD', 'TIME')}
ANSWER = (7,)
VARIANTS = [{'words': ('THAI', 'TIME')}]


def solve(words=('WORLD', 'TIME')):
    x, y = (int(''.join(str((ord(c) - 62) % 26) for c in w)) for w in words)
    return tuple(d for d in (1, 3, 5, 7, 9) if str(d) not in str(x + y))


def check(words=('WORLD', 'TIME')):
    code = {c: (k + 3) % 26 for k, c in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ')}
    a, b = (''.join(str(code[c]) for c in w).zfill(12) for w in words)
    seen, carry = set(), 0
    for p, q in zip(reversed(a), reversed(b)):
        carry, d = divmod(int(p) + int(q) + carry, 10)
        seen.add(d)
    return tuple(d for d in (1, 3, 5, 7, 9) if d not in seen)

