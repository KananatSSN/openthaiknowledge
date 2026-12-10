"""ข้อ 19 — eight odd numbers add to an even number, and 20 is even, so the sum (84) is even (option 2).

The answer is "จำนวนคู่" or "จำนวนคี่". ``solve`` adds and tests; ``check`` counts the odd terms (an even count of odd terms gives an even sum)."""

PARAMS = {'xs': [1, 3, 5, 7, 9, 11, 13, 15, 20]}
ANSWER = "จำนวนคู่"
VARIANTS = [{'xs': [1, 3, 5, 7, 9, 11, 13, 20]}, {'xs': [2, 4, 6]}, {'xs': [1, 3, 5, 8]}]


def solve(xs=[1, 3, 5, 7, 9, 11, 13, 15, 20]):
    return 'จำนวนคู่' if sum(xs) % 2 == 0 else 'จำนวนคี่'


def check(xs=[1, 3, 5, 7, 9, 11, 13, 15, 20]):
    odd = sum(1 for x in xs if x % 2)
    return 'จำนวนคู่' if odd % 2 == 0 else 'จำนวนคี่'
