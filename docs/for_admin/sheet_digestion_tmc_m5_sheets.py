"""Write ``sheet.json`` for the Thailand Mathematics Contest (TMC) papers of ม.5 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tmc_m5_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-5'
# bank number -> (contest, academic year)
PAPERS = {8058: (1, 2553), 8042: (2, 2554), 8050: (3, 2555), 7982: (8, 2563), 8002: (9, 2564), 7992: (10, 2565),
          8012: (11, 2566), 8032: (13, 2568)}
# papers with a printed key
KEYED = {8002, 8032}
# (bank number, item) -> how the item is read
NOTES = {
    (8042, 5): 'ถือว่าเวกเตอร์ศูนย์ตั้งฉากกับทุกเวกเตอร์',
    (8042, 24): 'สุ่ม a และ b จากเลขโดดทั้งสิบตัว',
    (8042, 30): 'นับลูกบาศก์ที่หมุนแล้วไม่เหมือนกัน (ถ้าแยกหน้าทั้งหกได้ 4080 วิธี)',
    (8050, 22): 'ข้อมูลตามโจทย์เกิดขึ้นจริงไม่ได้ถ้าจำนวนข้อเป็นจำนวนเต็ม แต่ข้อความขึ้นกับค่าสถิติเท่านั้น',
    (7982, 15): 'ไม่มีสามเหลี่ยมจริงที่สอดคล้องกับผลบวกทั้งสอง คำตอบได้จากการคำนวณตามสูตร',
    (7982, 24): 'นับได้ 15 พหุนาม (11 พหุนามถ้ารากทั้งสี่ต่างกันหมด) ไม่ตรงกับตัวเลือกใด',
    (8002, 5): 'เฉลยท้ายเอกสารให้ {−4, 0} แต่ a = −4 ให้มุม 120° จึงเหลือ a = 0 เท่านั้น ไม่ตรงกับตัวเลือกใด',
    (8002, 18): 'ต้นฉบับพิมพ์ P(A ∩ C) = 0.3 เป็น P(A ∩ B) ซึ่งขัดกับ P(A ∪ B) = 0.8; เฉลยท้ายเอกสารตรงกับการอ่านนี้',
    (8002, 20): 'เฉลยท้ายเอกสารให้ 854 ซึ่งเป็นจำนวนกำลังที่เป็นจำนวนจริง ผลบวกตามโจทย์คือ 1709',
    (7992, 14): 'ไม่มีลำดับของจำนวนเต็มบวกตามโจทย์ แต่ a₈ มากที่สุดสำหรับทุก 0 < a₁ < 1',
    (7992, 16): 'ตัวเลือก B และ E เป็นนิพจน์เดียวกัน',
    (8012, 19): 'แก้ตามที่พิมพ์ คือ Im(z − 5) = Im z',
    (8032, 9): 'เฉลยท้ายเอกสารให้ [−π/2, 1] แต่ arcsin x นิยามเฉพาะบน [−1, 1]',
}


def build(number):
    sheet_id = f'tmc{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'{number}-*.pdf')
    rel = pdf.relative_to(base.BANK).as_posix()
    digest = json.loads((base.BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = base.ROOT / 'otk' / 'sheets' / sheet_id
    topics, items = base.topics_by_tag(), []
    for it in digest['items']:
        n = it['number']
        choices = '  '.join(f'({k}) {v}' for k, v in it.get('choices', {}).items())
        source = 'ต้นฉบับไม่มีเฉลย คำตอบได้จากตัวแก้และการตรวจอิสระ'
        if number in KEYED:
            source = 'คำตอบได้จากตัวแก้และการตรวจอิสระ' if (number, n) in NOTES else 'เฉลยท้ายเอกสารตรงกับตัวแก้'
        if (number, n) in NOTES:
            source += '; ' + NOTES[number, n]
        items.append({
            'number': n,
            'solver': f'q{n:02d}',
            'title': base.title_of(pkg / f'q{n:02d}.py', n),
            'source': it['stem'] + ('\n' + choices if choices else ''),
            'page': it['pages'][0] if it.get('pages') else 0,
            'figure': 'อ่านค่าจากรูปหรือตาราง; ดู docstring ของตัวแก้' if it.get('figure') else '',
            'figure_asset': '',
            'topic': topics[it['tag']],
            'answer': str(importlib.import_module(f'otk.sheets.{sheet_id}.q{n:02d}').ANSWER),
            'generator': '',
            'note': source,
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': 'การแข่งขันคณิตศาสตร์ประเทศไทย (TMC) ครั้งที่ {} ม.5 พ.ศ. {}'.format(*PAPERS[number]),
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.5',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
