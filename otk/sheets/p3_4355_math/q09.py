"""ข้อ 9 — 13,999 > 12,600 > 11,250 > 7,980 (option 1).

The answer is the numbers from greatest to least. ``check`` picks the largest remaining number again and again."""

PARAMS = {'xs': [12600, 7980, 13999, 11250]}
ANSWER = (13999, 12600, 11250, 7980)
VARIANTS = [{'xs': [12600, 17980, 13999, 11250]}, {'xs': [1, 10, 100, 1000]}, {'xs': [505, 550, 55, 5005]}]


def solve(xs=[12600, 7980, 13999, 11250]):
    return tuple(sorted(xs, reverse=True))


def check(xs=[12600, 7980, 13999, 11250]):
    left, out = list(xs), []
    while left:
        m = left[0]
        for x in left:
            if x > m:
                m = x
        out.append(m)
        left.remove(m)
    return tuple(out)
