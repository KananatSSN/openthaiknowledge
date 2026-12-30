"""ข้อ 17 — 14, 24, 14, 41, 31, 13.

``check`` keeps the two digits apart; s lists the sensors (+ up, - down, x swap)."""
PARAMS = {'s': '++-x-x'}
ANSWER = 13
VARIANTS = [{'s': '+++x-x'}]


def solve(s='++-x-x'):
    v = 4
    for ch in s:
        v = {'+': v + 10, '-': v - 10, 'x': v % 10 * 10 + v // 10}[ch]
    return v


def check(s='++-x-x'):
    tens, ones = 0, 4
    for ch in s:
        if ch == 'x':
            tens, ones = ones, tens
        else:
            tens += 1 if ch == '+' else -1
    return 10 * tens + ones

