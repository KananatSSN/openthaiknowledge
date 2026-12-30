"""ข้อ 19 — 140 + 140 + 150 + 120; the brother is 3 and free.

``check`` adds both days; b is how much younger the brother is."""
PARAMS = {'b': 7}
ANSWER = 550
VARIANTS = [{'b': 4}]


def solve(b=7):
    extra = 0 if 10 - b < 5 else 300 - 150
    return 2 * (1000 - 860) + (890 - 740) + (650 - 530) + extra


def check(b=7):
    def price(who, weekend):
        table = {'baby': (0, 0), 'small': (150, 300), 'primary': (530, 650), 'secondary': (740, 890), 'adult': (860, 1000)}
        return table[who][weekend]
    family = ['adult', 'adult', 'secondary', 'primary', 'baby' if 10 - b < 5 else 'small']
    return sum(price(w, 1) for w in family) - sum(price(w, 0) for w in family)

