"""ข้อ 21 — two 1,000-baht notes pay for 650 + 380 = 1,030 baht, giving 970 baht change.

The answer is notes × value − (a + b). ``check`` pays the bill out of the notes one item at a time."""

PARAMS = {'notes': 2, 'value': 1000, 'a': 650, 'b': 380}
ANSWER = 970
VARIANTS = [{'b': 455}, {'notes': 3}, {'notes': 1, 'value': 500, 'a': 120, 'b': 245}]
NOTE = 'The paper prints no answer for this written item; the answer recorded is derived by solve() and confirmed by check().'


def solve(notes=2, value=1000, a=650, b=380):
    return notes * value - (a + b)


def check(notes=2, value=1000, a=650, b=380):
    money = sum(value for _ in range(notes))
    for x in (a, b):
        money -= x
    return money
