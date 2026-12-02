"""Idempotent knowledge claims for TPhO 2566 theory problem 3."""

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "physics/level/upper-secondary/posn-physics/tpho-66-physics/TPhO2023_Theory_Question.pdf"
UNITS = [
    (
        "classical-density",
        (22,),
        "ความหนาแน่นประจุบนแผ่นโลหะ",
        "n=εrε0V/(ed) คือจำนวนอิเล็กตรอนที่ถ่ายโอนต่อพื้นที่ ละเลยขอบแผ่น",
    ),
    ("standing-wavelength", (24,), "คลื่นนิ่งในกล่องหนึ่งมิติ", "ปลายทั้งสองเป็นบัพ: λj=2a/j โดย j=1,2,…"),
    ("box-energy", (25,), "พลังงานในกล่องหนึ่งมิติ", "pj=hj/(2a), Ej=h²j²/(8ma²) สำหรับกล่องศักย์อนันต์"),
    (
        "pauli-filling",
        (26,),
        "การเติมอิเล็กตรอนสองสปิน",
        "ที่ T=0 K แต่ละระดับรับได้สองตัวต่างสปิน ระดับสูงสุดคือ ceil(N/2)",
    ),
    (
        "box-fermi",
        (27,),
        "พลังงานเฟอร์มีในกล่อง",
        "EF=h²ceil(N/2)²/(8ma²); จำนวนคี่เติมระดับสุดท้ายเพียงหนึ่งตัว",
    ),
    (
        "thermal-resolution",
        (28,),
        "เงื่อนไขแยกระดับพลังงาน",
        "ช่องว่างต่ำสุดคือ E2-E1=3h²/(8ma²); ทุกช่องว่างมากกว่า kBT เมื่อ a<sqrt(3h²/(8mkBT)) โดยขีดแบ่งไม่ใช่ค่าสูงสุดที่ทำให้ strict inequality เป็นจริง",
    ),
    (
        "metal-reference",
        (29,),
        "พลังงานอ้างอิงของโลหะ",
        "ในแบบจำลองที่ละเลยการเปลี่ยนระดับจลน์และเลือกพลังงานจลน์อ้างอิงเป็นศูนย์ Emetal=-eφ; แผ่นโลหะต่อกราวด์มี φ=0 จึง Emetal=0",
    ),
    (
        "electrical-energy",
        (30,),
        "พลังงานไฟฟ้าของอิเล็กตรอนกราฟีน",
        "ศักย์กราฟีนเทียบโลหะต่อกราวด์คือ -ne/CG จึง Uelec=e²n/CG ไม่ใช่พลังงานสะสมเฉลี่ยต่อประจุ",
    ),
    (
        "graphene-density",
        (31, 32),
        "สมดุลพลังงานกราฟีน",
        "e²n/CG+ℏvF√(πn)=eV; n0=ℏ²vF²πCG²/(4e⁴), n=(sqrt(n0+CGV/e)-sqrt(n0))²; ใช้รากบวกและรูปที่หลีกเลี่ยงการลบจำนวนใกล้กัน",
    ),
    (
        "quantum-capacitance",
        (33,),
        "ความจุควอนตัมของกราฟีน",
        "CQ=e²/(dEF/dn)=2e²sqrt(n)/(ℏvF sqrt(π)); 1/Ctot=1/CG+1/CQ",
    ),
    (
        "density-comparison",
        (34,),
        "เปรียบเทียบโลหะและกราฟีน",
        "V>0 ให้ ngraphene<nmetal=CGV/e เพราะต้องใช้พลังงานเฟอร์มีเพิ่ม; เปรียบเทียบด้วยสมดุลพลังงานเดียวกัน",
    ),
]


def main():
    path = ROOT / "otk/knowledge/physics/quantum-capacitance.json"
    data = (
        json.loads(path.read_text())
        if path.exists()
        else dict(subject="ฟิสิกส์", topic="ความจุควอนตัม", level="โอลิมปิก (สอวน.)", units=[])
    )
    units = {u["id"]: u for u in data["units"]}
    for suffix, numbers, title, statement in UNITS:
        uid = "phys.quantum_capacitance." + suffix.replace("-", "_")
        if uid not in units:
            u = dict(
                id=uid,
                kind="procedure",
                title=title,
                statement=statement,
                steps=["ระบุแบบจำลองและจุดอ้างอิงพลังงาน", "ใช้สมดุลพลังงานหรือการเติมสถานะ และตรวจหน่วย"],
                sources=[],
                covered_by=[],
            )
            data["units"].append(u)
            units[uid] = u
        u = units[uid]
        for n in numbers:
            source = dict(sheet=SOURCE, item=n)
            if source not in u["sources"]:
                u["sources"].append(source)
            key = f"phys.tpho2566_q{n:02}"
            if key not in u["covered_by"]:
                u["covered_by"].append(key)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")

    # The existing parallel-plate unit already states C/A=kappa*eps0/d.
    existing_path = ROOT / "otk/knowledge/physics/foil-capacitor-dielectric.json"
    existing = json.loads(existing_path.read_text())
    unit = next(
        u for u in existing["units"] if u["id"] == "phys.foil_capacitor_dielectric.procedure"
    )
    source = dict(sheet=SOURCE, item=23)
    if source not in unit["sources"]:
        unit["sources"].append(source)
    if "phys.tpho2566_q23" not in unit["covered_by"]:
        unit["covered_by"].append("phys.tpho2566_q23")
    existing_path.write_text(json.dumps(existing, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
