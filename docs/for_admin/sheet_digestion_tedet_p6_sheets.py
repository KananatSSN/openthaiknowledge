"""Write ``sheet.json`` for the TEDET mathematics papers of ป.6 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_p6_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level'
# bank number -> year of the test
PAPERS = {22087: '2557', 22088: '2558', 22089: '2559', 2737: '2562 All Star', 22098: '2568', 2721: '2569'}
# papers with a printed answer key
KEYED = set()
# (bank number, item) -> how the item is read
NOTES = {
    (2737, 5): 'ทั้ง AB และ BA เป็นจำนวนที่มีสองหลัก',
    (2737, 18): 'แบบที่เป็นภาพสะท้อนกันนับเป็นแบบเดียวกัน ถ้านับเฉพาะการหมุนจะได้ 6 แบบ',
    (2737, 20): 'หน้าที่ติดกันของลูกเต๋าสองลูกอยู่ด้านในและไม่ได้อยู่ในรูปคลี่ จึงไม่นับ',
    (2737, 22): 'สะท้อนข้ามเส้นตรงใดก็ได้ในรูป ไม่จำเป็นต้องเป็นเส้นที่อยู่ติดกับรูปสามเหลี่ยมนั้น',
    (2737, 24): 'กระดาษสองแผ่นสัมผัสกันที่ด้านร่วมด้านเดียวเท่านั้น และพลิกกระดาษได้',
    (22098, 28): 'การซื้อครั้งแรกตอนเริ่มเลี้ยงนับเป็นครั้งที่หนึ่ง ถ้าไม่นับจะได้ 616 วัน',
    (22087, 14): 'หาความสูงจากพื้นที่ของรูปสามเหลี่ยม BCE',
    (22087, 20): 'ส่วนที่ตัดออกยาวตลอดความลึก 12 cm',
    (22089, 15): 'สระน้ำปิดทางแยก 6 จุดทางซ้ายบนเส้นที่ 3 และ 4 นับจากล่างโดยเส้นล่างสุดเป็นเส้นที่ 0',
    (22089, 30): 'ใต้ลูกบาศก์ชั้นบนต้องมีลูกบาศก์ ไม่มีช่องว่าง ถ้ายอมให้มีช่องว่างใต้บล็อกคู่จะได้ 32 วิธี',
}


def build(number):
    sheet_id = f'tedet{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'secondary-*/{number}-*.pdf')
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
        'title': f'TEDET คณิตศาสตร์ ป.6 ปี {PAPERS[number]}',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ป.6',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
