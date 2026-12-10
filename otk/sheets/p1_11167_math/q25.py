"""ข้อ 25 — in a row of three where the orange and the mangosteen are not side by side, they take the ends and the rambutan is in the middle (option 3).

The answer is the fruit in the middle of every order that keeps the two apart. ``check`` tries all orders."""

PARAMS = {'fruits': ['ส้ม', 'มังคุด', 'เงาะ'], 'apart': ('ส้ม', 'มังคุด')}
ANSWER = "เงาะ"
VARIANTS = [{'apart': ('ส้ม', 'เงาะ')}, {'apart': ('มังคุด', 'เงาะ')}, {'fruits': ['ส้ม', 'เงาะ', 'มังคุด']}]


def solve(fruits=['ส้ม', 'มังคุด', 'เงาะ'], apart=('ส้ม', 'มังคุด')):
    return [f for f in fruits if f not in apart][0]


def check(fruits=['ส้ม', 'มังคุด', 'เงาะ'], apart=('ส้ม', 'มังคุด')):
    from itertools import permutations
    mids = {o[1] for o in permutations(fruits) if abs(o.index(apart[0]) - o.index(apart[1])) > 1}
    return mids.pop() if len(mids) == 1 else None
