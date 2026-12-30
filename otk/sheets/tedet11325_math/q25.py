"""ข้อ 25 — a = 2, c > 5 and b > c. The answer is the option number.

``check`` tries whole numbers; o lists the options."""
PARAMS = {'o': ('abc', 'acb', 'bac', 'bca', 'cab')}
ANSWER = 2
VARIANTS = [{'o': ('abc', 'bac', 'bca', 'acb', 'cab')}]


def solve(o=('abc', 'acb', 'bac', 'bca', 'cab')):
    return o.index('a' + 'c' + 'b') + 1


def check(o=('abc', 'acb', 'bac', 'bca', 'cab')):
    out = set()
    for a in range(-20, 21):
        for b in range(-20, 21):
            for c in range(-20, 21):
                if len({a, b, c}) == 3 and abs(c) < abs(b) and c > 5 and a > -2 and b > -2 and abs(a) == 2:
                    v = {'a': a, 'b': b, 'c': c}
                    out.add(''.join(sorted(v, key=v.get)))
    return o.index(out.pop()) + 1 if len(out) == 1 else None

