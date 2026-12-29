"""ข้อ 17 — Room 1 has 24 marks: mode 82, median 78, Q₃ = 87.75, and 11 marks from 80 up. Room 2's median is 84, so at least
12 of its 24 pass 80: statement 4 is wrong.

``box`` is room 2's plot. The answer lists the wrong statements. ``check`` uses the statistics module and the
smallest and largest number of marks from 80 up that the plot allows."""
import statistics

ROOM1 = (57, 58, 58, 60, 60, 64, 64, 67, 68, 73, 75, 77, 79, 80, 82, 82, 82, 84, 89, 91, 91, 94, 94, 95)
PARAMS = {'box': (63, 71, 84, 91, 97)}
ANSWER = '4'
VARIANTS = [{'box': (63, 75, 82, 91, 97)}, {'box': (40, 50, 60, 70, 78)}]


def solve(box=(63, 71, 84, 91, 97)):
    n = len(ROOM1)
    q3 = ROOM1[17] + 0.75 * (ROOM1[18] - ROOM1[17])                     # place 18.75
    middle = (ROOM1[11] + ROOM1[12]) / 2
    fewer = box[4] < 80 or box[2] < 80 and box[3] < 80                  # under a quarter pass 80
    true = (82 + middle == 160, q3 == 87.75, n / 4 == 6, fewer, box[2] - box[1] > box[3] - box[2])
    return ', '.join(str(i) for i, t in enumerate(true, 1) if not t) or 'ไม่มี'


def check(box=(63, 71, 84, 91, 97)):
    good1 = sum(m >= 80 for m in ROOM1)
    # places 1–6, 7–12, 13–18, 19–24 lie between neighbours of the plot
    least = sum(6 for low in box[:4] if low >= 80)
    most = sum(6 for high in box[1:] if high >= 80)
    assert most < good1 or least >= good1                               # the plot settles statement 4
    wrong = [] if statistics.mode(ROOM1) + statistics.median(ROOM1) == 160 else ['1']
    if statistics.quantiles(ROOM1, n=4)[2] != 87.75:
        wrong.append('2')
    if len(ROOM1) != 24:
        wrong.append('3')
    if most >= good1:
        wrong.append('4')
    if 2 * box[2] <= box[1] + box[3]:
        wrong.append('5')
    return ', '.join(wrong) or 'ไม่มี'
