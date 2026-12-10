"""ข้อ 2 — term 20 of the first series ends in the digit of 25, so a = 5; term 50 of the second has 100 digits alternating 6, 7 from
the left, so its billions digit (10th from the right) is 6; 5⁶ = 15625 has tens digit 2.

The answer is the tens digit of aᵇ. ``check`` builds the numbers as strings."""

PARAMS = {'t1': 20, 't2': 50, 'place': 10}
ANSWER = 2
VARIANTS = [{'t1': 13}, {'place': 9}, {'t1': 22, 't2': 40, 'place': 7}]
NOTE = 'Term n of the first series is read as the numbers n to n + 5 written in a row.'


def solve(t1=20, t2=50, place=10):
    a = (t1 + 5) % 10
    b = 7 if place % 2 == 1 else 6     # from the right: 7, 6, 7, 6, ...
    return pow(a, b) // 10 % 10


def check(t1=20, t2=50, place=10):
    s1 = "".join(str(k) for k in range(t1, t1 + 6))
    a = int(s1[-1])
    s2 = "67" * t2
    b = int(s2[-place])
    return int(str(a ** b).rjust(2, "0")[-2])
