"""Write ``sheet.json`` for the Thailand Mathematics Contest (TMC) papers of ม.1 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tmc_m1_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-1'
# bank number -> (contest, academic year)
PAPERS = {8054: (1, 2553), 8038: (2, 2554), 8046: (3, 2555), 7978: (8, 2563), 7998: (9, 2564), 7988: (10, 2565),
          8008: (11, 2566), 8028: (13, 2568)}
# papers with a printed key
KEYED = {7998, 8028}
# (bank number, item) -> how the item is read
NOTES = {
    (8054, 9): 'ไม่มีตัวเลือกที่ถูกตามที่พิมพ์; อัตราส่วนมุมเล็กต่อมุมใหญ่คือ 3 : 7 ตัวเลือก จ พิมพ์สลับเป็น 7 : 3',
    (8054, 10): 'ตัวอย่างในต้นฉบับ [6/7] = 1 พิมพ์ผิด ควรเป็น 0 จึงไม่ได้คัดลอกมา',
    (8054, 12): 'ถูกสองตัวเลือก: 5! + 1 = 11² และ 7! + 1 = 71²',
    (8054, 30): 'เงื่อนไข 2 และ 5 บังคับให้ H = 8 แต่ไม่มีผลคูณของสามจำนวนเรียงติดกันที่มีหลักสิบเป็น 8 จึงไม่มีคำตอบ',
    (8038, 13): 'ตัวเลือก จ กล่าวถึง x เท่านั้น (x = 12) โจทย์ถามค่าของ x + y จึงตอบ ง',
    (8046, 27): 'นับจำนวนเต็มลบด้วย เพราะโจทย์กำหนดเพียงว่าเป็นจำนวนเต็ม',
    (7978, 22): 'วันที่ 13 ธันวาคม 2019 ก็เป็นวันศุกร์ แต่ไม่มีในตัวเลือก',
    (7998, 8): 'เฉลยท้ายเอกสารให้ 12 (ตัวเลือก E) แต่ 2564 = 2² × 641 มีตัวหาร 3 × 2 = 6 จำนวน คำตอบคือตัวเลือก B',
    (7998, 17): 'โจทย์ไม่ได้กำหนดความยาวช่อง; ถ้าพื้นที่ของช่องเล็กเป็นจำนวนเต็ม T = 529 ซึ่งตรงกับเฉลยท้ายเอกสาร (ตัวเลือก C)',
    (7998, 24): 'ถูกสองตัวเลือก: หยิบ 3 ก้านเหลือ 2018 หรือหยิบ 5 ก้านเหลือ 2016 ผู้เล่นคนถัดไปแพ้ทั้งคู่; เฉลยท้ายเอกสารให้ 3 เท่านั้น',
    (8008, 20): 'ตัวเลือก E ในต้นฉบับพิมพ์ว่า "จาก A-E" ควรเป็น "จาก A-D"',
    (8008, 21): 'ถูกสองตัวเลือก: 2 × 5 × 7 × 31 = 2170 (ผลบวก 45) และ 2 × 5 × 19 × 23 = 4370 (ผลบวก 49)',
    (8028, 30): 'ต้นฉบับพิมพ์ "ทั้งหมดกี่ค่า" แล้วถามค่าสูงสุดของ n; อ่านว่า n คือจำนวนค่าของคะแนน ตรงกับเฉลยท้ายเอกสาร',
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
        'title': 'การแข่งขันคณิตศาสตร์ประเทศไทย (TMC) ครั้งที่ {} ม.1 พ.ศ. {}'.format(*PAPERS[number]),
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.1',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
