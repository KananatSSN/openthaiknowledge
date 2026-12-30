"""Write ``sheet.json`` for the TEDET mathematics papers of ป.3 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_p3_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level'
# bank number -> year of the test
PAPERS = {2664: '2557', 2662: '2558', 2660: '2559', 2654: '2562 All Star', 2640: '2568', 2638: '2569', 10629: '2560', 11368: '2561', 10801: '2562 All Thailand', 10954: '2563', 10129: '2564', 11119: '2565'}
# papers with a printed answer key
KEYED = set()
# (bank number, item) -> how the item is read
NOTES = {
    (10954, 28): 'ผ่านเมืองหรือบ้านซ้ำได้ แต่เส้นทางที่ถูกที่สุดผ่านแต่ละเมืองเพียงครั้งเดียว',
    (10129, 29): 'นับกระเบื้องที่อยู่ในช่องว่างระหว่างกระเบื้องแถวใหญ่ด้วย รูปที่ 1 จึงใช้ 5 แผ่น',
    (11119, 21): 'นับรูปสี่เหลี่ยมมุมฉากทุกขนาดที่ด้านทั้งสี่อยู่บนเส้นที่ขีดไว้',
    (10629, 12): 'ชิ้นตรงกลางสองชิ้นเป็นรูปห้าเหลี่ยม จึงไม่นับเป็นรูปสี่เหลี่ยม',
    (10629, 29): 'รอบพิเศษคือ 2 ครั้งที่ได้อันดับที่ 1 เท่านั้น อีก 6 ครั้งเป็นรอบทั่วไป',
    (11368, 7): 'วันศุกร์สุดท้ายของเดือน เพราะสัปดาห์ที่เริ่มวันที่ 26 ไม่มีวันศุกร์ในเดือนนี้',
    (11368, 17): 'หัวแมวต่อได้ด้วยรูปสามเหลี่ยม 2 ชิ้นกับรูปสี่เหลี่ยมขนมเปียกปูนมุม 30 องศา 2 ชิ้น มากกว่าการใช้รูปสี่เหลี่ยมจัตุรัส',
    (10801, 21): 'นับจุด A ด้วย เพราะการพลิกตามด้าน BC หรือ EF ทำให้ A อยู่มุมบนซ้ายเหมือนเดิม',
    (2654, 24): 'นับเศษส่วนที่เขียนต่างกันเป็นคนละจำนวน แม้มีค่าเท่ากัน (3/15, 7/35 และ 1/5)',
    (2640, 17): 'รูปสี่เหลี่ยมจัตุรัสสูงไม่เท่ากับด้านของรูปสี่เหลี่ยมผืนผ้า จึงประกอบเป็นปริซึมสามเหลี่ยมไม่ได้',
    (2638, 3): 'วงกลมแบ่งเป็นสามส่วนที่มีพื้นที่ไม่เท่ากัน จึงไม่นับ',
    (2638, 22): 'ต้องได้มากกว่า 1,000 คะแนน คือ 1,001 คะแนนขึ้นไป',
    (2664, 26): 'ส่วน ⓐ มีจุดกึ่งกลางของกระดาษ จึงคลี่ได้รูปสี่เหลี่ยมจัตุรัสที่มีรอยพับตามแนวทแยงทั้งสองเส้น',
    (2660, 19): 'สุนัขกระโดดข้ามสิ่งขีดขวางแต่ละชิ้นหนึ่งครั้ง และกระโดดในแนวทแยงได้',
    (2660, 25): 'ที่นั่งริมทางเดินที่ขึ้นต้นด้วย 3 คือ 35 และ 36 แต่ 36 อยู่ซ้ายสุดจึงไม่มีที่นั่งเยื้องไปทางซ้าย',
    (2660, 29): 'ถนนเส้นประคิดเวลาสองเท่าเฉพาะช่วงที่เดินทางในชั่วโมงเร่งด่วน (เริ่ม 17:50 น.)',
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
        'title': f'TEDET คณิตศาสตร์ ป.3 ปี {PAPERS[number]}',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ป.3',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
