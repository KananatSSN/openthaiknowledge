"""ข้อ 14 — Anna 0, David 2, Patty 5, Sunny 10 and Rachel 14. The answer is the option number.

``check`` tries the times of leaving; a is how much later than Anna Patty comes."""
PARAMS = {'a': 5}
ANSWER = 1
VARIANTS = [{'a': -1}]


def solve(a=5):
    patty, anna = a, 0
    sunny = patty + 5
    david = sunny - 8
    rachel = david + 12
    t = [patty, sunny, anna, david, rachel]
    return t.index(sorted(t)[2]) + 1


def check(a=5):
    David = 0
    Sunny, Rachel = 8, 12
    Patty = Sunny - 5
    Anna = Patty - a
    times = (Patty, Sunny, Anna, David, Rachel)
    lucky = set()
    for k in range(-100, 100):
        planned = k / 4
        if sum(v <= planned for v in times) == 2 and sum(v <= planned + 4 for v in times) == 3:
            lucky |= {i for i, v in enumerate(times, 1) if planned < v <= planned + 4}
    return lucky.pop() if len(lucky) == 1 else None

