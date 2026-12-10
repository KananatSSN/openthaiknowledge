"""ข้อ 15 — figure n has a white centre and four arms of n − 1 squares alternating shaded, white…: 1 + 4⌊(n − 1)/2⌋ white. Figures 1 to
12 hold 132 white squares.

The answer is the white squares. ``check`` builds each cross."""

PARAMS = {'last': 12}
ANSWER = 132
VARIANTS = [{'last': 10}, {'last': 5}, {'last': 20}]
NOTE = 'The pattern is read from the figure as the transcript describes it; the item counts the unshaded squares.'


def solve(last=12):
    return sum(1 + 4 * ((n - 1) // 2) for n in range(1, last + 1))


def check(last=12):
    total = 0
    for n in range(1, last + 1):
        cells = {(0, 0): "w"}
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for k in range(1, n):
                cells[(k * dx, k * dy)] = "s" if k % 2 else "w"
        total += sum(1 for v in cells.values() if v == "w")
    return total
