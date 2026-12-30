"""ข้อ 28 — Boys 5, 8, 2, 4 and girls 3, 5, 6, 7.

``check`` tries the numbers of the table; g, t and e are the sums of the girls, of all and of green."""
PARAMS = {'g': 21, 't': 40, 'e': 11}
ANSWER = 13
VARIANTS = [{'g': 27, 't': 46, 'e': 13}]


def solve(g=21, t=40, e=11):
    yellow = (t - g - 5) // 7
    blue_girls = (g - 6) // 3
    assert 2 * yellow + blue_girls + 2 == e
    return 4 * yellow + blue_girls


def check(g=21, t=40, e=11):
    found = set()
    for y in range(t):
        for red in range(1, g, 2):
            boys, girls = (5, 4 * y, y, 2 * y), (red, red + 2, 6, red + 4)
            if sum(boys) == t - g and sum(girls) == g and boys[3] + girls[3] == e:
                found.add(boys[1] + girls[1])
    return found.pop() if len(found) == 1 else None

