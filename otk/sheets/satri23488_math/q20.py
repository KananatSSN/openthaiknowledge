"""ข้อ 20 — every ANT number is a palindromic prime and every listed non-ANT number fails one of the two; 101 is a palindromic prime
(option 1).

The answer is the option. ``check`` tests the rule against the printed lists first."""

PARAMS = {'opts': (101, 111, 449, 949)}
ANSWER = 1
VARIANTS = [{'opts': (111, 131, 449)}, {'opts': (949, 727)}, {'opts': (101, 151, 111)}]


def solve(opts=(101, 111, 449, 949)):
    isp = lambda n: n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))
    ok = [i + 1 for i, o in enumerate(opts) if isp(o) and str(o) == str(o)[::-1]]
    return ok[0] if len(ok) == 1 else tuple(ok)


def check(opts=(101, 111, 449, 949)):
    yes = (131, 151, 181, 191, 313, 353, 373, 383, 727, 919, 929)
    no = (103, 107, 109, 121, 141, 161, 171, 212, 303, 333, 363, 393, 464, 717, 909, 959)
    primes = {p for p in range(2, 1000) if all(p % q for q in range(2, p))}
    rule = lambda n: n in primes and str(n)[0] == str(n)[-1] and str(n)[1:-1] == str(n)[1:-1][::-1]
    assert all(rule(n) for n in yes) and not any(rule(n) for n in no)
    ok = [i + 1 for i, o in enumerate(opts) if rule(o)]
    return ok[0] if len(ok) == 1 else tuple(ok)
