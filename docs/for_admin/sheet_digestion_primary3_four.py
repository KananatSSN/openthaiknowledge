"""Preserving map for the Primary 3 measurement, money and multi-step papers.

Claims every question of the Salesian ป.3 word-problem finals 1/2564 (4339)
and 2/2565 (4345). Each has 20 four-choice items and two fill-ins, numbered
21-22 in the digest. Re-runnable and idempotent.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
write_topic = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_primary1.py')))['write_topic']
A = 'mathematics/level/primary-3/4339-3-2564-1-3.pdf'
B = 'mathematics/level/primary-3/4345-3-2565-2-3.pdf'


def main():
    files, claims = {}, []

    def add(slug, topic, key, sheet, numbers, covered=(), statement=None):
        path = ROOT / f'otk/knowledge/math/primary3-{slug}.json'
        if path not in files:
            raw = json.loads(path.read_text()) if path.exists() else {'units': []}
            files[path] = (topic, raw['units'], 'ป.3')
        units = files[path][1]
        uid = f'math.primary3.{key}'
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

    AS, D, M = ('addition-subtraction', 'การบวกและการลบ'), ('division', 'การหาร'), ('measurement', 'การวัด')
    MO, MS = ('money', 'เงิน'), ('multi-step', 'โจทย์ปัญหาระคน')
    X, V = ('multiplication', 'การคูณ'), ('volume-capacity', 'ปริมาตรและความจุ')

    # 4339: weight and capacity, multiplying and dividing, sentences to stories.
    add(*M, 'weight-estimation-error', A, [1])
    add(*M, 'kg-sum-to-tons', A, [2], ['metric_ton_p3', 'weight_word_problem_p3'],
        'รวมน้ำหนักเป็นกิโลกรัม แล้วเปลี่ยน 1,000 กิโลกรัมเป็น 1 ตัน')
    add(*M, 'khit-gram-kilogram', A, [3])
    add(*M, 'normalize-and-add-weight', A, [4])
    add(*AS, 'subtract-large-stories', A, [5, 9, 10])
    add(*AS, 'add-large-stories', A, [6, 8])
    add(*V, 'litre-ml-difference', A, [7], ['litre_ml_difference_p3'],
        'ลบมิลลิลิตรก่อน ถ้าไม่พอให้กระจาย 1 ลิตรเป็น 1,000 มิลลิลิตร แล้วลบลิตร')
    add(*X, 'equal-group-total', A, [11, 12, 13, 14])
    add(*D, 'pack-count-large', A, [15, 16, 18], ['division_word_problem_p3', 'division_long'],
        'จัดของจำนวนมากเป็นกลุ่มละเท่า ๆ กัน หาจำนวนกลุ่มด้วยการหารยาว')
    add(*D, 'equal-sharing', A, [17, 22])
    add(*MS, 'story-for-sentence', A, [19, 20], ['story_for_sentence_p3'],
        'เลือกโจทย์ที่ใช้การดำเนินการเดียวกับประโยคสัญลักษณ์: × รวมกลุ่มเท่ากัน ÷ แบ่งเท่า ๆ กัน')
    add(*V, 'mixed-capacity-sum', A, [21])

    # 4345: multiplying and dividing money and goods, baht and satang, multi-step stories.
    add(*X, 'equal-group-total', B, [1, 2, 3, 4, 5, 6])
    add(*MO, 'unit-price-from-total', B, [7], ['unit_price_p3'],
        'หาราคาต่อชิ้นโดยนำราคารวมหารด้วยจำนวนชิ้น')
    add(*D, 'pack-count-large', B, [8, 10])
    add(*D, 'per-month-from-period', B, [9], ['per_month_from_period_p3'],
        'เปลี่ยนครึ่งปีเป็น 6 เดือน หรือ 1 สัปดาห์เป็น 7 วัน แล้วหารจำนวนทั้งหมด')
    add(*MO, 'initial-balance', B, [11])
    add(*MO, 'multiply-baht-satang', B, [12])
    add(*MO, 'add-baht-satang', B, [13])
    add(*MO, 'subtract-baht-satang', B, [14, 21], ['subtract_baht_satang_p3'],
        'ลบสตางค์ก่อน ถ้าไม่พอให้กระจาย 1 บาทเป็น 100 สตางค์ แล้วลบบาท')
    add(*MO, 'share-bill-satang', B, [15], ['share_bill_satang_p3'],
        'หารจำนวนเงินที่มีสตางค์ด้วยจำนวนคน เปลี่ยนบาทที่เหลือเป็นสตางค์แล้วหารต่อ')
    add(*MS, 'pack-sales', B, [16, 22])
    add(*MS, 'unit-price-from-balance', B, [17])
    add(*X, 'multiplicative-comparison', B, [18])
    add(*AS, 'income-then-expense', B, [19])
    add(*MS, 'packs-items-price', B, [20], ['packs_items_price_p3'],
        'หาจำนวนชิ้นทั้งหมดด้วยการคูณจำนวนห่อกับจำนวนต่อห่อ แล้วคูณด้วยราคาต่อชิ้น')

    assert len(claims) == len(set(claims)) == 44
    assert set(claims) == {(s, n) for s in (A, B) for n in range(1, 23)}
    for path, (topic, units, level) in files.items():
        write_topic(path, topic, units, level)


if __name__ == '__main__':
    main()
