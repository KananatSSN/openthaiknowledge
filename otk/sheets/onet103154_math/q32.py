"""ข้อ 32 — A frequency table, a stem-and-leaf plot and a histogram group the data; a list of all observations shows the spread least clearly.

``asked`` is 'น้อยที่สุด' or 'จัดกลุ่ม' (which ones group the data). ``check`` counts what the reader must look at for 200 values."""
from random import Random

NAMES = ('ตารางแจกแจงความถี่', 'แผนภาพต้น-ใบ', 'ฮิสโทแกรม', 'การแสดงค่าสังเกตทุกค่า')
PARAMS = {'asked': 'น้อยที่สุด'}
ANSWER = 'การแสดงค่าสังเกตทุกค่า'
VARIANTS = [{'asked': 'จัดกลุ่ม'}]


def solve(asked='น้อยที่สุด'):
    grouped = dict(zip(NAMES, (True, True, True, False)))
    return ', '.join(n for n, g in grouped.items() if g == (asked == 'จัดกลุ่ม'))


def check(asked='น้อยที่สุด'):
    data = [Random(1).randint(20, 99) for _ in range(200)]
    classes = len({v // 10 for v in data})
    rows = dict(zip(NAMES, (classes, classes, classes, len(data))))      # lines, stems, bars, separate values
    return ', '.join(n for n in NAMES if (rows[n] == max(rows.values())) == (asked == 'น้อยที่สุด'))
