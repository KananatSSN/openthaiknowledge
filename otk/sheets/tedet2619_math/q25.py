"""ข้อ 25 — Boys 18, 17, 14, 14, 17 and girls 16, 17, 14, 13, 15.

``check`` tries the unknown numbers; t is the 155 children."""
PARAMS = {'t': 155}
ANSWER = 75
VARIANTS = [{'t': 153}]


def solve(t=155):
    girls2 = t - 80 - 16 - 14 - 13 - 15
    boys1 = girls2 + 1
    boys3 = (80 - boys1 - 17 - 17) // 2
    return sum(map(min, zip((boys1, 17, boys3, boys3, 17), (16, girls2, 14, 13, 15))))


def check(t=155):
    for x in range(1, 50):
        for y in range(1, 50):
            boys, girls = (x + 1, 17, y, y, 17), (16, x, 14, 13, 15)
            if sum(boys) == 80 and sum(boys) + sum(girls) == t:
                return sum((b + g - abs(b - g)) // 2 for b, g in zip(boys, girls))
    return None

