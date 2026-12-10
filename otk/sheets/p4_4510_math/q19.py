"""ข้อ 19 — 165° + 45° = 210°, which is between 180° and 360°: a reflex angle, มุมกลับ (option 4).

The answer is the kind of the angle a + b. ``check`` classifies by how many right angles fit in it."""

PARAMS = {'a': 165, 'b': 45}
ANSWER = "มุมกลับ"
VARIANTS = [{'b': 15}, {'a': 45}, {'a': 30, 'b': 60}]


def solve(a=165, b=45):
    x = a + b
    if x < 90:
        return "มุมแหลม"
    if x == 90:
        return "มุมฉาก"
    if x < 180:
        return "มุมป้าน"
    if x == 180:
        return "มุมตรง"
    return "มุมกลับ" if x < 360 else None


def check(a=165, b=45):
    x = a + b
    if not 0 < x < 360:
        return None
    if x % 90 == 0:
        return {1: "มุมฉาก", 2: "มุมตรง"}.get(x // 90, "มุมกลับ")
    return ["มุมแหลม", "มุมป้าน", "มุมกลับ", "มุมกลับ"][x // 90]
