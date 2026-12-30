"""ข้อ 5 — The income part is 39.0% in 2566. The answer is the option number.

``check`` works in tenths; c is the income part claimed in option 5 and w the medical part of 2565, in tenths."""
PARAMS = {'c': 399, 'w': 191}
ANSWER = 5
VARIANTS = [{'c': 390, 'w': 281}]


def solve(c=399, w=191):
    a = [0, 285, 223, 69, 22, 11]
    a[0] = 1000 - sum(a)
    b = [404, w, 263, 98, 27, 17]
    up = [k for k in range(6) if a[k] > b[k]]
    true = [a[0] == max(a) and b[0] == max(b), sorted(b)[-3] == w, a[2] < b[2], up == [1], a[0] == c]
    return true.index(False) + 1


def check(c=399, w=191):
    y66 = {'medical': 285, 'work': 223, 'welfare': 69, 'learning': 22, 'home': 11}
    y65 = {'income': 404, 'medical': w, 'work': 263, 'welfare': 98, 'learning': 27, 'home': 17}
    y66['income'] = 1000 - sum(y66.values())
    order = lambda d: sorted(d, key=d.get, reverse=True)
    wrong = []
    if order(y66)[0] != 'income' or order(y65)[0] != 'income':
        wrong.append(1)
    if order(y65)[2] != 'medical':
        wrong.append(2)
    if y66['work'] >= y65['work']:
        wrong.append(3)
    if {k for k in y66 if y66[k] > y65[k]} != {'medical'}:
        wrong.append(4)
    if y66['income'] != c:
        wrong.append(5)
    return wrong[0] if len(wrong) == 1 else None

