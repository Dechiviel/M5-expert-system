from experta import *

class Gejala(Fact):
    pass

class DiagnosaEngine(KnowledgeEngine):

    # ===== RULE FLU =====
    @Rule(Gejala(demam='y'),
          Gejala(batuk='y'),
          Gejala(pilek='y'))
    def flu(self):
        print("\nDiagnosis: Kemungkinan Anda terkena FLU")
        print("Saran: Istirahat, minum air hangat, konsumsi vitamin C")

    # ===== RULE BRONKITIS =====
    @Rule(Gejala(batuk='y'),
          Gejala(sesak_napas='y'),
          Gejala(dada_nyeri='y'))
    def bronkitis(self):
        print("\nDiagnosis: Kemungkinan Anda terkena BRONKITIS")
        print("Saran: Hindari asap, periksa ke dokter jika berlanjut")

    # ===== RULE COVID =====
    @Rule(Gejala(demam='y'),
          Gejala(batuk='y'),
          Gejala(sesak_napas='y'),
          Gejala(kehilangan_penciuman='y'))
    def covid(self):
        print("\nDiagnosis: Kemungkinan Anda terkena COVID-19")
        print("Saran: Isolasi mandiri dan lakukan tes COVID")

    # ===== DEFAULT =====
    @Rule(NOT(Gejala(demam='y') |
              Gejala(batuk='y') |
              Gejala(pilek='y') |
              Gejala(sesak_napas='y') |
              Gejala(dada_nyeri='y') |
              Gejala(kehilangan_penciuman='y')))
    def tidak_diketahui(self):
        print("\nDiagnosis tidak dapat ditentukan")
        print("Saran: Konsultasikan ke dokter")

# =========================
# INPUT USER
# =========================
def tanya(pertanyaan):
    return input(pertanyaan + " (y/n): ").lower()

# =========================
# MAIN
# =========================
if __name__ == "__main__":
    engine = DiagnosaEngine()

    engine.reset()

    # input gejala
    engine.declare(Gejala(demam=tanya("Apakah Anda demam?")))
    engine.declare(Gejala(batuk=tanya("Apakah Anda batuk?")))
    engine.declare(Gejala(pilek=tanya("Apakah Anda pilek?")))
    engine.declare(Gejala(sesak_napas=tanya("Apakah Anda sesak napas?")))
    engine.declare(Gejala(dada_nyeri=tanya("Apakah dada terasa nyeri?")))
    engine.declare(Gejala(kehilangan_penciuman=tanya("Apakah kehilangan penciuman?")))

    print("\nMemproses diagnosis...\n")

    engine.run()