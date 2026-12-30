"""Write ``sheet.json`` for the Thailand Mathematics Contest (TMC) papers of ม.2 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tmc_m2_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-2'
# bank number -> (contest, academic year)
PAPERS = {8055: (1, 2553), 8039: (2, 2554), 8047: (3, 2555), 7979: (8, 2563)}
# papers with a printed key
KEYED = set()
# (bank number, item) -> how the item is read
NOTES = {
    (8055, 6): 'ตัวเลือก ก และ ข มีความหมายเดียวกันและถูกทั้งสองข้อ คำตอบคือจำนวนข้อความที่ถูก',
    (8055, 7): 'ตัวหารเป็นจำนวนเต็มตามนิยามในโจทย์ จึงนับตัวหารที่เป็นลบด้วย',
    (8055, 11): 'AC² เป็น 25 หรือ 97 ก็ได้ แต่มีเพียง 97 ในตัวเลือก',
    (8055, 18): 'ไม่มีตัวเลือกที่ถูกตามที่พิมพ์; AB = 14/5',
    (8055, 23): 'โจทย์ไม่ได้ให้ z₄; ใช้แบบรูป 6, 12, 18, 24',
    (8055, 26): 'รูปเก้าเหลี่ยมในภาพมีด้านไม่เท่ากันทุกด้าน จึงคำนวณตามรูป',
    (8055, 30): 'เงื่อนไข 2 และ 5 บังคับให้ H = 8 แต่ไม่มีผลคูณของสามจำนวนเรียงติดกันที่มีหลักสิบเป็น 8 จึงไม่มีคำตอบ',
    (8039, 24): 'm − n = −2561 ตามที่พิมพ์ ตัวเลือก ข (2561) มีเครื่องหมายต่างกัน จึงตอบ จ',
    (8047, 21): 'พ่ออายุ 64 แม่อายุ 24 ให้ลูกชายอายุ 6 ปี ซึ่งไม่มีในตัวเลือก',
    (8047, 23): 'คิดในระบบจำนวนจริง √a และ √b จึงไม่มีความหมายเมื่อ a, b เป็นลบ',
    (8047, 27): 'นับจำนวนเต็มลบด้วย เพราะโจทย์กำหนดเพียงว่าเป็นจำนวนเต็ม',
    (7979, 25): 'q = 270121581413 ตอบเฉพาะห้าหลักสุดท้ายตามคำชี้แจง',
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
        'title': 'การแข่งขันคณิตศาสตร์ประเทศไทย (TMC) ครั้งที่ {} ม.2 พ.ศ. {}'.format(*PAPERS[number]),
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.2',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
