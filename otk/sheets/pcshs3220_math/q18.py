"""ข้อ 18 — each black chevron is 5 units wide along every horizontal line, and five of them cross the 20-unit height: 5·5·20 = 500.

The answer is the shaded area. ``check`` integrates a chevron row by row with its bend."""

PARAMS = {'stripes': 5, 'width': 5, 'height': 20}
ANSWER = 500
VARIANTS = [{'stripes': 4}, {'width': 4}, {'height': 30}]


def solve(stripes=5, width=5, height=20):
    return stripes * width * height


def check(stripes=5, width=5, height=20):
    n = 2000
    total = 0.0
    for i in range(n):
        y = (i + 0.5) * height / n
        shift = abs(y - height / 2) * 0.5               # the chevron's bend
        for s in range(stripes):
            x0 = 2 * width * s + shift
            total += (x0 + width - x0) * height / n
    return int(round(total))
