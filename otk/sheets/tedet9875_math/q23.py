"""ข้อ 23 — C = 5; B = 2 with A = 8, and B = 6 with A = 1, 4, 7.

``check`` goes through all six-digit numbers of this form; m is the 3."""
PARAMS = {'m': 3}
ANSWER = 4
VARIANTS = [{'m': 9}]


def solve(m=3):
    return sum(int(f'{a}{b}{c}{c}{b}{a}') % m == 0 and (1001 * b + 110 * c) % 4 == 0 and c == 5 for a in range(1, 10) for b in range(1, 10) for c in range(1, 10) if len({a, b, c}) == 3)


def check(m=3):
    found = 0
    for n in range(100, 1000):
        a, b, c = str(n)
        whole = int(a + b + c + c + b + a)
        if a != b and b != c and a != c and b != '0' and c != '0' and whole % m == 0 and int(b + c + c + b) % 4 == 0 and int(c + c) % 5 == 0:
            found += 1
    return found

