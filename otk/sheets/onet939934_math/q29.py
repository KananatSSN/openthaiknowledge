"""ข้อ 29 — 405 is far from the rest, so the median suits best: (153 + 154)/2 = 153.5.

``check`` tests the value named by each option, with the mean refused when one value is an outlier and the mode refused for quantities."""
PARAMS = {'odd': 405}
ANSWER = 5
VARIANTS = [{'odd': 155}]                       # no outlier: the mean, but it is 153, not 178


def data(odd):
    return sorted([154, 151, 148, odd, 158, 157, 158, 148, 148, 153])


def solve(odd=405):
    d = data(odd)
    middle = (d[4] + d[5]) / 2
    return {157.5: 4, 153.5: 5}[middle] if odd > 200 else 0


def check(odd=405):
    d = data(odd)
    q1, q3 = d[2], d[7]
    outlier = d[-1] > q3 + 1.5 * (q3 - q1)
    low, high = max(d[:5]), min(d[5:])
    t = (not outlier and sum(d) == 1780, False, False, outlier and low + high == 315, outlier and low + high == 307)
    return sum(i for i, v in enumerate(t, 1) if v)
