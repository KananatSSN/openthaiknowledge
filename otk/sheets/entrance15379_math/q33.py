"""ข้อ 33 — the mean rises by 5/10 and the median by 5/2: 60.5 − 52.5.

``check`` builds data that fit and corrects them."""
PARAMS = {'mean': 60, 'median': 50, 'old': 55, 'new': 60}
ANSWER = 8
VARIANTS = [{'mean': 62}, {'new': 57}]


def solve(mean=60, median=50, old=55, new=60):
    return mean - median + (new - old) * (1 / 10 - 1 / 2)


def check(mean=60, median=50, old=55, new=60):
    fifth = 2 * median - old
    data = [fifth - 4, fifth - 3, fifth - 2, fifth - 1, fifth, old, new + 1, new + 2, new + 3]
    data.append(10 * mean - sum(data))
    assert data == sorted(data)
    data[5] = new
    return sum(data) / 10 - (data[4] + data[5]) / 2
