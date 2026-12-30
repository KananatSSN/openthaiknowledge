"""Write ``sheet.json`` for the TEDET mathematics papers of ป.4 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_p4_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level'
# bank number -> year of the test
PAPERS = {2691: '2557', 2689: '2558', 2687: '2559', 2681: '2562 All Star', 2668: '2568', 2666: '2569', 10422: '2560',
          10254: '2561', 9510: '2562 All Thailand', 9951: '2563', 10397: '2564', 10652: '2565', 10253: '2566', 11021: '2567'}
# papers with a printed answer key
KEYED = set()
# (bank number, item) -> how the item is read
NOTES = {
    (10253, 20): 'ความกว้างของช่องไม่รวมเส้นแบ่ง จึงยาวรวม 60 x 230 + 61 x 20 เซนติเมตร และหารได้ลงตัวพอดี',
    (10253, 22): 'นับการพลิกและหมุนทั้งรูปเป็นวิธีเดียวกัน ตามตัวอย่าง 4 วิธีของการแบ่งเป็น 4 รูป',
    (11021, 7): 'อ่านมาตรวัดได้ 6.3 และ 9.7 ลิตร',
    (11021, 13): 'อ่านหน้าปัดได้ 3.1 และ 2.7 กิโลกรัม',
    (9951, 12): 'นับรูปสี่เหลี่ยมมุมฉากทุกขนาด รวมทั้งรูปที่ต่อจากหลายแถว',
    (9951, 28): 'ห่างจากตำแหน่งเริ่มต้นได้ทั้งข้างหน้าและข้างหลัง',
    (10397, 29): 'หลังสลับแล้วยังเป็นจำนวนเก้าหลัก B จึงไม่เป็น 0',
    (10652, 6): 'สามแถวที่หายไปคือแถวที่ขาด 2, 1 และ 1 ช่องทางขวา',
    (10652, 17): 'พลิกป้ายไฟลงด้านล่างคือการสลับบนกับล่าง',
    (10422, 5): 'นับรูปที่ซ้อนทับกันบางส่วนด้วย',
    (10422, 14): 'ยางยืดคล้องรอบตะปูให้รูปสี่เหลี่ยมนูนเท่านั้น',
    (10254, 16): 'เผื่อเวลานอกของทั้งสองทีม ทีมละ 3 ครั้ง รวม 6 นาที',
    (10254, 22): 'เจหยุดพักที่ชั้น 2 ถึงชั้น 14 รวม 13 ครั้ง ไม่นับเมื่อถึงชั้น 15 แล้ว',
    (10254, 25): 'นับรูปที่ได้จากเส้นรอบนอก โดยไม่ดูว่ารอยต่ออยู่ที่ใด',
    (10254, 29): 'ทุกปีมี 365 วันตามที่โจทย์กำหนด ไม่นับวันที่ 29 กุมภาพันธ์',
    (9510, 30): 'อารีย์เลือกอย่างแรกในลำดับที่กำหนดซึ่งไม่ซ้ำกับที่เพิ่งออกไป',
    (2681, 12): 'ผู้ชายทุกคนกล่าวสวัสดีกับผู้หญิงทุกคน รวมทั้งคู่ของตนเอง คู่ละ 1 ครั้ง',
    (2681, 15): 'กำไรคิดจากเงินที่ขายได้ทั้งหมดหักต้นทุนของแตงโมทั้ง 700 ผล รวมผลที่แจก',
    (2681, 26): 'ตัดตามส่วนของเส้นตรงระหว่างจุดได้ทุกแนว รวมทั้งแนวเฉียง',
    (2668, 26): 'นับการอ่านจากด้านหลังเมื่อพับช่องริมทั้งสองไปด้านหลังด้วย จึงได้ 69 อีกหนึ่งจำนวน',
    (2666, 10): 'ทรงสี่เหลี่ยมมุมฉากในรูปลึก 3 ลูก ไม่ใช่ลูกบาศก์ 5 × 5 × 5',
    (2691, 29): 'นับรูปสามเหลี่ยมด้านเท่าเป็นรูปสามเหลี่ยมหน้าจั่วด้วย',
    (2689, 12): 'สถานีอยู่ระหว่างดาวทั้งสอง จึงไม่นับที่ดาวอังคารและดาวเสาร์',
    (2689, 17): 'ⓐ คือมุม BCD ที่อยู่ด้านนอกของรูปตามที่เขียนไว้ใต้จุด C',
    (2687, 14): 'คำว่าอยู่ระหว่างไม่รวมจำนวนที่กำหนดให้',
    (2687, 27): 'รูปมองจากด้านบน แสงสะท้อนกระจก 6 บาน (จำนวนคู่) ข้อความจึงไม่กลับด้าน',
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
        'title': f'TEDET คณิตศาสตร์ ป.4 ปี {PAPERS[number]}',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ป.4',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
