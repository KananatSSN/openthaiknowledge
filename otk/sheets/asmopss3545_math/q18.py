"""ข้อ 18 — a + b = 36; the third decile is at place 2.4, a + 0.4(13 − a) = 11.2, so a = 10 and b = 26: (26 − 10)/2 = 8.

``check`` tries every a between 7 and 13."""
PARAMS = {'d3': 11.2}
ANSWER = 8
VARIANTS = [{'d3': 11.8}]


def solve(d3=11.2):
    a = (d3 - 0.4 * 13) / 0.6
    return (7 * 18 - 90 - a - a) / 2


def check(d3=11.2):
    def at(data, place):
        k = int(place)
        return data[k - 1] + (place - k) * (data[k] - data[k - 1])
    found = []
    for t in range(70, 131):
        a = t / 10
        data = [7, a, 13, 16, 23, 36 - a, 31]
        if abs(sum(data) / 7 - 18) < 1e-9 and data == sorted(data) and abs(at(data, 2.4) - d3) < 1e-9:
            found.append((at(data, 6) - at(data, 2)) / 2)
    assert len(found) == 1
    return found[0]
