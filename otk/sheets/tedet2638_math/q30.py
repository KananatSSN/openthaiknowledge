"""ข้อ 30 — 32 layouts in groups of 4.

``check`` counts the layouts that stay the same when turned or folded; s is the size of the table."""
PARAMS = {'s': (3, 4)}
ANSWER = 8
VARIANTS = [{'s': (2, 6)}]


def layouts(rows, cols):
    # all ways to fill the table with one rectangle each of 6, 3, 2 and 1 blocks
    def fill(table, sizes):
        if not sizes:
            yield table
            return
        (name, n), rest = sizes[0], sizes[1:]
        for h in range(1, n + 1):
            if n % h == 0:
                for r in range(rows - h + 1):
                    for c in range(cols - n // h + 1):
                        block = {(r + i, c + j): name for i in range(h) for j in range(n // h)}
                        if not table.keys() & block.keys():
                            yield from fill({**table, **block}, rest)
    return [''.join(t[r, c] for r in range(rows) for c in range(cols)) for t in fill({}, (('R', 6), ('B', 3), ('G', 2), ('Y', 1)))]


def images(text, cols):
    # the table itself, turned by half and folded over both ways
    rows = [text[i:i + cols] for i in range(0, len(text), cols)]
    return [text, text[::-1], ''.join(rows[::-1]), ''.join(r[::-1] for r in rows)]


def solve(s=(3, 4)):
    return len({min(images(t, s[1])) for t in layouts(*s)})


def check(s=(3, 4)):
    every = layouts(*s)
    assert len(set(every)) == len(every)
    fixed = sum(image == t for t in every for image in images(t, s[1]))
    return fixed // 4 if fixed % 4 == 0 else None
