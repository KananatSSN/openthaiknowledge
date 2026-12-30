"""ข้อ 24 — Science 6, music 3, English 2. The answer is the option number.

``check`` tries all numbers for music; o names the options."""
PARAMS = {'o': ['second', 'sum', 'different', 'third', 'music']}
ANSWER = 4
VARIANTS = [{'o': ['sum', 'different', 'third', 'music', 'second']}]


def solve(o=['second', 'sum', 'different', 'third', 'music']):
    fits = []
    for music in range(1, 12):
        n = {'math': 4, 'science': music + 3, 'art': 7, 'music': music, 'pe': 5}
        n['english'] = 27 - sum(n.values())
        if all(n['english'] < v for k, v in n.items() if k != 'english') and n['english'] > 0 and all(v < 7 for k, v in n.items() if k != 'art'):
            fits.append(n)
    assert len(fits) == 1
    n = fits[0]
    row = sorted(n, key=n.get)
    true = {'second': row[-2] == 'science', 'sum': n['science'] + n['art'] == 13, 'different': len(set(n.values())) == 6, 'third': row[2] == 'pe', 'music': n['music'] == 3}
    return next(k for k, t in enumerate(o, 1) if not true[t])


def check(o=['second', 'sum', 'different', 'third', 'music']):
    # science, music and English are 11 together; science is less than 7, English less than music
    left = 27 - 4 - 7 - 5
    good = [(m + 3, m, left - 2 * m - 3) for m in range(1, 4) if 0 < left - 2 * m - 3 < m]
    (science, music, english), = good
    numbers = [4, science, 7, music, english, 5]
    wrong = []
    if sum(y < science for y in numbers) != 4:
        wrong.append('second')
    if science + 7 != 13:
        wrong.append('sum')
    if len(set(numbers)) < 6:
        wrong.append('different')
    if sum(y < 5 for y in numbers) != 2:
        wrong.append('third')
    if music != 3:
        wrong.append('music')
    return o.index(wrong[0]) + 1 if len(wrong) == 1 else None

