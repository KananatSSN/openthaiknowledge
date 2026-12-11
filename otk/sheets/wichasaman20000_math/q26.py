"""ข้อ 26 — the girls' top (17) is below the class top (18), so a boy scored 18; the boys' bottom (11) is above the class
bottom (10), so a girl scored 10. Ranges: class 8, boys 18 − 11 = 7, girls 17 − 10 = 7. Option 3 (girls' range 8)
is the false one.

The answer is the index (1-based) of the false statement. ``solve`` derives each group's extremes;
``check`` builds a concrete class with those extremes and evaluates the statements on it."""

PARAMS = {'top': 18, 'bottom': 10, 'girls_top': 17, 'boys_bottom': 11,
          'statements': (('range_all', 8), ('range_boys', 7), ('range_girls', 8), ('top_is', 'boy'), ('bottom_is', 'girl'))}
ANSWER = 3
VARIANTS = [{'statements': (('range_all', 8), ('range_boys', 8), ('range_girls', 7))},
            {'top': 20, 'statements': (('range_all', 10), ('range_boys', 9), ('top_is', 'girl'))},
            {'girls_top': 15, 'boys_bottom': 12, 'statements': (('range_girls', 5), ('range_boys', 6), ('range_all', 7))}]


def solve(top=18, bottom=10, girls_top=17, boys_bottom=11, statements=()):
    assert girls_top < top and boys_bottom > bottom
    facts = {'range_all': top - bottom, 'range_boys': top - boys_bottom, 'range_girls': girls_top - bottom,
             'top_is': 'boy', 'bottom_is': 'girl'}
    wrong = [i + 1 for i, (k, v) in enumerate(statements) if facts[k] != v]
    return wrong[0] if len(wrong) == 1 else None


def check(top=18, bottom=10, girls_top=17, boys_bottom=11, statements=()):
    boys = [boys_bottom, (boys_bottom + top) // 2, top]
    girls = [bottom, (bottom + girls_top) // 2, girls_top]
    everyone = [(s, 'boy') for s in boys] + [(s, 'girl') for s in girls]
    rng = lambda xs: max(xs) - min(xs)
    facts = {'range_all': rng([s for s, _ in everyone]), 'range_boys': rng(boys), 'range_girls': rng(girls),
             'top_is': max(everyone)[1], 'bottom_is': min(everyone)[1]}
    wrong = [i + 1 for i, (k, v) in enumerate(statements) if facts[k] != v]
    return wrong[0] if len(wrong) == 1 else None
