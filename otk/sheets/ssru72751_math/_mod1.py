"""ข้อ 4.2: addition mod 1 on [0, 1)."""


def op(x, y):
    s = x + y
    return s if s < 1 else s - 1
