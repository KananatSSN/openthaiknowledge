"""Idempotently map the reviewed TPhO 2567 properties-of-matter wave."""

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "physics/level/upper-secondary/posn-physics/tpho-67-physics/TPhO2024_Theory_Question.pdf"
UNITS = [
    (
        "confined_kinetic",
        (21,),
        "พลังงานจลน์จากการกักขังแบบเดอบรอยล์",
        "อนุภาคมวล m กักขังในทรงกลมรัศมี r โดยกำหนด lambda=eta r จาก p=h/lambda ได้ Ek=h²/(2m eta² r²)",
    ),
    (
        "confined_total_energy",
        (22,),
        "พลังงานรวมของอะตอมไฮโดรเจนแบบกักขัง",
        "โปรตอนหนักมากจึงอยู่นิ่ง E(r)=h²/(2me eta² r²)-e²/(4pi eps0 r) เป็นผลรวมพลังงานจลน์จากการกักขังกับพลังงานศักย์ไฟฟ้า",
    ),
    (
        "energy_minimum_radius",
        (23, 24),
        "รัศมีที่พลังงานรวมต่ำสุดและรัศมีบอร์",
        "dE/dr=0 ให้ rmin=4pi eps0 h²/(eta² me e²); ตั้ง rmin=a0=eps0 h²/(pi me e²) ได้ eta=2pi (ทั่วไป rmin=k a0 ให้ eta=2pi/sqrt(k))",
    ),
    (
        "rydberg_energy",
        (25,),
        "พลังงานริดเบิร์กจากค่าคงตัวมูลฐาน",
        "ที่ eta=2pi พลังงานรวมต่ำสุด Emin=-Ry, Ry=me e⁴/(8 eps0² h²)=e²/(8pi eps0 a0); นิวเคลียสประจุ +Ze ให้ Z² Ry และ |U|=2Ry",
    ),
    (
        "confinement_pressure",
        (26,),
        "ความดันจากการกักขังควอนตัม",
        "Ps=-dEk/dV กับ V=4pi r³/3 และ Ek=h²/(8pi² me r²) ให้ Ps=h²/(16pi³ me r⁵) (เท่ากับ 2Ek/(3V))",
    ),
    (
        "hard_sphere_crystal_density",
        (27, 28),
        "ความหนาแน่นผลึกลูกบอลแข็งแบบลูกบาศก์อย่างง่าย",
        "โมเลกุลเลขมวล A รัศมี R=f a0 ครองลูกบาศก์ด้าน 2R: rho=A mp/(8 f³ a0³) (เท่ากับความหนาแน่นทรงกลมคูณ pi/6); f=1.5A^(1/5) ให้ rho≈0.42 A^(2/5) g/cm³",
    ),
    (
        "latent_heat_in_rydberg",
        (29,),
        "ความร้อนแฝงต่อโมเลกุลในหน่วยริดเบิร์ก",
        "E1=L A mp เป็นพลังงานต่อโมเลกุล; beta=E1/Ry หลังแปลง kJ เป็น J และ J เป็น eV",
    ),
    (
        "maximum_mountain_height",
        (30, 31),
        "ความสูงภูเขาสูงสุดจากการหลอมเหลวที่ฐาน",
        "A mp g H=beta Ry ให้ H=beta Ry/(A mp g); เนื่องจาก beta Ry=L A mp จึงได้ H=L/g (ไม่ขึ้นกับมวลโมเลกุล)",
    ),
    (
        "planet_mountain_scaling",
        (32, 33),
        "ความสูงภูเขาสูงสุดในรูปค่าคงตัวสากลและการเทียบดาวเคราะห์",
        "ดาวเป็นผลึกเดียวกัน M=N mp, R³=6N(f a0)³/(pi A), g=GM/R² ให้ H/a0=(1/8pi)(6/pi)^(2/3) beta f² e²/(N^(1/3) A^(5/3) eps0 G mp²); ดาวสองดวงวัสดุเดียวกันมี H2/H1=(M1/M2)^(1/3)",
    ),
]


def main():
    path = ROOT / "otk/knowledge/physics/matter-from-fundamental-constants.json"
    data = (
        json.loads(path.read_text())
        if path.exists()
        else dict(
            subject="ฟิสิกส์",
            topic="สมบัติของสสารจากค่าคงตัวมูลฐาน",
            level="โอลิมปิก (สอวน.)",
            units=[],
        )
    )
    byid = {u["id"]: u for u in data["units"]}
    for suffix, numbers, title, statement in UNITS:
        uid = "phys.matter_constants." + suffix
        if uid not in byid:
            unit = dict(
                id=uid,
                kind="procedure",
                title=title,
                statement=statement,
                steps=[
                    "เขียนปริมาณที่ต้องการในรูปแบบจำลองที่กำหนด (การกักขัง ผลึก หรือสมดุลพลังงาน)",
                    "แทนค่าคงตัวที่โจทย์ให้ แปลงหน่วย และตรวจขนาดของผลลัพธ์",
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
