"""ข้อ 25 — Six of every colour first.

``check`` looks for the longest unlucky draw; n is the number wanted."""
PARAMS = {'n': 7}
ANSWER = 19
VARIANTS = [{'n': 8}]


def solve(n=7):
    return sum(min(x, n - 1) for x in (50, 35, 42)) + 1


def check(n=7):
    bag, hand, count = {'r': 50, 'b': 35, 'y': 42}, dict.fromkeys('rby', 0), 0
    while max(hand.values()) < n:
        # take a colour that helps least
        x = min((c for c in bag if bag[c]), key=hand.get)
        bag[x] -= 1
        hand[x] += 1
        count += 1
    return count

