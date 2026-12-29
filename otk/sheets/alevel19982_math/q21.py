"""ข้อ 21 — The overall mean is 61, not 62.5; the men's box (65–75) is shorter than the women's (45–68); ค need not hold.

From the box plots up to a quarter of the men and three quarters of the women can be under 65.
The answer lists the statements that must hold. ``check`` counts people and quartile positions."""

PARAMS = {'men_pct': 40, 'men_mean': 70, 'women_mean': 55}
ANSWER = 'ข'
VARIANTS = [{'men_pct': 50}, {'men_pct': 80}, {'men_mean': 74, 'women_mean': 60}]


def solve(men_pct=40, men_mean=70, women_mean=55):
    mean = (men_pct * men_mean + (100 - men_pct) * women_mean) / 100
    most = 120 * (men_pct / 100 * 0.25 + (1 - men_pct / 100) * 0.75)
    return ', '.join(k for k, t in (('ก', mean == 62.5), ('ข', 75 - 65 < 68 - 45), ('ค', most <= 50)) if t)


def check(men_pct=40, men_mean=70, women_mean=55):
    men = 120 * men_pct // 100
    women = 120 - men
    total = men * men_mean + women * women_mean
    # positions below the men's Q1 (65) and the women's Q3 (68) may all hold ages under 65
    under = (men + 1) // 4 + 3 * (women + 1) // 4
    box = {'men': (65, 75), 'women': (45, 68)}
    spread = {k: b - a for k, (a, b) in box.items()}
    return ', '.join(k for k, t in (('ก', 2 * total == 125 * 120), ('ข', spread['men'] < spread['women']),
                                    ('ค', under <= 50)) if t)
