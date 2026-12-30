"""Write ``sheet.json`` for the Thailand Mathematics Contest (TMC) papers of ม.4 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tmc_m4_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-4'
# bank number -> (contest, academic year)
PAPERS = {8057: (1, 2553), 8041: (2, 2554), 8049: (3, 2555), 7981: (8, 2563), 8001: (9, 2564), 7991: (10, 2565),
          8011: (11, 2566), 8031: (13, 2568)}
# papers with a printed key
KEYED = {8001, 8031}
# (bank number, item) -> how the item is read
NOTES = {
    (8057, 29): 'ไม่มีจุดบนวงรีที่ PF₁ : PF₂ = 2 : 1 แต่เส้นรอบรูปเท่ากันทุกจุดของวงรี',
    (8041, 8): 'นับความสัมพันธ์ว่าง (r₂ และ r₄) เป็นฟังก์ชันด้วย',
    (7981, 18): 'อ่าน "ความยาวโฟกัส" เป็นระยะระหว่างโฟกัสทั้งสอง (2c)',
    (7991, 27): 'ใช้เฉพาะ x ที่สอดคล้องสำหรับฟังก์ชันคู่ f ทุกฟังก์ชัน คือ x = ±(x + 1)/(x + 2)',
    (7991, 29): 'ถือว่าแกนของวงรีอยู่บนแกนพิกัด (ถ้าวงรีเอียงได้ ค่ามากที่สุดคือ 15)',
    (8011, 22): 'อ่านตัวเลือก B ว่า (2, 0) เป็นโฟกัสจุดหนึ่งของ H (อีกจุดคือ (−2, 0))',
    (8031, 3): 'เฉลยท้ายเอกสารให้ 11 แต่ผลคูณที่ได้คือตัวหารทั้ง 15 ตัวของ 144',
    (8031, 7): 'เฉลยท้ายเอกสารให้ 1 กรณี แต่มีสองกรณี คือ q จริง r เท็จ และ p เป็นจริงหรือเท็จก็ได้',
    (8031, 11): 'เฉลยท้ายเอกสารตรงกัน แต่ไม่มีจุดบนไฮเพอร์โบลาที่ห่างจากโฟกัสเพียง 3 หน่วย คำตอบได้จากบทนิยามเท่านั้น',
    (8031, 24): 'ตัวเลือก D ในต้นฉบับพิมพ์ 71 แทน 7; เฉลยท้ายเอกสารคือ D',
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
        'title': 'การแข่งขันคณิตศาสตร์ประเทศไทย (TMC) ครั้งที่ {} ม.4 พ.ศ. {}'.format(*PAPERS[number]),
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.4',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
