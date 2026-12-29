"""ข้อ 17 — The times fall from 0.42 s to 0.25 s as sleep grows from 1 to 9 hours: more sleep, quicker response.

``times`` are read from the scatter plot. ``check`` uses the sign of the regression slope."""

PARAMS = {'times': (0.42, 0.39, 0.36, 0.33, 0.30, 0.28, 0.26, 0.25, 0.25)}
ANSWER = 'ยิ่งนอนมากขึ้น ยิ่งตอบสนองเร็วขึ้น'
VARIANTS = [{'times': (0.25, 0.25, 0.26, 0.28, 0.30, 0.33, 0.36, 0.39, 0.42)}, {'times': (0.3,) * 9}]
TEXT = {-1: 'ยิ่งนอนมากขึ้น ยิ่งตอบสนองเร็วขึ้น', 0: 'ชั่วโมงการนอนไม่มีผลต่อเวลาที่ใช้ในการตอบสนอง',
        1: 'ยิ่งนอนมากขึ้น ยิ่งตอบสนองช้าลง'}


def solve(times=(0.42, 0.39, 0.36, 0.33, 0.30, 0.28, 0.26, 0.25, 0.25)):
    steps = [b - a for a, b in zip(times, times[1:])]
    if all(s == 0 for s in steps):
        return TEXT[0]
    assert all(s <= 0 for s in steps) or all(s >= 0 for s in steps)
    return TEXT[-1 if times[-1] < times[0] else 1]


def check(times=(0.42, 0.39, 0.36, 0.33, 0.30, 0.28, 0.26, 0.25, 0.25)):
    slope = round(sum((h - 5) * t for h, t in enumerate(times, 1)), 9)
    return TEXT[(slope > 0) - (slope < 0)]
