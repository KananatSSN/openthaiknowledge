"""ข้อ 44 — The median of 2, 3, 5, 7, 8, 10 is 6. The modes in 1 are 5 and 6; ten years on the spread is still 1;
and if everybody got 0, a mark of 0 has 100% at or below it.

``check`` computes each claim."""
PARAMS = {'a': 6}
ANSWER = '4'
VARIANTS = [{'a': 9}]


def solve(a=6):
    return '4' if 5 <= a <= 7 else 'ไม่มี'


def check(a=6):
    s = (5, 6, 5, 6, 7, 8, 9)
    one = [v for v in set(s) if s.count(v) == max(s.count(w) for w in s)] == [2]

    def var(v):
        return sum((x - sum(v) / len(v)) ** 2 for x in v) / len(v)
    ages = (19, 19, 20, 21, 21)
    two = var([x + 10 for x in ages]) != var(ages)
    marks = [0] * 40
    three = 100 * sum(m <= 0 for m in marks) / len(marks) < 100
    x = (5, 3, 2, 7, 8, 10)
    four = sum(abs(v - a) for v in x) <= min(sum(abs(v - b / 10) for v in x) for b in range(121)) + 1e-9
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v) or 'ไม่มี'
