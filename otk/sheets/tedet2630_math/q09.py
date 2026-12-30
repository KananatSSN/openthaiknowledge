"""ข้อ 9 — The fifth piece is not in the pattern. The answer is the option number.

``check`` slides the pieces over the pattern; g lists the shaded triangles by row, cell and direction, o the options."""
PARAMS = {'g': ('2d 3u 5d', '3d 4u', '1u 1d', '1d 3u 4d', '2u 3u 4d'), 'o': (('2u', '1u 2u'), ('1u', '1d 2u'), ('2d', ''), ('1d 2u', ''), ('1d', '1u 2u'))}
ANSWER = 5
VARIANTS = [{'g': ('2d 3u 5d', '3d 4u', '1u 1d', '1d 3u 4d', '2u 3u 4d'), 'o': (('2u', '1u 2u'), ('1u', '1d 2u'), ('1d', '1u 2u'), ('1d 2u', ''), ('2d', ''))}]


def solve(g=('2d 3u 5d', '3d 4u', '1u 1d', '1d 3u 4d', '2u 3u 4d'), o=(('2u', '1u 2u'), ('1u', '1d 2u'), ('2d', ''), ('1d 2u', ''), ('1d', '1u 2u'))):
    rows = [set(r.split()) for r in g]
    seen = set()
    for r in range(4):
        for c in range(1, 5):
            seen.add(tuple(frozenset(f'{k}{t}' for k in (1, 2) for t in 'ud' if f'{c - 1 + k}{t}' in rows[r + i]) for i in (0, 1)))
    out = [k for k, w in enumerate(o, 1) if tuple(frozenset(s.split()) for s in w) not in seen]
    return out[0] if len(out) == 1 else None


def check(g=('2d 3u 5d', '3d 4u', '1u 1d', '1d 3u 4d', '2u 3u 4d'), o=(('2u', '1u 2u'), ('1u', '1d 2u'), ('2d', ''), ('1d 2u', ''), ('1d', '1u 2u'))):
    text = lambda s, n: ''.join('#' if f'{k}{t}' in s.split() else '.' for k in range(1, n + 1) for t in 'ud')
    rows = [text(r, 5) for r in g]
    missing = []
    for k, (a, b) in enumerate(o, 1):
        a, b = text(a, 2), text(b, 2)
        if not any(p[c:c + 4] == a and r[c:c + 4] == b for p, r in zip(rows, rows[1:]) for c in range(0, 8, 2)):
            missing.append(k)
    return missing[0] if len(missing) == 1 else None

