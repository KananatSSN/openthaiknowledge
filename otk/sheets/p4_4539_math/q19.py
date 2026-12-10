"""ข้อ 19 — กานดา and 24 friends are 25 people; (28,750 + 49,250) ÷ 25 = 3,120 baht each (option 1).

The printed key gives option 4, 3,250 baht, which divides by 24 and leaves out กานดา. The answer is (room + food) ÷ (friends + 1). ``check`` shares the bill out one round at a time."""

PARAMS = {'friends': 24, 'room': 28750, 'food': 49250}
ANSWER = 3120
VARIANTS = [{'friends': 19}, {'food': 46250}, {'friends': 9, 'room': 12000, 'food': 18000}]
NOTE = 'The printed key gives 3,250 baht (option 4), dividing by 24 and leaving out กานดา; the 25 people pay 3,120 baht each (option 1).'


def solve(friends=24, room=28750, food=49250):
    q, r = divmod(room + food, friends + 1)
    return q if r == 0 else (room + food) / (friends + 1)


def check(friends=24, room=28750, food=49250):
    left, each = room + food, 0
    while left >= friends + 1:
        left -= friends + 1
        each += 1
    return each if left == 0 else None
