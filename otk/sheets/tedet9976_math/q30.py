"""ข้อ 30 — The number is 999998970717273747576777879808182838485.

``check`` strikes out digits from the left; n is the number of digits that stay."""
PARAMS = {'n': 39}
ANSWER = 79
VARIANTS = [{'n': 36}]


def solve(n=39):
    s = ''.join(map(str, range(18, 86)))
    out, at = '', 0
    for left in range(n, 0, -1):
        window = s[at:len(s) - left + 1]
        best = max(window)
        at += window.index(best) + 1
        out += best
    return sum(map(int, out[2::3]))


def check(n=39):
    s = ''.join(str(k) for k in range(18, 86))
    cut = len(s) - n
    keep = []
    for c in s:
        while cut and keep and keep[-1] < c:
            keep.pop()
            cut -= 1
        keep.append(c)
    keep = keep[:n]
    return sum(int(c) for k, c in enumerate(keep, 1) if k % 3 == 0)
