"""Idempotently map the reviewed TPhO 2567 Z-pinch wave."""

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "physics/level/upper-secondary/posn-physics/tpho-67-physics/TPhO2024_Theory_Question.pdf"
UNITS = [
    (
        "internal-field",
        (12,),
        "สนามภายในกระแสสม่ำเสมอ",
        "ลำยาวรัศมี a กระแสรวม I กระจายสม่ำเสมอมี Ienc=Ir²/a² และ B=mu0 I r/(2pi a²) ภายใน r≤a; สนามที่แกนเป็นศูนย์",
    ),
    (
        "cell-force",
        (13,),
        "แรงบีบแม่เหล็กต่อเซลล์พลาสมา",
        "เซลล์เล็กมี dV=r dtheta dr dell, dI=I r dtheta dr/(pi a²); dF=dI dell B=mu0 I² r² dr dtheta dell/(2pi²a⁴) ชี้เข้าแกนจาก J×B",
    ),
    (
        "pressure-gradient",
        (14, 15),
        "สมดุลกราเดียนต์ความดันพลาสมา",
        "พิกัด r ชี้ออก ให้ dp/dr=-JB=-beta I²r/a⁴ โดย beta=mu0/(2pi²); C=beta I²/a⁴ เป็นสัมประสิทธิ์ของ -r",
    ),
    (
        "profile",
        (16,),
        "โปรไฟล์ความดันที่ขอบเป็นศูนย์",
        "p(a)=0 และ dp/dr=-mu0 I²r/(2pi²a⁴) ให้ p(r)=mu0 I²(a²-r²)/(4pi²a⁴)",
    ),
    (
        "volume-mean",
        (17,),
        "ค่าเฉลี่ยความดันเชิงปริมาตร",
        "ใช้ dV=2pi r ell dr ให้ mean(p)=mu0 I²/(8pi²a²)=p(0)/2; ไม่ใช่ค่าเฉลี่ยตาม dr อย่างเดียว",
    ),
    (
        "classical-barrier",
        (18,),
        "เกณฑ์อุณหภูมิแบบกำแพงคูลอมบ์",
        "ในแบบจำลองที่กำหนดให้ผลรวมพลังงานจลน์เฉลี่ยของนิวเคลียสสองตัว 3kT เท่ากับ e²/(4pi eps0 s) จะได้ T=e²/(12pi eps0 k s); เป็นเกณฑ์ประมาณที่กำหนด ไม่ใช่เงื่อนไขฟิวชันสากล",
    ),
    (
        "thermal-pressure",
        (19,),
        "ความดันเฉลี่ยของพลาสมาไฮโดรเจน",
        "พลาสมาไฮโดรเจนแตกตัวสมบูรณ์และเป็นกลางมีจำนวนไอออนเท่าอิเล็กตรอน; mean(p)=2lambda_e kT/(pi a²) เมื่อ lambda_e ใช้หน่วยต่อเมตร; cm^-1 ต้องคูณ 100",
    ),
    (
        "balance-current",
        (20,),
        "กระแสสมดุลความดันเฉลี่ย",
        "สมดุล mu0 I²/(8pi²a²)=2lambda_e kT/(pi a²) ให้ I=sqrt(16pi lambda_e kT/mu0); กระแสไม่ขึ้นกับรัศมีเมื่อกำหนด lambda_e และ T",
    ),
]


def main():
    path = ROOT / "otk/knowledge/physics/z-pinch-equilibrium.json"
    data = (
        json.loads(path.read_text())
        if path.exists()
        else dict(subject="ฟิสิกส์", topic="สมดุลพลาสมาแบบแซดพินช์", level="โอลิมปิก (สอวน.)", units=[])
    )
    byid = {u["id"]: u for u in data["units"]}
    for suffix, numbers, title, statement in UNITS:
        uid = "phys.z_pinch." + suffix.replace("-", "_")
        if uid not in byid:
            unit = dict(
                id=uid,
                kind="procedure",
                title=title,
                statement=statement,
                steps=[
                    "ระบุเงื่อนไขกระแสสม่ำเสมอและทิศพิกัด",
                    "ใช้กฎแอมแปร์ สมดุลแรง หรือค่าเฉลี่ยเชิงปริมาตร พร้อมตรวจหน่วย",
                ],
                sources=[],
                covered_by=[],
            )
            data["units"].append(unit)
            byid[uid] = unit
        unit = byid[uid]
        for n in numbers:
            source = dict(sheet=SOURCE, item=n)
            if source not in unit["sources"]:
                unit["sources"].append(source)
            key = f"phys.tpho2567_q{n:02}"
            if key not in unit["covered_by"]:
                unit["covered_by"].append(key)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
