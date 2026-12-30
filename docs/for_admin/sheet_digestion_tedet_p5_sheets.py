"""Write ``sheet.json`` for the TEDET mathematics papers of ป.5 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_p5_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level'
# bank number -> year of the test
PAPERS = {2719: '2557', 2717: '2558', 2715: '2559', 2709: '2562 All Star', 2695: '2568', 2693: '2569', 9609: '2560', 11105: '2561', 11091: '2562 All Thailand', 10983: '2563', 11166: '2564', 9976: '2565', 10770: '2566', 9494: '2567'}
# papers with a printed answer key
KEYED = set()
# (bank number, item) -> how the item is read
NOTES = {
    (10770, 3): 'ต้องติดกระดาษครบ 8 หน้าของปริซึมพอดีในห้องสุดท้ายก่อนถึงทางออก',
    (9494, 4): 'กระดาษสองแผ่นที่มุมล่างเห็นเพียงบางส่วน ตำแหน่งของแผ่นได้จากความยาวด้านที่เท่ากันทุกแผ่น',
    (9494, 28): 'ตำแหน่งของจุดยอดบนด้านไม่ได้กำหนด แต่พื้นที่เท่ากันไม่ว่าจุดจะอยู่ที่ใด',
    (10983, 24): 'รูปที่วางต่อกันต้องมีด้านร่วมกันอย่างน้อยหนึ่งด้านยาว 1 เซนติเมตร',
    (10983, 27): 'บัตรจุดทศนิยมคั่นอยู่ระหว่างบัตรสองใบ ถือว่าบัตรสองใบนั้นไม่ได้วางติดกัน',
    (9976, 6): 'นับมุมที่เส้นสองเส้นทำกันที่ดาวแต่ละดวง รวมทั้งมุมทั้งสองข้างของด้ามที่ดาวซึ่งมีเส้น 3 เส้น',
    (9976, 28): 'นาฬิกาแสดงเวลาแบบ 24 ชั่วโมง เลข 1 ในกระจกเงายังเป็นเลข 1',
    (9609, 10): 'นับมุมฉากที่อยู่ระหว่างเส้นสองเส้นทุกมุม เหมือนตัวอย่างรูปสี่เหลี่ยมจัตุรัสที่นับได้ 8 มุม',
    (9609, 21): 'ลูกบาศก์ด้านหลังของตัวเลือก 4 ถูกบังบางส่วน แต่ตัวเลือกนี้มีลูกบาศก์ 6 ลูกอยู่ในทรง 2 × 2 × 2 จึงไม่ใช่บล็อก C',
    (11105, 26): 'นับค่าของระยะห่างที่ต่างกันจากเส้นขนานทุกคู่ในทุกทิศทาง',
    (11091, 29): 'รูปที่เท่ากันทุกประการนับเป็นหนึ่งรูป แต่รูปที่คล้ายกันและมีขนาดต่างกันนับแยกกัน',
    (11091, 30): 'ถ่ายของรวมรถระหว่างทางได้ และค่าผ่านทางคิดเฉพาะรถที่มีของ',
    (2709, 27): 'นับรูปหลายเหลี่ยมทุกแบบที่ไม่ตัดตัวเอง รวมทั้งรูปเว้าอย่างในตัวอย่างที่ 2',
    (2709, 29): 'ตามตัวอย่าง รูปที่อยู่ติดกันร่วมกันที่จุดยอดจุดเดียวต่อเนื่องกันไป ไม่จำเป็นต้องสัมผัสกันครบทุกคู่',
    (2695, 17): 'ข้อความ C ไม่ถูกต้อง เพราะต้องมียอดขายมากกว่า 211.8 ล้านเครื่อง',
    (2695, 19): 'จำนวนคละที่มากสุดคือ 75 2/3 และที่น้อยสุดคือ 2 3/75 ผลต่างของผลบวกจึงเป็น 0',
    (2695, 30): 'เลขโดดทั้งสามตัวต่างกัน และภาพสะท้อนของเลข 1 นับเป็นเลข 1',
    (2719, 26): 'ส่วนของเส้นตรงที่อยู่บนเส้นตรงเดียวกันไม่นับว่าขนานกัน',
    (2719, 29): 'ทั้งสองกล่องต้องมีลูกแก้ว',
    (2717, 17): 'วางกระเบื้องให้ด้านที่ยาวเท่ากันชิดกันพอดี',
    (2715, 14): 'นับแบบของสัญลักษณ์ในตาราง 8 แบบ ไม่ได้นับจำนวนครั้งที่ปรากฏบนแผนที่',
    (2715, 26): 'รูปคลี่ที่มีช่องร่วมกันนับแยกกัน',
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
        'title': f'TEDET คณิตศาสตร์ ป.5 ปี {PAPERS[number]}',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ป.5',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
