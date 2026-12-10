"""ข้อ 19 — on a 3 × 3 grid from A (bottom left) to B (top right) a path needs 3 rights and 3 ups; → → ↑ → → ↑ has 4 rights and 2 ups (option 4).

Each option is a string of R and U moves. The answer is the 1-based option that does not end at B. ``check`` walks each path step by step."""

PARAMS = {'n': 3, 'opts': ['URUURR', 'RUURRU', 'RRUURU', 'RRURRU']}
ANSWER = 4
VARIANTS = [{'opts': ['RRURRU', 'URUURR', 'RUURRU', 'RRUURU']}, {'opts': ['URUURR', 'RUUURU', 'RRUURU', 'RURURU']}, {'n': 2, 'opts': ['RURU', 'RRUU', 'UURU', 'URUR']}]


def solve(n=3, opts=['URUURR', 'RUURRU', 'RRUURU', 'RRURRU']):
    bad = [i + 1 for i, p in enumerate(opts) if (p.count('R'), p.count('U')) != (n, n)]
    return bad[0] if len(bad) == 1 else None


def check(n=3, opts=['URUURR', 'RUURRU', 'RRUURU', 'RRURRU']):
    bad = []
    for i, p in enumerate(opts):
        x = y = 0
        for s in p:
            x, y = (x + 1, y) if s == 'R' else (x, y + 1)
        if (x, y) != (n, n):
            bad.append(i + 1)
    return bad[0] if len(bad) == 1 else None
