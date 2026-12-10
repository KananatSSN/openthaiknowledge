"""ข้อ 4 — 3 kg 400 g − 1 kg 900 g = 1,500 g of chicken (option 1).

Each weight is (kilograms, grams). The answer is the difference in grams. ``check`` counts up from the duck's weight in grams."""

PARAMS = {'total': (3, 400), 'duck': (1, 900)}
ANSWER = 1500
VARIANTS = [{'duck': (2, 50)}, {'total': (4, 0)}, {'total': (1, 200), 'duck': (0, 750)}]


def solve(total=(3, 400), duck=(1, 900)):
    return (1000 * total[0] + total[1]) - (1000 * duck[0] + duck[1])


def check(total=(3, 400), duck=(1, 900)):
    g, k = 1000 * duck[0] + duck[1], 0
    while g < 1000 * total[0] + total[1]:
        g += 1
        k += 1
    return k
