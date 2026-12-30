"""ข้อ 18 — 486 times 37.

``check`` finds the digits one by one; h is the hundreds digit of the first number."""
PARAMS = {'h': 4}
ANSWER = 41
VARIANTS = [{'h': 3}]


def solve(h=4):
    found = set()
    for a in range(100 * h + 80, 100 * h + 90):
        for b in range(1, 10):
            one, two, three = str(7 * a), str(a * b), str(a * (10 * b + 7))
            if len(one) == 4 and one[3] == '2' and len(two) == 4 and two[0] == '1' and two[3] == '8' and len(three) == 5 and three[0] == '1' and three[3:] == '82':
                found.add(a % 10 + b + sum(map(int, one[:3] + two[1:3] + three[1:3])))
    assert len(found) == 1
    return found.pop()


def check(h=4):
    # 7 · unit ends in 2, so the unit is 6; 6 · b ends in 8 and the second line lies below 2,000
    a = 100 * h + 86
    b = next(b for b in range(1, 10) if 6 * b % 10 == 8 and 1000 <= a * b < 2000)
    digits = lambda n: sum(int(x) for x in str(n))
    assert (a * b * 10 + 7 * a) % 100 == 82
    return 6 + b + digits(7 * a) - 2 + digits(a * b) - 9 + digits(a * b * 10 + 7 * a) - 11

