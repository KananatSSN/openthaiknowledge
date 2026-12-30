"""ข้อ 20 — Moves by −2, −1, 0 and 1.

``check`` writes the strips on a line; a and b are the strips."""
PARAMS = {'a': '#.#.', 'b': '.##.'}
ANSWER = 4
VARIANTS = [{'a': '#.#', 'b': '#..'}]


def solve(a='#.#.', b='.##.'):
    x, y = ([k for k, c in enumerate(t) if c == '#'] for t in (a, b))
    moves = [p - q for p in x for q in y]
    return sum(moves.count(m) == 1 for m in set(moves))


def check(a='#.#.', b='.##.'):
    n = len(a)
    line = '.' * n + a + '.' * n
    count = 0
    for k in range(2 * n + 1):
        count += sum(p == q == '#' for p, q in zip(line[k:], b)) == 1
    return count

