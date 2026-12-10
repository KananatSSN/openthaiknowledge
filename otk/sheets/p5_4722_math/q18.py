"""ข้อ 18 — football has 56 + 14 = 70 entrants, the most (option 4).

The answer is the sport with the most boys + girls. ``check`` compares each sport's total with every other."""

PARAMS = {'sports': ['เทนนิส', 'ปิงปอง', 'ว่ายน้ำ', 'ฟุตบอล'], 'boys': [45, 23, 19, 56], 'girls': [22, 33, 27, 14]}
ANSWER = "ฟุตบอล"
VARIANTS = [{'boys': [55, 23, 19, 56]}, {'girls': [22, 53, 27, 14]}, {'boys': [10, 20, 30, 15], 'girls': [5, 5, 5, 25]}]


def solve(sports=['เทนนิส', 'ปิงปอง', 'ว่ายน้ำ', 'ฟุตบอล'], boys=[45, 23, 19, 56], girls=[22, 33, 27, 14]):
    t = [b + g for b, g in zip(boys, girls)]
    return sports[t.index(max(t))]


def check(sports=['เทนนิส', 'ปิงปอง', 'ว่ายน้ำ', 'ฟุตบอล'], boys=[45, 23, 19, 56], girls=[22, 33, 27, 14]):
    for i, s in enumerate(sports):
        if all(boys[i] + girls[i] >= boys[j] + girls[j] for j in range(len(sports))):
            return s
    return None
