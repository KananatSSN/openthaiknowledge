"""ข้อ 36 — First settle what data are needed; how to collect, collecting and how to analyse come after: option 4.

``done`` is the number of steps already taken. The answer names the next one. ``check`` sorts the steps by what each one needs."""
STEPS = ('กำหนดข้อมูลที่จำเป็นต้องใช้', 'เลือกวิธีเก็บรวบรวมข้อมูล', 'เก็บรวบรวมข้อมูล', 'เลือกวิธีวิเคราะห์ข้อมูล')
PARAMS = {'done': 0}
ANSWER = 'กำหนดข้อมูลที่จำเป็นต้องใช้'
VARIANTS = [{'done': 1}, {'done': 2}]


def solve(done=0):
    return STEPS[done]


def check(done=0):
    needs = {'เก็บรวบรวมข้อมูล': {'เลือกวิธีเก็บรวบรวมข้อมูล'}, 'เลือกวิธีวิเคราะห์ข้อมูล': {'เก็บรวบรวมข้อมูล'},
             'เลือกวิธีเก็บรวบรวมข้อมูล': {'กำหนดข้อมูลที่จำเป็นต้องใช้'}, 'กำหนดข้อมูลที่จำเป็นต้องใช้': set()}
    finished = []
    while True:
        ready = next(s for s, before in needs.items() if s not in finished and before <= set(finished))
        if len(finished) == done:
            return ready
        finished.append(ready)
