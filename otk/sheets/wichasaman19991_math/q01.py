"""ข้อ 1 — The shading is B without the part in C only (outside A), which is B − (C − A).

``shaded`` lists the shaded regions as bits (in A, in B, in C). ``check`` uses real sets with one
member per region."""
from itertools import product

PARAMS = {'shaded': ('010', '110', '111')}
ANSWER = 'B − (C − A)'
VARIANTS = [{'shaded': ('011',)}, {'shaded': ('110',)}, {'shaded': ('010', '011', '110')}]


def solve(shaded=('010', '110', '111')):
    options = {
        'B ∩ (A − C)': lambda a, b, c: b and a and not c,
        'B ∩ (C − A)': lambda a, b, c: b and c and not a,
        'B − (A ∩ C)': lambda a, b, c: b and not (a and c),
        'B − (A − C)': lambda a, b, c: b and not (a and not c),
        'B − (C − A)': lambda a, b, c: b and not (c and not a),
    }
    want = set(shaded)
    return '; '.join(o for o, f in options.items()
                     if {f'{a}{b}{c}' for a, b, c in product((0, 1), repeat=3) if f(a, b, c)} == want)


def check(shaded=('010', '110', '111')):
    U = {''.join(p) for p in product('01', repeat=3)}
    A, B, C = ({r for r in U if r[i] == '1'} for i in range(3))
    options = {'B ∩ (A − C)': B & (A - C), 'B ∩ (C − A)': B & (C - A), 'B − (A ∩ C)': B - (A & C),
               'B − (A − C)': B - (A - C), 'B − (C − A)': B - (C - A)}
    return '; '.join(o for o, s in options.items() if s == set(shaded))
