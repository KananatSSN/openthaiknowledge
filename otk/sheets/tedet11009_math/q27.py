"""ข้อ 27 — Two keys at the same place add to 11, except 1 and 0; 11 · 11 = 121 for the numbers with the tens digit 5 or 6.

``check`` presses all keys; b lists the keys of B at the places of 1 to 9 and 0."""
PARAMS = {'b': '0987654321'}
ANSWER = 121
VARIANTS = [{'b': '8765432109'}]


def solve(b='0987654321'):
    return 11 * (5 + int(b[4]))


def check(b='0987654321'):
    A = '1234567890'
    key = dict(zip(A, b))
    out = set()
    for n in range(20, 100):
        other = int(''.join(key[c] for c in str(n)))
        for c in A:
            if n + int(c) == other + int(key[c]) and other > 9:
                out.add(n + other)
    return out.pop() if len(out) == 1 else None

