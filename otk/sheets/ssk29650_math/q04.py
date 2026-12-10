"""ข้อ 1.4 — the 4 in 754,321,986 is in the millions; the expansion adds to 5,878,307; 673,545 < 674,456; and 456,781 < 465,632 < 472,013 holds
(statement 4).

The answer is the true statement. ``check`` recomputes each claim."""

PARAMS = {'n': 754321986, 'parts': (5000000, 800000, 70000, 8000, 300, 7), 'target': 5878347}
ANSWER = 4
VARIANTS = [{'parts': (5000000, 800000, 70000, 8000, 340, 7)}, {'n': 754321986, 'target': 5878307}, {'n': 750321986}]
NOTE = 'Variants change the numbers so a different set of statements holds.'


def solve(n=754321986, parts=(5000000, 800000, 70000, 8000, 300, 7), target=5878347):
    s = str(n)
    place4 = 10 ** (len(s) - 1 - s.index("4")) if "4" in s else None
    sts = [place4 == 10000 and 4 * place4 == 400000, sum(parts) == target, 673545 > 674456, 456781 < 465632 < 472013]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(n=754321986, parts=(5000000, 800000, 70000, 8000, 300, 7), target=5878347):
    p, x, place4 = 1, n, None
    while x:
        if x % 10 == 4:
            place4 = p
        x //= 10
        p *= 10
    sts = [place4 == 10000, sum(parts) == target, 673545 - 674456 > 0, 465632 - 456781 > 0 and 472013 - 465632 > 0]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
