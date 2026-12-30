"""ข้อ 24 — x = 251720146 and y = 2211157, so x − y = 249508989, which has no 6 (4, 2 and 0 do appear).

``check`` subtracts digit by digit; the words are the parameter."""
PARAMS = {'words': ('WORLD', 'TIME')}
ANSWER = (6,)
VARIANTS = [{'words': ('THAI', 'TIME')}]


def solve(words=('WORLD', 'TIME')):
    x, y = (int(''.join(str((ord(c) - 62) % 26) for c in w)) for w in words)
    return tuple(d for d in (6, 4, 2, 0) if str(d) not in str(abs(x - y)))


def check(words=('WORLD', 'TIME')):
    code = {c: (k + 3) % 26 for k, c in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ')}
    a, b = sorted((''.join(str(code[c]) for c in w).zfill(12) for w in words), reverse=True)
    out, borrow = [], 0
    for p, q in zip(reversed(a), reversed(b)):
        d = int(p) - int(q) - borrow
        borrow = d < 0
        out.append(d % 10)
    while out and out[-1] == 0:
        out.pop()
    return tuple(d for d in (6, 4, 2, 0) if d not in out)
