"""Preserving map for four Salesian concept papers (ฉบับที่ 2 ความเข้าใจ).

Claims every question of the ป.1 finals 1/2563 (3988 and 3991: numbers to 20,
sentences and stories, shapes) and the ป.4 finals 2/2563 (4504: time, a train
timetable and two-step sentences; 4507: kinds of fraction and decimals). Each
has 20 multiple-choice items. Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-1/3988-1-2563-1-2.pdf'
B = 'mathematics/level/primary-1/3991-1-2563-1-2.pdf'
C = 'mathematics/level/primary-4/4504-4-2563-2-2.pdf'
D = 'mathematics/level/primary-4/4507-4-2563-2-2.pdf'


def main():
    files, claims = {}, []

    def add(grade, slug, topic, key, sheet, numbers, covered=(), statement=None):
        path = ROOT / f'otk/knowledge/math/primary{grade}-{slug}.json'
        if path not in files:
            raw = json.loads(path.read_text()) if path.exists() else {'units': []}
            files[path] = (topic, raw['units'], f'ป.{grade}')
        units = files[path][1]
        uid = f'math.primary{grade}.{key}'
        target = next((u for u in units if u['id'] == uid), None)
        if target is None:
            assert statement, uid
            target = dict(id=uid, kind='procedure', title=statement, statement=statement,
                          steps=['อ่านข้อมูลและเงื่อนไขที่กำหนด', statement, 'ตรวจทุกตัวเลือกและหน่วย'],
                          sources=[], covered_by=[])
            units.append(target)
        for n in numbers:
            source = {'sheet': sheet, 'item': n}
            claims.append((sheet, n))
            if source not in target['sources']:
                target['sources'].append(source)
        for k in covered:
            if 'math.' + k not in target['covered_by']:
                target['covered_by'].append('math.' + k)

    W1, C1, N1 = (1, 'word-problems', 'โจทย์ปัญหา'), (1, 'counting', 'การนับ'), (1, 'comparing-numbers', 'การเปรียบเทียบ')
    S1, SO1 = (1, 'plane-shapes', 'เรขาคณิต 2 มิติ'), (1, 'solids', 'เรขาคณิต 3 มิติ')
    T4, M4 = (4, 'time', 'เวลา'), (4, 'multi-step', 'โจทย์ปัญหาระคน')
    F4, DE4 = (4, 'fractions', 'เศษส่วน'), (4, 'decimals', 'ทศนิยม')

    # 3988: sentences and stories, numbers to 20, shapes in objects.
    add(*W1, 'sentence-to-story', A, [1, 3, 13, 14, 17, 18])
    add(*W1, 'story-to-sentence', A, [2, 4, 11, 12, 15, 16])
    add(*C1, 'picture-thai-cardinality', A, [5])
    add(*C1, 'expanded-form-judgement', A, [6, 10])
    add(*C1, 'digit-place-value', A, [7, 8])
    add(*N1, 'numeric-comparison', A, [9])
    add(*S1, 'shape-in-object', A, [19], ['shape_objects_p1'],
        'มองหาส่วนประกอบของสิ่งของที่เป็นรูปเรขาคณิต เช่น วงกลม สามเหลี่ยม สี่เหลี่ยม')
    add(*SO1, 'cylinder-object', A, [20])

    # 3991: order and position, numbers to 10, sentences and stories, shapes.
    add(*C1, 'ordinal-picture', B, [1, 2])
    add(*N1, 'numeric-comparison', B, [3, 8])
    add(*N1, 'compare-sums', B, [4])
    add(*C1, 'picture-thai-cardinality', B, [5, 6, 7])
    add(*N1, 'ordering', B, [9, 10])
    add(*W1, 'sentence-to-story', B, [11, 12, 15, 16])
    add(*W1, 'story-to-sentence', B, [13, 14, 17, 18])
    add(*S1, 'shape-identification', B, [19])
    add(*SO1, 'solid-identification', B, [20], ['solid_picture_p1'],
        'บอกชื่อรูปเรขาคณิตสามมิติจากภาพ เช่น กรวย ทรงกระบอก ทรงกลม')

    # 4504: time, a train timetable, then two-step sentences and stories.
    add(*T4, 'days-weeks-sentence', C, [1], ['days_to_weeks_p4'],
        'เปลี่ยนวันเป็นสัปดาห์และวันโดยหารด้วย 7 เศษคือจำนวนวันที่เหลือ')
    add(*T4, 'end-time-after-duration', C, [2])
    add(*T4, 'before-noon', C, [3], ['clock_period_to_24h_p2'],
        'เวลาก่อนเที่ยงวันคือเวลาตั้งแต่ 0.00 น. ถึงก่อน 12.00 น.')
    add(*T4, 'approximate-months-days', C, [4])
    add(*T4, 'mixed-unit-duration-statement', C, [5, 6], ['longest_duration_p4', 'time_units_p4'],
        'เปลี่ยนอายุหรือระยะเวลาเป็นหน่วยเดียวกัน (เดือน หรือ นาที) แล้วจึงเปรียบเทียบ')
    add(*T4, 'train-timetable', C, [7, 8, 9, 10], ['train_timetable_p4'],
        'อ่านตารางเวลาเดินรถไฟ: จับแถวสถานีกับคอลัมน์ขบวนรถ เครื่องหมาย - คือไม่จอด')
    add(*M4, 'related-story-for-sentence', C, [11, 12, 13, 20])
    add(*M4, 'two-step-story-sentence', C, [14, 15, 16, 17, 18, 19], ['two_step_sentence_p4'],
        'เขียนประโยคสัญลักษณ์สองขั้นตอนจากโจทย์ โดยใส่วงเล็บรอบขั้นที่ทำก่อน')

    # 4507: kinds of fraction, then reading and ordering decimals.
    add(*F4, 'fraction-kinds', D, [1, 2, 7], ['fraction_kinds_p4'],
        'เศษส่วนแท้มีตัวเศษน้อยกว่าตัวส่วน เศษเกินมีตัวเศษมากกว่าหรือเท่ากับตัวส่วน')
    add(*F4, 'improper-mixed', D, [3, 6, 8], ['improper_mixed_p4'],
        'เปลี่ยนเศษเกินเป็นจำนวนคละโดยหาร และเปลี่ยนจำนวนคละเป็นเศษเกินโดยคูณแล้วบวก')
    add(*F4, 'equivalent-lowest-terms', D, [4, 5], ['equivalent_missing_p4', 'reduce_fraction'],
        'ทำเศษส่วนให้เป็นเศษส่วนอย่างต่ำโดยหารทั้งตัวเศษและตัวส่วนด้วยจำนวนเดียวกัน')
    add(*F4, 'compare-order-fractions', D, [9, 10], ['compare_fractions_multiple_p4'],
        'ทำตัวส่วนให้เท่ากันแล้วเปรียบเทียบหรือเรียงลำดับตัวเศษ')
    add(*DE4, 'decimal-reading', D, [11, 12, 13], ['decimal_reading_p4'],
        'อ่านทศนิยมโดยอ่านจำนวนนับหน้าจุด แล้วอ่านเลขโดดหลังจุดทีละตัว')
    add(*DE4, 'decimal-place-value', D, [14, 15, 18], ['decimal_place_value'],
        'บอกหลักและค่าของเลขโดดในทศนิยม และเขียนทศนิยมในรูปกระจาย')
    add(*DE4, 'decimal-order', D, [16, 17, 19, 20], ['decimal_compare_p4', 'decimal_between_p4'],
        'เปรียบเทียบทศนิยมทีละหลักจากซ้ายไปขวา ศูนย์ท้ายทศนิยมไม่เปลี่ยนค่า')

    assert len(claims) == len(set(claims)) == 80
    assert set(claims) == {(s, n) for s in (A, B, C, D) for n in range(1, 21)}
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
