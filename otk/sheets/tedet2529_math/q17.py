"""ข้อ 17 — A and C are true. The answer is the option number.

``check`` tests every option by itself; s is the mild part of 2564 and 2565 in tenths."""
PARAMS = {'s': (76, 79)}
ANSWER = 2
VARIANTS = [{'s': (79, 80)}]


def solve(s=(76, 79)):
    mild = [62, 69, 74, 75, 76, 78, *s, 81, 83]
    old, new = (78, 60, 15), (s[0], 60, 14)
    true = ''
    if 5000000 * 70 // 1000 == 350000:
        true += 'A'
    if all(a < b for a, b in zip(mild, mild[1:])):
        true += 'B'
    if not all(b < a for a, b in zip(old, new)):
        true += 'C'
    if 50 * 173 > 68 * 153:
        true += 'D'
    return ['AB', 'AC', 'BC', 'CD', 'ABC'].index(true) + 1


def check(s=(76, 79)):
    mild = (6.2, 6.9, 7.4, 7.5, 7.6, 7.8, s[0] / 10, s[1] / 10, 8.1, 8.3)
    facts = {'A': abs(5 * 0.07 - 0.35) < 1e-9, 'B': sorted(set(mild)) == list(mild),
             'C': any(b >= a for a, b in ((7.8, s[0] / 10), (6.0, 6.0), (1.5, 1.4))), 'D': 5 * 17.3 > 6.8 * 15.3}
    ok = [k for k, names in enumerate(('AB', 'AC', 'BC', 'CD', 'ABC'), 1) if all(facts[c] == (c in names) for c in 'ABCD')]
    return ok[0] if len(ok) == 1 else None

