"""ข้อ 1.26 — the box plot fixes counts between quartiles (100 each) and the quarter widths (10, 8, 7, 25), but not the mean: option 1
("the mean is 58") may be false.

The statements are: 1 mean = median; 2 about n/4 between median and Q3; 3 about n/4 below Q1; 4 the widest quarter is Q3 to max.
The answer is the statement not forced by the summary. ``solve`` reasons from the summary; ``check`` builds two extreme data sets
that fit it and evaluates every statement in both."""

PARAMS = {'summary': (40, 50, 58, 65, 90), 'n': 400}
ANSWER = 1
VARIANTS = [{'summary': (30, 45, 55, 60, 95)}, {'summary': (40, 48, 60, 66, 95), 'n': 200}, {'summary': (10, 20, 25, 30, 70), 'n': 80}]
NOTE = 'Variants keep the top quarter the widest, so statement 4 stays true.'


def solve(summary=(40, 50, 58, 65, 90), n=400):
    mn, q1, q2, q3, mx = summary
    widths = [q1 - mn, q2 - q1, q3 - q2, mx - q3]
    forced = {2: True, 3: True, 4: widths.index(max(widths)) == 3 and widths.count(max(widths)) == 1}
    assert all(forced.values())
    return 1


def check(summary=(40, 50, 58, 65, 90), n=400):
    mn, q1, q2, q3, mx = summary
    k = n // 4
    def data(low):
        out = []
        for a, b in ((mn, q1), (q1, q2), (q2, q3), (q3, mx)):
            for j in range(k):
                f = (j + 1) / (k + 2) if low else 1 - (j + 1) / (k + 2)
                f = f / 50 if low else 1 - (1 - f) / 50
                out.append(a + (b - a) * f)
        out[0], out[-1] = mn, mx
        return sorted(out)
    def stmts(d):
        widths = [q1 - mn, q2 - q1, q3 - q2, mx - q3]
        return {1: abs(sum(d) / len(d) - q2) < 1e-9,
                2: sum(q2 <= x <= q3 for x in d) == k,
                3: sum(x < q1 for x in d) == k,
                4: max(range(4), key=lambda i: widths[i]) == 3}
    s1, s2 = stmts(data(True)), stmts(data(False))
    bad = [i for i in (1, 2, 3, 4) if not (s1[i] and s2[i])]
    return bad[0] if len(bad) == 1 else None
