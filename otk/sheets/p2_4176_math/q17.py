"""ข้อ 17 — vanilla has 2 pictures at 2 pupils each: 4 pupils (option 2).

The answer is pictures × per for the flavour. ``check`` counts pupils picture by picture."""

PARAMS = {'pics': {'ช็อกโกแลต': 7, 'วานิลลา': 2, 'สตรอว์เบอร์รี': 4, 'กะทิ': 1}, 'flavour': 'วานิลลา', 'per': 2}
ANSWER = 4
VARIANTS = [{'flavour': 'ช็อกโกแลต'}, {'per': 3}, {'flavour': 'สตรอว์เบอร์รี', 'per': 5}]


def solve(pics={'ช็อกโกแลต': 7, 'วานิลลา': 2, 'สตรอว์เบอร์รี': 4, 'กะทิ': 1}, flavour='วานิลลา', per=2):
    return pics[flavour] * per


def check(pics={'ช็อกโกแลต': 7, 'วานิลลา': 2, 'สตรอว์เบอร์รี': 4, 'กะทิ': 1}, flavour='วานิลลา', per=2):
    return sum(per for _ in range(pics[flavour]))
