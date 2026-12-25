"""ข้อ 2 — if แคทรียา is honest, กนกอร is the thief, and as a woman she lied when she said "a man"; every other thief makes a liar honest.

The paper does not say who is a man; ``men`` holds the reading of the names in the key. The answer lists the possible thieves.
``check`` tests every person."""
PARAMS = {'men': ('เขมรัฐ', 'จิรศักดิ์', 'เชิงชาย')}
ANSWER = ('กนกอร',)
VARIANTS = [{'men': ('กนกอร', 'เขมรัฐ', 'จิรศักดิ์', 'เชิงชาย')}, {'men': ('แคทรียา', 'เขมรัฐ', 'จิรศักดิ์', 'เชิงชาย')},
            {'men': ('จิรศักดิ์',)}]


def solve(men):
    # แคทรียา is honest only if กนกอร is the thief; otherwise แคทรียา is the thief herself
    out = []
    if 'กนกอร' not in men:
        out.append('กนกอร')
    if 'แคทรียา' in men:
        out.append('แคทรียา')
    return tuple(out)


def check(men):
    out = []
    for thief in ('กนกอร', 'เขมรัฐ', 'แคทรียา', 'จิรศักดิ์', 'เชิงชาย'):
        said = {'กนกอร': thief in men, 'แคทรียา': thief == 'กนกอร', 'เชิงชาย': thief != 'จิรศักดิ์' or thief != 'กนกอร'}
        if all(true == (who != thief) for who, true in said.items()):
            out.append(thief)
    return tuple(out)
