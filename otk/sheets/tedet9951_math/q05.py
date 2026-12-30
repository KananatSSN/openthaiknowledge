"""ข้อ 5 — T, U, V, W, the cross and the bar.

``check`` compares corners of the boxes; p lists the twelve pieces."""
PARAMS = {'p': ['### .#. .#.', '#.# ###', '#.. #.. ###', '#.. ##. .##', '.#. ### .#.', '.#.. ####', '##. .#. .##', '.## ##. .#.', '#####', '#. #. #. ##', '## ## #.', '##.. .###']}
ANSWER = 6
VARIANTS = [{'p': ['### .#. .#.', '#.# ###', '#.. #.. ###', '#.. ##. .##', '.#.. ####', '##. .#. .##', '.## ##. .#.', '#####', '#. #. #. ##', '## ## #.', '##.. .###']}]


def solve(p=['### .#. .#.', '#.# ###', '#.. #.. ###', '#.. ##. .##', '.#. ### .#.', '.#.. ####', '##. .#. .##', '.## ##. .#.', '#####', '#. #. #. ##', '## ## #.', '##.. .###']):
    count = 0
    for t in p:
        rows = t.split()
        columns = [''.join(x) for x in zip(*rows)]
        other = [''.join(x) for x in zip(*[r[::-1] for r in rows[::-1]])]
        count += any((rows == rows[::-1], columns == columns[::-1], rows == columns, rows == other))
    return count


def check(p=['### .#. .#.', '#.# ###', '#.. #.. ###', '#.. ##. .##', '.#. ### .#.', '.#.. ####', '##. .#. .##', '.## ##. .#.', '#####', '#. #. #. ##', '## ## #.', '##.. .###']):
    count = 0
    for t in p:
        s = {(x, y) for y, row in enumerate(t.split()) for x, c in enumerate(row) if c == '#'}
        # all mirror images of the piece, moved back to the corner
        for a, b, c, d in ((-1, 0, 0, 1), (1, 0, 0, -1), (0, 1, 1, 0), (0, -1, -1, 0)):
            m = {(a * x + b * y, c * x + d * y) for x, y in s}
            u, v = min(x for x, _ in m), min(y for _, y in m)
            if {(x - u, y - v) for x, y in m} == s:
                count += 1
                break
    return count

