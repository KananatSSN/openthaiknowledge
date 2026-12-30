"""Write ``sheet.json`` for the Thailand Mathematics Contest (TMC) papers of ม.3 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tmc_m3_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-3'
# bank number -> (contest, academic year)
PAPERS = {8056: (1, 2553), 8040: (2, 2554), 8048: (3, 2555), 7980: (8, 2563), 8000: (9, 2564), 7990: (10, 2565),
          8010: (11, 2566), 8030: (13, 2568)}
# papers with a printed key
KEYED = {8000, 8030}
# (bank number, item) -> how the item is read
NOTES = {
    (8056, 2): 'ตัวเลือก ข (n = 2012, k = 1277) และ ง (n = 2011, k = 2554) ถูกทั้งสองข้อ',
    (8056, 12): 'ตัวเลือก ข และ ง เป็นจริงทั้งสองข้อ',
    (8056, 17): 'ไม่มีตัวเลือกที่ถูกตามที่พิมพ์; ตัวเลือก จ พิมพ์ตัวส่วน 32 แทน 16',
    (8056, 21): 'ตัวเลือก ก และ ง เป็นจริงทั้งสองข้อ',
    (8056, 27): 'ใช้รากอย่างง่าย 80√15 แม้ ห.ร.ม. ของ 80 และ 15 คือ 5 (ถ้ายึด ห.ร.ม. = 1 จะเขียนได้หลายแบบ เช่น 16√375)',
    (8056, 30): 'เงื่อนไข 2 และ 5 บังคับให้ H = 8 แต่ไม่มีผลคูณของสามจำนวนเรียงติดกันที่มีหลักสิบเป็น 8 จึงไม่มีคำตอบ',
    (8048, 2): 'อ่าน a และ b เป็นค่าของ x สองค่าที่สอดคล้องกับสมการ',
    (7980, 14): 'ไม่มีตัวเลือกที่ถูกตามที่พิมพ์; ตัวเลือก D พิมพ์ตัวส่วน 4 แทน 2',
    (8000, 8): 'เฉลยท้ายเอกสารให้ 2 (ตัวเลือก C) แต่มีสามค่า เพราะ Q(509) ไม่รวม 509',
    (8000, 20): 'เฉลยท้ายเอกสารให้ 1 (ตัวเลือก A) แต่ p = 3, 5, 17, 41, 47 ใช้ได้ทุกจำนวน คำตอบคือตัวเลือก E',
    (7990, 11): 'ตวงโดยเทน้ำออกได้ (64 + 32 − 1); ถ้าใช้แต่ละใบตวงได้ครั้งเดียวโดยไม่เทออกต้องใช้หกใบ',
    (8030, 19): 'เฉลยท้ายเอกสารให้ 3025 แต่เมื่อ y < 55 ตามที่พิมพ์ 3630, 8250 และ 41580 ก็เป็นไปไม่ได้',
    (8030, 23): 'เฉลยท้ายเอกสารให้ 13 (21 × 55) แต่ 26 × 64 = 1664 ให้ผลบวก 18 ซึ่งไม่มีในตัวเลือก',
    (8030, 25): 'เฉลยท้ายเอกสารให้ 355 แต่ 184 + 89 + 86 = 359',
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
        'title': 'การแข่งขันคณิตศาสตร์ประเทศไทย (TMC) ครั้งที่ {} ม.3 พ.ศ. {}'.format(*PAPERS[number]),
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.3',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
