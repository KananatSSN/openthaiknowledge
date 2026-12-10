"""ข้อ 1.18 — the medians are 65 and 60; the girls' range 85 − 35 = 50 beats the boys' 45 (statement 4). Statements 2 and 3 compare
counts inside quartile boxes, which the plots do not fix.

The answer is the statement the box plots establish. ``check`` reads the plots afresh."""

PARAMS = {'boys': (40, 50, 65, 80, 85), 'girls': (35, 50, 60, 75, 85)}
ANSWER = 4
VARIANTS = [{'girls': (35, 50, 65, 75, 85)}, {'boys': (30, 50, 65, 80, 85)}, {'girls': (40, 50, 60, 75, 85)}]
NOTE = 'Statements 2 and 3 cannot be settled from the plots and are taken as not established.'


def solve(boys=(40, 50, 65, 80, 85), girls=(35, 50, 60, 75, 85)):
    sts = [boys[2] == girls[2], False, False, girls[4] - girls[0] > boys[4] - boys[0]]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(boys=(40, 50, 65, 80, 85), girls=(35, 50, 60, 75, 85)):
    rng = lambda b: max(b) - min(b)
    med = lambda b: sorted(b)[2]
    sts = [med(boys) == med(girls), False, False, rng(girls) > rng(boys)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
