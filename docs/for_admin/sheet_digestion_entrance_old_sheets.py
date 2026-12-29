"""Write ``sheet.json`` for the old Entrance mathematics sheets (re-runnable).

Solvers: ``otk/sheets/entrance<bank number>_math/qNN.py``. The rest of each record comes from the bank digest, the
solver's docstring (title) and the unit that claims the item's tag (topic), as in ``sheet_digestion_onet_m6_sheets.py``.
The bank holds no key for these papers, so every answer rests on its solver and the solver's separate check.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_entrance_old_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-6'
# bank number -> (paper, sitting)
PAPERS = {15359: (1, 'มี.ค. 2548'), 15374: (2, 'มี.ค. 2548'), 15360: (1, 'ต.ค. 2547'), 15375: (2, 'ต.ค. 2547'),
          15361: (1, 'มี.ค. 2547'), 15376: (2, 'มี.ค. 2547'), 15362: (1, 'ต.ค. 2546'), 15377: (2, 'ต.ค. 2546')}
NUMBER = 'โจทย์ถามว่าข้อความในตัวเลือกใดผิดหรือถูก คำตอบบันทึกเป็นหมายเลขตัวเลือก'
EXTRA = {
    (15359, 11): NUMBER,
    (15359, 12): NUMBER,
    (15359, 18): 'ต้นฉบับพิมพ์สมการใน ก. ขาด "= 0"; ฉบับเรียบเรียงใหม่เติมให้',
    (15359, 20): 'คำตอบบันทึกเป็นเลขชี้กำลังของ 10',
    (15359, 23): NUMBER,
    (15359, 24): NUMBER,
    (15359, 29): 'คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (15359, 31): 'ตีความ "เมื่อ m เป็นจำนวนคี่" ว่า f(2) เป็นจำนวนคี่ใดก็ได้',
    (15359, 35): 'ความสูงของแท่งอ่านจากฮิสโทแกรม; คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (15374, 15): NUMBER,
    (15374, 17): 'คำตอบบันทึกเป็นจำนวนเท่าของ π',
    (15374, 24): 'คำตอบบันทึกเป็นค่า det(A)',
    (15374, 31): 'โจทย์ไม่ได้บอกโอกาสที่แต่ละคนตอบรับ ตัวแก้ใช้ 1/2 เท่ากันทุกคนและเป็นอิสระต่อกัน',
    (15374, 34): 'ใช้ตำแหน่งเปอร์เซ็นไทล์ k(n + 1)/100',
    (15360, 11): NUMBER + '; ตัวเลือก 2 ใช้ข้อความตามฉบับสแกน 19969 (ค.ร.น.) เพราะฉบับเรียบเรียงใหม่พิมพ์เป็น ห.ร.ม.',
    (15360, 12): NUMBER,
    (15360, 22): 'คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (15360, 23): 'คำตอบบันทึกเป็นค่า 5^(a + b)',
    (15360, 25): 'คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (15360, 29): 'ส่วนเบี่ยงเบนมาตรฐานหารด้วย n',
    (15360, 30): 'คำตอบบันทึกเป็น "ความชัน, ระยะตัดแกน Y"',
    (15375, 4): 'ใช้ค่าคงตัวเดียวกันทั้งสองข้างของ x = 0 ตามที่โจทย์ตั้งใจ',
    (15375, 6): 'ความแปรปรวนหารด้วย n',
    (15375, 22): 'คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (15375, 29): 'คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (15375, 31): 'คำตอบบันทึกเป็นจำนวนเท่าของ π',
    (15361, 9): 'คำตอบบันทึกเป็นค่า x',
    (15361, 10): 'คำตอบบันทึกเป็นเซตที่โจทย์ถาม',
    (15361, 12): NUMBER,
    (15361, 21): 'คำตอบบันทึกเป็นค่า a',
    (15361, 27): 'คำตอบบันทึกเป็น "a, b"',
    (15361, 34): 'ใช้ตำแหน่งควอร์ไทล์ r(n + 1)/4',
    (15361, 35): 'คำตอบบันทึกเป็น "a, b (ร้อยละ)"',
    (15376, 11): 'คำตอบบันทึกเป็น "g(m), g(n)"',
    (15376, 13): NUMBER,
    (15376, 14): NUMBER,
    (15376, 15): NUMBER,
    (15376, 18): NUMBER,
    (15376, 23): 'คำตอบบันทึกเป็นสัมประสิทธิ์ของ x และ y',
    (15376, 32): NUMBER,
    (15376, 34): 'ตัวเลขในโจทย์ขัดกันเอง (ส่วนเบี่ยงเบนเฉลี่ย 14.4 มากกว่าส่วนเบี่ยงเบนมาตรฐาน 3 ไม่ได้) '
                 'คำตอบใช้เพียงว่าค่าเฉลี่ยเท่ากับ 14.4/1.2 = 12',
    (15362, 11): NUMBER,
    (15362, 16): 'พาราโบลาที่พิมพ์ y = 1 − 8(x − 2)² ไม่ให้ตัวเลือกใดถูก ทั้งในต้นฉบับและฉบับเรียบเรียงใหม่; คำตอบใช้ (x − 2)² = −8(y − 1) '
                 'และตัวเลือก 3 เป็น (−1, −1) ตามฉบับสแกน 19938 (ฉบับเรียบเรียงใหม่พิมพ์ (−1, 1)); คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (15362, 19): 'คำตอบบันทึกเป็นเซต T',
    (15362, 22): 'คำตอบบันทึกเป็นค่า a',
    (15362, 34): 'คำตอบบันทึกเป็นอายุต่ำสุดและสูงสุด',
    (15377, 9): NUMBER,
    (15377, 13): NUMBER,
    (15377, 20): 'คำตอบบันทึกเป็นจุดศูนย์กลาง (x, y) และรัศมีกำลังสอง',
    (15377, 21): 'คำตอบบันทึกเป็น "a², b²"',
    (15377, 26): NUMBER,
    (15377, 32): 'ใช้ตำแหน่งควอร์ไทล์ r(n + 1)/4',
}


def build(number):
    paper, sitting = PAPERS[number]
    sheet_id = f'entrance{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'{number}-*.pdf')
    rel = pdf.relative_to(base.BANK).as_posix()
    digest = json.loads((base.BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = base.ROOT / 'otk' / 'sheets' / sheet_id
    topics, items = base.topics_by_tag(), []
    for it in digest['items']:
        n = it['number']
        choices = '  '.join(f'({k}) {v}' for k, v in it.get('choices', {}).items())
        extra = f'; {EXTRA[number, n]}' if (number, n) in EXTRA else ''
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
            'note': 'ไม่มีเฉลยพิมพ์ในคลัง คำตอบมาจากตัวแก้และการตรวจแยก' + extra,
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': f'Entrance คณิตศาสตร์ {paper} ({sitting}) ฉบับเรียบเรียงใหม่โดย PhetCH',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.6',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
