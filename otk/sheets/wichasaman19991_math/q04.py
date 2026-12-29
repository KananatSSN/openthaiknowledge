"""ข้อ 4 — Reading and TV are true, so จี๊ด sleeps, โต้ง does not play (the ↔ is false), and จี๊ด must sing.

``s2``–``s4`` are the values of statements 2–4 (statement 1 is true). The answer lists the options that
must hold. ``check`` runs through all 32 assignments."""
from itertools import product

PARAMS = {'s2': True, 's3': True, 's4': False}
ANSWER = 'จี๊ดร้องเพลงเป็นจริง'
VARIANTS = [{'s4': True}, {'s2': False}, {'s3': False}]
LABELS = ('โต้งอ่านหนังสือเป็นเท็จ', 'โต้งเล่นเกมเป็นจริง', 'แต๋วดูทีวีเป็นเท็จ',
          'จี๊ดนอนหลับเป็นเท็จ', 'จี๊ดร้องเพลงเป็นจริง')


def solve(s2=True, s3=True, s4=False):
    sleeps, plays = s2, s4                       # read and TV are both true
    sings = s3 and not plays                     # forced only when the game cannot carry the "or"
    return '; '.join(o for o, t in zip(LABELS, (False, plays, False, not sleeps, sings)) if t) or 'ไม่มี'


def check(s2=True, s3=True, s4=False):
    fits = [(read, play, tv, sleep, sing) for read, play, tv, sleep, sing in product((True, False), repeat=5)
            if (read and tv) and (not read or sleep) == s2 and (sing or play) == s3 and (tv == play) == s4]
    must = [not any(f[0] for f in fits), all(f[1] for f in fits), not any(f[2] for f in fits),
            not any(f[3] for f in fits), all(f[4] for f in fits)]
    return '; '.join(o for o, t in zip(LABELS, must) if t and fits) or 'ไม่มี'
