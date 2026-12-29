"""ข้อ 3 — Options 2–5 join two statements with ถ้า…แล้ว, และ, หรือ and ก็ต่อเมื่อ; option 1 is the simple one.

The answer lists the simple statements by number. ``check`` splits at the connectives."""
import re

OPTIONS = ('ภาคตะวันออกของประเทศไทยมีพรมแดนติดกับประเทศกัมพูชา', 'ถ้าแดดออกแล้วมานะจะออกไปวิ่ง',
           '√5 เป็นจำนวนตรรกยะ และ 2 เป็นจำนวนคู่', 'มานีทำการบ้านหรือวีระไม่ไปโรงเรียน',
           'อำนาจชกมวยก็ต่อเมื่อเดชาไม่เล่นปิงปอง')
PARAMS = {'options': OPTIONS}
ANSWER = '1'
VARIANTS = [{'options': OPTIONS[1:] + OPTIONS[:1]}, {'options': (*OPTIONS[1:3], '2 เป็นจำนวนคู่', OPTIONS[0])}]


def solve(options=OPTIONS):
    words = ('ถ้า', 'และ', 'หรือ', 'ก็ต่อเมื่อ')
    return ', '.join(str(i) for i, o in enumerate(options, 1) if not any(w in o for w in words))


def check(options=OPTIONS):
    parts = [re.split('^ถ้า|แล้ว|และ|หรือ|ก็ต่อเมื่อ', o) for o in options]
    return ', '.join(str(i) for i, p in enumerate(parts, 1) if len([x for x in p if x.strip()]) == 1)
