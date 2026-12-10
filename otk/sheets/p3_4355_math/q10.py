"""ข้อ 10 — 79,808 > 13,117 > 12,111 > 10,515 (option 4).

The answer is the numbers from greatest to least. ``check`` picks the largest remaining number again and again."""

PARAMS = {'xs': [13117, 79808, 10515, 12111]}
ANSWER = (79808, 13117, 12111, 10515)
VARIANTS = [{'xs': [13117, 9808, 10515, 12111]}, {'xs': [3, 30, 33, 303]}, {'xs': [45000, 54000, 40500, 50400]}]


def solve(xs=[13117, 79808, 10515, 12111]):
    return tuple(sorted(xs, reverse=True))


def check(xs=[13117, 79808, 10515, 12111]):
    left, out = list(xs), []
    while left:
        m = left[0]
        for x in left:
            if x > m:
                m = x
        out.append(m)
        left.remove(m)
    return tuple(out)
