"""ข้อ 6 — In 2020 the price is highest in February. In 2021 every month lies above January, in 2022 February lies below January, and in 2023 May is the highest. The answer is the option number.

``check`` uses the values read from the graph; feb is the price of February 2020."""
PARAMS = {'feb': 2700}
ANSWER = 1
VARIANTS = [{'feb': 2320}]


def solve(feb=2700):
    ok = (feb > 2350, 2750 < 2300, 2670 >= 2720, 3180 > 3480)
    return ok.index(True) + 1 if True in ok else 'ไม่มี'


def check(feb=2700):
    years = {2020: (2300, feb, (2150, 2350)), 2021: (2300, 2410, (2480, 2750)), 2022: (2720, 2670, (2750, 3120)), 2023: (3050, 3180, (3250, 3480))}

    def gains(y):
        jan, second, rest = years[y]
        return second - jan, [r - jan for r in rest]
    good = []
    if gains(2020)[0] > max(gains(2020)[1]):
        good.append(1)
    if gains(2021)[0] < 0 and max(gains(2021)[1]) < 0:
        good.append(2)
    if gains(2022)[0] >= 0 and min(gains(2022)[1]) >= 0:
        good.append(3)
    if gains(2023)[0] > max(gains(2023)[1]):
        good.append(4)
    return good[0] if good else 'ไม่มี'

