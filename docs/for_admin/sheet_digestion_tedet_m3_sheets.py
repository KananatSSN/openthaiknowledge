"""Write ``sheet.json`` for the TEDET mathematics papers of ม.3 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_m3_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-3'
# bank number -> year of the test
PAPERS = {2607: '2557', 2605: '2558', 2603: '2559', 9889: '2560', 9914: '2561', 2597: '2562 รอบ All Star',
          10823: '2562', 9716: '2563', 10723: '2564', 10088: '2565', 9515: '2566', 10571: '2567', 2583: '2568', 2581: '2569'}
# papers with a printed answer key
KEYED = set()
# (bank number, item) -> how the item is read
NOTES = {
    (2607, 28): 'อ่านว่าลูกบอลสีขาวลูกที่สี่ได้จากการหยิบครั้งที่ 8 หรือหลังจากนั้น',
    (2603, 5): 'ทาสีผนังและหลังคา ไม่รวมพื้น',
    (2603, 14): 'ประทัดดอกแรกของทั้งสามคนดังพร้อมกันเมื่อเริ่มจุด และเสียงที่ดังพร้อมกันนับเป็นหนึ่งครั้ง',
    (9914, 8): 'ช่องแต่ละช่องมีตัวอักษรกำกับ แบบที่หมุนทับกันได้จึงนับเป็นคนละแบบ',
    (10723, 18): 'ทาสีผิวด้านนอกทั้งหมดรวมทั้งด้านล่างที่วางบนพื้น',
    (9515, 14): 'ความยาวที่โจทย์ให้ทำให้ AB = BC + CA รูปสามเหลี่ยมจึงแบน แต่อัตราส่วนยังให้คำตอบเดียว',
    (2581, 20): 'จุดยอด A, B, C เรียงทวนเข็มนาฬิกาตามรูปปกติ',
    (2581, 23): 'การ์ด 10 ใบที่เหลือให้แก่ C ซึ่งเป็นคนสุดท้ายของรอบ',
    (2581, 27): 'รูปสามเหลี่ยมด้านเท่า 7-7-7 นับเป็นรูปสามเหลี่ยมหน้าจั่ว',
}


def build(number):
    sheet_id = f'tedet{number}_math'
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
        'title': f'TEDET คณิตศาสตร์ ม.3 ปี {PAPERS[number]}',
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
