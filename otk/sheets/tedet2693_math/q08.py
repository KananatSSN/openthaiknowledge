"""ข้อ 8 — Dragonfly, ladybird, butterfly and bee; the beetle is there already.

``check`` sorts by legs and wings; s lists the pictures."""
PARAMS = {'s': ('helicopter', 'magpie', 'dragonfly', 'pig', 'ladybird', 'butterfly', 'ant', 'beetle', 'cat', 'pigeon', 'bee')}
ANSWER = 4
VARIANTS = [{'s': ('helicopter', 'magpie', 'dragonfly', 'pig', 'ladybird', 'ant', 'beetle', 'cat', 'pigeon', 'bee')}]


def solve(s=('helicopter', 'magpie', 'dragonfly', 'pig', 'ladybird', 'butterfly', 'ant', 'beetle', 'cat', 'pigeon', 'bee')):
    fly = {'helicopter', 'magpie', 'dragonfly', 'ladybird', 'butterfly', 'beetle', 'pigeon', 'bee'}
    insect = {'dragonfly', 'ladybird', 'butterfly', 'ant', 'beetle', 'bee'}
    return len(set(s) & fly & insect - {'beetle'})


def check(s=('helicopter', 'magpie', 'dragonfly', 'pig', 'ladybird', 'butterfly', 'ant', 'beetle', 'cat', 'pigeon', 'bee')):
    legs = {'helicopter': 0, 'magpie': 2, 'pigeon': 2, 'pig': 4, 'cat': 4}
    no_wings = ('pig', 'cat', 'ant')
    return sum(legs.get(x, 6) == 6 and x not in no_wings for x in s) - s.count('beetle')

