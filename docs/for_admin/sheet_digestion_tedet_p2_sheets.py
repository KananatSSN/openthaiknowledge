"""Write ``sheet.json`` for the TEDET mathematics papers of ป.2 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_p2_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level'
# bank number -> year of the test
PAPERS = {2636: '2557', 2634: '2558', 2632: '2559', 2630: '2560', 2628: '2561',
          2626: '2562 All Star', 2623: '2562', 2621: '2563', 2619: '2564', 2617: '2565',
          2615: '2566', 2613: '2567', 2611: '2568', 2609: '2569'}
# papers with a printed answer key
KEYED = set()
# (bank number, item) -> how the item is read
NOTES = {
    (2613, 12): 'บล็อกในตำแหน่งที่มองไม่เห็นถูกกำหนดได้แบบเดียวจากหน้าที่มองเห็น จึงมี B 7 บล็อก และ A 10 บล็อก',
    (2613, 23): 'ทีมที่ชนะในวันหนึ่งแข่งขันได้อีกครั้งเร็วที่สุดในอีกสองวันถัดไป',
    (2611, 5): 'น้ำองุ่นสูงประมาณครึ่งหนึ่งของน้ำส้ม จึงตรงกับตัวเลือกที่ 1 มากกว่าตัวเลือกที่ 5',
    (2611, 30): 'ผลลัพธ์ครั้งที่ 1 คือผลบวกของเลขโดดเพียงครั้งเดียว',
    (2626, 19): 'นับรูปสี่เหลี่ยมคางหมูที่เกิดจากช่องสี่เหลี่ยมกับรูปสามเหลี่ยมด้านข้างด้วย',
    (2626, 30): 'การเดินทางสิ้นสุดเมื่อถึงฝั่งครั้งแรก',
    (2623, 4): 'ลูกหินหนึ่งลูกทำให้ระดับน้ำสูงขึ้นหนึ่งขีด ตามรูปตัวอย่าง',
    (2621, 29): 'ไม่จำเป็นต้องใช้เงินครบทั้งสามชนิดในแต่ละวิธี',
    (2636, 28): 'หาค่ามากที่สุดของ □ เมื่อเลือก △ เป็นจำนวนใดก็ได้ตั้งแต่ 5 ถึง 9',
    (2632, 13): 'เลือกรูปที่ส่วนแรเงาไม่ซ้อนทับกัน (รูปที่ 1, 3 และ 4 แรเงาครบเช่นกันแต่มีส่วนที่ทับกัน)',
    (2632, 29): 'ทางเดินมีแนวตั้ง 4 ทาง และแนวนอน 3 ทาง รวมทางสั้นระหว่างชั้นกลางสองชั้น',
    (2628, 9): 'นับกล่องที่อยู่หลังกองสูงด้วย ซึ่งเห็นเพียงขอบด้านบน',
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
        'title': f'TEDET คณิตศาสตร์ ป.2 ปี {PAPERS[number]}',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ป.2',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
