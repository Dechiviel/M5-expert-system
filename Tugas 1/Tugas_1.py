"""
Sistem Pakar Gastro Usus - Model Pertanyaan Y/N
Bobot penyakit = 100 / jumlah_gejala
Bobot rule     = bobot_gejala / jumlah_rule_di_gejala
Skor penyakit  = jumlah bobot rule yang TRUE
"""

knowledge_base = {
    "Keracunan Staphylococcus aureus": {
        20: [1, 2, 4, 5],
        21: [4, 5, 6],
        22: [4, 7],
        23: [4, 8, 9],
        29: [14, 15],
    },
    "Keracunan Jamur Beracun": {
        20: [1, 2, 4, 5],
        21: [4, 5, 6],
        22: [4, 7],
        24: [9, 10],
        30: [14, 16],
    },
    "Keracunan Salmonellae": {
        20: [1, 2, 4, 5],
        21: [4, 5, 6],
        22: [4, 7],
        25: [4, 5, 9, 11],
        26: [4, 8, 11, 12],
        29: [14, 15],
    },
    "Keracunan Clostridium botulinum": {
        21: [4, 5, 6],
        27: [4, 13],
        31: [14, 17],
    },
    "Keracunan Campylobacter": {
        28: [1, 2, 3, 4, 5],
        22: [4, 7],
        25: [4, 5, 9, 11],
        32: [18, 19],
    },
}

nama_rule = {
    1:  "Apakah pasien buang air besar lebih dari 2 kali?",
    2:  "Apakah buang air besar pasien encer?",
    3:  "Apakah buang air besar pasien berdarah?",
    4:  "Apakah pasien merasa lesu dan tidak bergairah?",
    5:  "Apakah pasien tidak selera makan?",
    6:  "Apakah pasien merasa mual dan sering muntah (lebih dari 1 kali)?",
    7:  "Apakah pasien merasa sakit di bagian perut?",
    8:  "Apakah tekanan darah pasien rendah?",
    9:  "Apakah pasien merasa pusing?",
    10: "Apakah pasien pingsan?",
    11: "Apakah suhu badan pasien tinggi (demam)?",
    12: "Apakah terdapat luka di bagian tertentu pada pasien?",
    13: "Apakah pasien tidak dapat menggerakkan anggota badan tertentu?",
    14: "Apakah pasien baru saja memakan sesuatu?",
    15: "Apakah makanan yang dikonsumsi adalah daging?",
    16: "Apakah makanan yang dikonsumsi adalah jamur?",
    17: "Apakah makanan yang dikonsumsi adalah makanan kaleng?",
    18: "Apakah pasien baru saja membeli susu?",
    19: "Apakah pasien meminum susu tersebut?",
}

nama_gejala = {
    20: "Mencret",
    21: "Muntah",
    22: "Sakit perut",
    23: "Darah rendah",
    24: "Koma",
    25: "Demam",
    26: "Septicaemia",
    27: "Lumpuh",
    28: "Mencret berdarah",
    29: "Makan daging",
    30: "Makan jamur",
    31: "Makan makanan kaleng",
    32: "Minum susu",
}


def getAllRule() -> list:
    semua = set()
    for gejala_dict in knowledge_base.values():
        for rules in gejala_dict.values():
            semua.update(rules)
    return sorted(semua)

def tanya(pertanyaan: str) -> bool:
    while True:
        jawaban = input(f"  {pertanyaan} (y/n): ").strip().lower()
        if jawaban in ("y", "ya", "yes"):
            return True
        elif jawaban in ("n", "tidak", "no"):
            return False
        else:
            print("  Jawaban tidak valid. Ketik 'y' untuk Ya atau 'n' untuk Tidak.")


def kumpulkan_gejala() -> set:
    semua_rule = getAllRule()
    rule_aktif = set()

    print("\n\nWAWANCARA GEJALA")
    print("  Jawab setiap pertanyaan dengan y (ya) atau n (tidak)")\

    for i, no_rule in enumerate(semua_rule, 1):
        pertanyaan = nama_rule.get(no_rule, f"Rule {no_rule}?")
        print(f"\n[{i}/{len(semua_rule)}]")
        jawab = tanya(pertanyaan)
        if jawab:
            rule_aktif.add(no_rule)

    return rule_aktif

