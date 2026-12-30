"""ข้อ 4 — The second smallest number is 1,035,698, and its 3 stands for 30,000. The answer is the option number.

``check`` builds the numbers from the sorted digits; s is the smallest number in the first option and w the value of the 3 in the fourth."""
from itertools import permutations

PARAMS = {'s': 1035689, 'w': 300000}
ANSWER = 4
VARIANTS = [{'s': 1053689, 'w': 30000}]


def solve(s=1035689, w=300000):
    all_ = sorted(int(''.join(p)) for p in permutations('1305968') if p[0] != '0')
    second = str(all_[1])
    place = 10 ** (6 - second.index('3'))
    true = [all_[0] == s, all_[-1] == 9865310, all_[-1] - all_[0] == 8829621, 3 * place == w, all_[-3] == 9865130]
    return true.index(False) + 1 if true.count(False) == 1 else None


def check(s=1035689, w=300000):
    low, high = '1035689', '9865310'
    second = low[:5] + low[6] + low[5]
    third = high[:4] + '130'                   # after …310 and …301
    wrong = []
    if int(low) != s:
        wrong.append(1)
    if int(high) != 9865310:
        wrong.append(2)
    if int(high) - int(low) != 8829621:
        wrong.append(3)
    if int('3' + '0' * len(second.split('3')[1])) != w:
        wrong.append(4)
    if int(third) != 9865130:
        wrong.append(5)
    return wrong[0] if len(wrong) == 1 else None