def hitung_skor(penyakit_gejala: dict, rule_aktif: set) -> dict:
    jumlah_gejala = len(penyakit_gejala)
    bobot_gejala  = 100 / jumlah_gejala
    detail        = []
    total_skor    = 0.0

    for no_gejala, rules in penyakit_gejala.items():
        jumlah_rule = len(rules)
        bobot_rule  = bobot_gejala / jumlah_rule
        rule_cocok  = [r for r in rules if r in rule_aktif]
        skor_gejala = bobot_rule * len(rule_cocok)
        total_skor += skor_gejala

        detail.append({
            "gejala"      : no_gejala,
            "nama_gejala" : nama_gejala.get(no_gejala, f"Gejala {no_gejala}"),
            "rules"       : rules,
            "rule_cocok"  : rule_cocok,
            "bobot_gejala": bobot_gejala,
            "bobot_rule"  : bobot_rule,
            "skor_gejala" : skor_gejala,
        })

    return {"skor": total_skor, "detail": detail}


def diagnosa(rule_aktif: set, threshold: float = 50.0):
    hasil = {}

    print("\n" + "=" * 60)
    print("  HASIL DIAGNOSIS")
    print("=" * 60)
    print(f"  Rule aktif : {sorted(rule_aktif)}")
    print(f"  Threshold  : {threshold}%\n")

    for nama_penyakit, gejala_dict in knowledge_base.items():
        result = hitung_skor(gejala_dict, rule_aktif)
        hasil[nama_penyakit] = result["skor"]

        jumlah_gejala = len(gejala_dict)
        bobot_gejala  = 100 / jumlah_gejala

        print(f"{'─'*60}")
        print(f"  {nama_penyakit}\n")
        print(f"  Jumlah gejala: {jumlah_gejala} | Bobot/gejala: {bobot_gejala:.2f}")
        print()

        for d in result["detail"]:
            print(f"  Gejala {d['gejala']:2} ({d['nama_gejala']})\n")
            print(f"    Rules      : {d['rules']}")
            print(f"    Bobot/rule : {d['bobot_gejala']:.2f} / {len(d['rules'])} = {d['bobot_rule']:.4f}")
            print(f"    Cocok      : {d['rule_cocok']} ({len(d['rule_cocok'])} cocok)")
            print(f"    Skor       : {d['bobot_rule']:.4f} x {len(d['rule_cocok'])} = {d['skor_gejala']:.4f}\n")

        status = "POSITIF" if result["skor"] >= threshold else "Negatif"
        print(f"\n  >>> SKOR TOTAL : {result['skor']:.2f}%  [{status}]")
        print()

    # Rangkuman
    print("=" * 60)
    print("RANGKUMAN")
    print("=" * 60)
    sorted_hasil = sorted(hasil.items(), key=lambda x: x[1], reverse=True)

    for nama, skor in sorted_hasil:
        bar  = "█" * int(skor / 5)
        flag = "✔" if skor >= threshold else " "
        print(f"  {flag} {nama:<40} {skor:6.2f}%  {bar}")

    print()
    best_nama, best_skor = sorted_hasil[0]

    if best_skor >= threshold:
        print(f"    DIAGNOSIS UTAMA : {best_nama}")
        print(f"    Tingkat kecocokan: {best_skor:.2f}%")
    else:
        print(f"Tidak ada diagnosis yang memenuhi threshold {threshold}%.")
        print(f"Kemungkinan tertinggi: {best_nama} ({best_skor:.2f}%)")

    print("=" * 60)
    return hasil

if __name__ == "__main__":
    # Greeter
    print()
    print("=" * 60)
    print("SISTEM PAKAR DIAGNOSIS PENYAKIT GASTRO USUS")
    print("=" * 60)

    # Threshold
    print()
    while True:
        try:
            raw = input("Masukkan threshold kecocokan dalam persen (default 50): ").strip()
            threshold = float(raw) if raw else 50.0
            break
        except ValueError:
            print("Input tidak valid.")

    # Wawancara gejala
    rule_aktif = kumpulkan_gejala()

    # Diagnosis
    diagnosa(rule_aktif, threshold)