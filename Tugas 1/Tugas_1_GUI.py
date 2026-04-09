"""
Sistem Pakar Gastro Usus - GUI Version
Menggunakan tkinter dengan desain modern dan elegan
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math

# ─────────────────────────────────────────────
#  KNOWLEDGE BASE (sama seperti versi CLI)
# ─────────────────────────────────────────────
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

# ─────────────────────────────────────────────
#  LOGIC FUNCTIONS
# ─────────────────────────────────────────────
def getAllRule():
    semua = set()
    for gejala_dict in knowledge_base.values():
        for rules in gejala_dict.values():
            semua.update(rules)
    return sorted(semua)

def hitung_skor(penyakit_gejala, rule_aktif):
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

def diagnosa(rule_aktif, threshold=50.0):
    hasil = {}
    for nama_penyakit, gejala_dict in knowledge_base.items():
        result = hitung_skor(gejala_dict, rule_aktif)
        hasil[nama_penyakit] = {"skor": result["skor"], "detail": result["detail"]}
    return hasil


# ─────────────────────────────────────────────
#  COLOR PALETTE & DESIGN TOKENS
# ─────────────────────────────────────────────
COLORS = {
    "bg_dark"      : "#0D1117",
    "bg_card"      : "#161B22",
    "bg_card2"     : "#1C2128",
    "border"       : "#30363D",
    "border_accent": "#58A6FF",   # lebih terang dari sebelumnya

    # ✨ TEXT (DITINGKATKAN KONTRASNYA)
    "text_primary" : "#FFFFFF",   # full putih (lebih jelas)
    "text_secondary": "#C9D1D9",  # lebih terang dari sebelumnya
    "text_muted": "#A6B0BB",      # sebelumnya terlalu gelap → dinaikkan

    # ✨ ACCENT (lebih vivid)
    "accent_blue"  : "#58A6FF",   # lebih terang & modern
    "accent_teal"  : "#2DD4BF",   # lebih hidup
    "accent_green" : "#3FB950",
    "accent_red"   : "#FF6B6B",   # lebih kelihatan
    "accent_yellow": "#F2CC60",   # lebih soft tapi jelas
    "accent_orange": "#FFA657",

    # ✨ BUTTON
    "btn_yes"      : "#238636",   # hijau (lebih meaningful = ya)
    "btn_yes_hover": "#2EA043",
    "btn_no"       : "#30363D",
    "btn_no_hover" : "#484F58",

    "progress_bg"  : "#21262D",
}

FONTS = {
    "title"    : ("Consolas", 24, "bold"),   # dari 18 → 24
    "subtitle" : ("Consolas", 14),           # dari 11 → 14
    "heading"  : ("Consolas", 16, "bold"),   # dari 13 → 16
    "body"     : ("Consolas", 13),           # dari 10 → 13
    "small"    : ("Consolas", 11),           # dari 9 → 11
    "label"    : ("Consolas", 13, "bold"),   # dari 10 → 13
    "number"   : ("Consolas", 28, "bold"),   # dari 22 → 28
    "btn"      : ("Consolas", 13, "bold"),   # dari 10 → 13
    "question" : ("Consolas", 16),           # dari 12 → 16
}


# ─────────────────────────────────────────────
#  MAIN APPLICATION
# ─────────────────────────────────────────────
class GastroExpertApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistem Pakar — Diagnosis Gastro Usus")
        self.configure(bg=COLORS["bg_dark"])
        self.geometry("860x640")
        self.minsize(760, 580)
        self.resizable(True, True)

        # State
        self.all_rules    = getAllRule()
        self.rule_vars    = {}        # {rule_no: tk.BooleanVar}
        self.current_idx  = 0
        self.threshold    = tk.DoubleVar(value=50.0)
        self.mode         = "welcome" # welcome | interview | result

        self._build_ui()
        self._show_welcome()

    # ──────────────────────────────────────────
    #  BUILD SKELETON
    # ──────────────────────────────────────────
    def _build_ui(self):
        # ── Top header bar ──
        self.header = tk.Frame(self, bg=COLORS["bg_card"], height=58)
        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        tk.Label(self.header, text="⬡  GASTRO EXPERT SYSTEM",
                 font=FONTS["title"], fg=COLORS["accent_blue"],
                 bg=COLORS["bg_card"]).pack(side="left", padx=20, pady=12)

        self.lbl_mode = tk.Label(self.header, text="",
                                 font=FONTS["small"], fg=COLORS["text_muted"],
                                 bg=COLORS["bg_card"])
        self.lbl_mode.pack(side="right", padx=20)

        # ── Thin accent line ──
        tk.Frame(self, bg=COLORS["accent_blue"], height=2).pack(fill="x")

        # ── Main content area ──
        self.main = tk.Frame(self, bg=COLORS["bg_dark"])
        self.main.pack(fill="both", expand=True, padx=0, pady=0)

        # ── Status bar ──
        self.statusbar = tk.Frame(self, bg=COLORS["bg_card"], height=28)
        self.statusbar.pack(fill="x", side="bottom")
        self.statusbar.pack_propagate(False)
        self.lbl_status = tk.Label(self.statusbar, text="Siap",
                                   font=FONTS["small"], fg=COLORS["text_muted"],
                                   bg=COLORS["bg_card"])
        self.lbl_status.pack(side="left", padx=14, pady=4)

    def _clear_main(self):
        for w in self.main.winfo_children():
            w.destroy()

    def _set_status(self, text, color=None):
        self.lbl_status.config(text=text, fg=color or COLORS["text_muted"])

    # ──────────────────────────────────────────
    #  WELCOME SCREEN
    # ──────────────────────────────────────────
    def _show_welcome(self):
        self.mode = "welcome"
        self.lbl_mode.config(text="BERANDA")
        self._clear_main()

        outer = tk.Frame(self.main, bg=COLORS["bg_dark"])
        outer.pack(expand=True)

        # Big icon
        tk.Label(outer, text="⚕", font=("Consolas", 64), fg=COLORS["accent_blue"],
                 bg=COLORS["bg_dark"]).pack(pady=(40, 8))

        tk.Label(outer, text="Sistem Pakar Penyakit Gastro Usus",
                 font=("Consolas", 17, "bold"), fg=COLORS["text_primary"],
                 bg=COLORS["bg_dark"]).pack()

        tk.Label(outer,
                 text="Diagnosa berbasis aturan — 5 penyakit  ·  19 pertanyaan",
                 font=FONTS["subtitle"], fg=COLORS["text_secondary"],
                 bg=COLORS["bg_dark"]).pack(pady=(4, 32))

        # Threshold card
        card = self._card(outer, width=420)
        card.pack(pady=(0, 20))

        tk.Label(card, text="THRESHOLD KECOCOKAN (%)",
                 font=FONTS["label"], fg=COLORS["accent_teal"],
                 bg=COLORS["bg_card"]).pack(pady=(18, 4))

        row = tk.Frame(card, bg=COLORS["bg_card"])
        row.pack(pady=4)

        self.lbl_thr_val = tk.Label(row, text="50", font=FONTS["number"],
                                    fg=COLORS["text_primary"], bg=COLORS["bg_card"],
                                    width=4)
        self.lbl_thr_val.pack(side="left")
        tk.Label(row, text="%", font=("Consolas", 14), fg=COLORS["text_secondary"],
                 bg=COLORS["bg_card"]).pack(side="left")

        slider = ttk.Scale(card, from_=0, to=100, variable=self.threshold,
                           orient="horizontal", length=300,
                           command=lambda v: self.lbl_thr_val.config(
                               text=str(int(float(v)))))
        slider.pack(pady=(0, 18))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TScale",
                         troughcolor=COLORS["progress_bg"],
                         sliderthickness=18,
                         sliderrelief="flat")

        # Start button
        self._btn(outer, "  MULAI DIAGNOSA  →",
                  command=self._start_interview,
                  bg=COLORS["btn_yes"], hover=COLORS["btn_yes_hover"],
                  width=26).pack(pady=8)

        self._set_status(f"  {len(self.all_rules)} pertanyaan tersedia  ·  5 penyakit dalam basis pengetahuan")

    # ──────────────────────────────────────────
    #  INTERVIEW SCREEN
    # ──────────────────────────────────────────
    def _start_interview(self):
        self.rule_vars = {r: tk.BooleanVar(value=False) for r in self.all_rules}
        self.current_idx = 0
        self._show_interview()

    def _show_interview(self):
        self.mode = "interview"
        self.lbl_mode.config(text="WAWANCARA")
        self._clear_main()

        total = len(self.all_rules)
        idx   = self.current_idx

        # ── Left: progress sidebar ──
        sidebar = tk.Frame(self.main, bg=COLORS["bg_card"], width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="PERTANYAAN", font=FONTS["label"],
                 fg=COLORS["accent_teal"], bg=COLORS["bg_card"]).pack(pady=(20, 4), padx=16, anchor="w")

        # Progress dots
        dot_frame = tk.Frame(sidebar, bg=COLORS["bg_card"])
        dot_frame.pack(padx=16, fill="x")
        cols = 6
        for i, rno in enumerate(self.all_rules):
            var = self.rule_vars[rno]
            if i < idx:
                col = COLORS["accent_teal"] if var.get() else COLORS["text_muted"]
                sym = "●"
            elif i == idx:
                col = COLORS["accent_blue"]
                sym = "◉"
            else:
                col = COLORS["border"]
                sym = "○"
            tk.Label(dot_frame, text=sym, font=("Consolas", 11),
                     fg=col, bg=COLORS["bg_card"]).grid(
                row=i // cols, column=i % cols, padx=2, pady=2)

        # Counter
        pct = int(idx / total * 100) if total else 0
        tk.Label(sidebar, text=f"\n{idx} / {total}", font=FONTS["heading"],
                 fg=COLORS["text_primary"], bg=COLORS["bg_card"]).pack(padx=16, anchor="w")
        tk.Label(sidebar, text=f"selesai ({pct}%)", font=FONTS["small"],
                 fg=COLORS["text_secondary"], bg=COLORS["bg_card"]).pack(padx=16, anchor="w")

        # Progress bar
        pb_outer = tk.Frame(sidebar, bg=COLORS["progress_bg"], height=6)
        pb_outer.pack(padx=16, fill="x", pady=(8, 0))
        fill_w = int(204 * idx / total) if total else 0
        tk.Frame(pb_outer, bg=COLORS["accent_blue"], height=6, width=fill_w).place(x=0, y=0)

        # Navigation hints
        tk.Label(sidebar, text="\n● Ya (aktif)\n○ Tidak / belum",
                 font=FONTS["small"], fg=COLORS["text_muted"],
                 bg=COLORS["bg_card"], justify="left").pack(padx=16, anchor="w")

        # Back button
        if idx > 0:
            self._btn(sidebar, "← Kembali",
                      command=self._prev_question,
                      bg=COLORS["bg_card2"], hover=COLORS["btn_no_hover"],
                      width=18).pack(side="bottom", pady=14, padx=16)

        # ── Right: question panel ──
        right = tk.Frame(self.main, bg=COLORS["bg_dark"])
        right.pack(side="left", fill="both", expand=True, padx=0)

        spacer = tk.Frame(right, bg=COLORS["bg_dark"], height=40)
        spacer.pack()

        wrapper = tk.Frame(right, bg=COLORS["bg_dark"])
        wrapper.pack(fill="both", expand=True, padx=60, pady=40)

        qcard = self._card(wrapper, padx=40, pady=36)
        qcard.pack(fill="x")

        rno = self.all_rules[idx]

        # Rule tag
        tag_frame = tk.Frame(qcard, bg=COLORS["bg_card"])
        tag_frame.pack(anchor="w", pady=(0, 16))
        tk.Label(tag_frame, text=f" R{rno:02d} ", font=FONTS["label"],
                 fg=COLORS["bg_dark"], bg=COLORS["accent_blue"]).pack(side="left")
        tk.Label(tag_frame, text=f"  Pertanyaan {idx+1} dari {total}",
                 font=FONTS["small"], fg=COLORS["text_muted"],
                 bg=COLORS["bg_card"]).pack(side="left", padx=6)

        # Question text
        q_text = nama_rule.get(rno, f"Rule {rno}?")
        lbl_q = tk.Label(qcard, text=q_text, font=FONTS["question"],
                         fg=COLORS["text_primary"], bg=COLORS["bg_card"],
                         wraplength=480, justify="left")
        lbl_q.pack(anchor="w", pady=(0, 28))

        # YA / TIDAK buttons
        btn_row = tk.Frame(qcard, bg=COLORS["bg_card"])
        btn_row.pack(anchor="w")

        self._btn(btn_row, "  ✔  YA  ",
                  command=lambda: self._answer(True),
                  bg=COLORS["btn_yes"], hover=COLORS["btn_yes_hover"],
                  width=14).pack(side="left", padx=(0, 12))

        self._btn(btn_row, "  ✘  TIDAK  ",
                  command=lambda: self._answer(False),
                  bg=COLORS["btn_no"], hover=COLORS["btn_no_hover"],
                  width=14).pack(side="left")

        # Keyboard hint
        tk.Label(qcard, text="Tekan  Y  untuk Ya  ·  N  untuk Tidak",
                 font=FONTS["small"], fg=COLORS["text_muted"],
                 bg=COLORS["bg_card"]).pack(anchor="w", pady=(20, 0))

        # Bind keyboard
        self.unbind("<Key>")
        self.bind("<Key>", self._on_key)

        self._set_status(
            f"  Pertanyaan {idx+1}/{total}  —  {pct}% selesai",
            COLORS["accent_blue"]
        )

    def _on_key(self, event):
        if event.keysym.lower() in ("y",):
            self._answer(True)
        elif event.keysym.lower() in ("n",):
            self._answer(False)

    def _answer(self, value: bool):
        rno = self.all_rules[self.current_idx]
        self.rule_vars[rno].set(value)
        self._next_question()

    def _next_question(self):
        self.current_idx += 1
        if self.current_idx >= len(self.all_rules):
            self._run_diagnosis()
        else:
            self._show_interview()

    def _prev_question(self):
        if self.current_idx > 0:
            self.current_idx -= 1
            self._show_interview()

    # ──────────────────────────────────────────
    #  RUN DIAGNOSIS & RESULT SCREEN
    # ──────────────────────────────────────────
    def _run_diagnosis(self):
        self.unbind("<Key>")
        rule_aktif = {r for r, var in self.rule_vars.items() if var.get()}
        thr = self.threshold.get()
        hasil = diagnosa(rule_aktif, thr)
        self._show_result(hasil, rule_aktif, thr)

    def _show_result(self, hasil, rule_aktif, threshold):
        self.mode = "result"
        self.lbl_mode.config(text="HASIL DIAGNOSIS")
        self._clear_main()

        sorted_hasil = sorted(hasil.items(), key=lambda x: x[1]["skor"], reverse=True)
        best_nama, best_data = sorted_hasil[0]
        best_skor = best_data["skor"]

        # ── Scrollable canvas layout ──
        canvas = tk.Canvas(self.main, bg=COLORS["bg_dark"],
                           highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.main, orient="vertical",
                                  command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        inner = tk.Frame(canvas, bg=COLORS["bg_dark"])
        window_id = canvas.create_window((0, 0), window=inner, anchor="nw")

        def _on_resize(event):
            canvas.itemconfig(window_id, width=event.width)
        canvas.bind("<Configure>", _on_resize)

        def _on_frame_configure(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
        inner.bind("<Configure>", _on_frame_configure)

        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)

        pad = dict(padx=36, pady=6)

        # ── Banner ──
        banner_color = COLORS["accent_green"] if best_skor >= threshold else COLORS["accent_yellow"]
        banner = tk.Frame(inner, bg=banner_color, height=6)
        banner.pack(fill="x")

        banner2 = tk.Frame(inner, bg=COLORS["bg_card"])
        banner2.pack(fill="x")

        if best_skor >= threshold:
            banner_text = f"⚕  TERDETEKSI: {best_nama.upper()}"
            banner_sub  = f"Tingkat kecocokan: {best_skor:.1f}%  (threshold: {threshold:.0f}%)"
            banner_fc   = COLORS["accent_green"]
        else:
            banner_text = "⚠  TIDAK ADA DIAGNOSIS YANG MEMENUHI THRESHOLD"
            banner_sub  = f"Kemungkinan tertinggi: {best_nama}  ({best_skor:.1f}%)"
            banner_fc   = COLORS["accent_yellow"]

        tk.Label(banner2, text=banner_text, font=FONTS["heading"],
                 fg=banner_fc, bg=COLORS["bg_card"]).pack(anchor="w", padx=28, pady=(16, 2))
        tk.Label(banner2, text=banner_sub, font=FONTS["small"],
                 fg=COLORS["text_secondary"], bg=COLORS["bg_card"]).pack(anchor="w", padx=28, pady=(0, 14))

        # Divider
        tk.Frame(inner, bg=COLORS["border"], height=1).pack(fill="x", padx=36, pady=(8, 4))

        # ── Summary scoreboard ──
        tk.Label(inner, text="RANGKUMAN SKOR", font=FONTS["label"],
                 fg=COLORS["accent_teal"], bg=COLORS["bg_dark"]).pack(anchor="w", **pad)

        for rank, (nama, data) in enumerate(sorted_hasil, 1):
            skor    = data["skor"]
            positif = skor >= threshold

            row_bg = COLORS["bg_card"] if rank % 2 == 0 else COLORS["bg_card2"]
            row = tk.Frame(inner, bg=row_bg)
            row.pack(fill="x", padx=36, pady=1)

            # Rank badge
            badge_col = COLORS["accent_blue"] if rank == 1 else COLORS["text_muted"]
            tk.Label(row, text=f" #{rank} ", font=FONTS["label"],
                     fg=COLORS["bg_dark"] if rank == 1 else COLORS["text_muted"],
                     bg=badge_col if rank == 1 else row_bg).pack(side="left", padx=(10, 8), pady=8)

            tk.Label(row, text=nama, font=FONTS["body"],
                     fg=COLORS["text_primary"] if positif else COLORS["text_secondary"],
                     bg=row_bg).pack(side="left", pady=8)

            # Score + bar
            right_f = tk.Frame(row, bg=row_bg)
            right_f.pack(side="right", padx=12)

            skor_col = (COLORS["accent_green"] if skor >= threshold
                        else COLORS["accent_yellow"] if skor > 20
                        else COLORS["text_muted"])

            tk.Label(right_f, text=f"{skor:5.1f}%",
                     font=FONTS["label"], fg=skor_col, bg=row_bg).pack(side="right", padx=(8, 0))

            bar_outer = tk.Frame(right_f, bg=COLORS["progress_bg"],
                                 width=140, height=8)
            bar_outer.pack(side="right", pady=2)
            bar_outer.pack_propagate(False)
            fill = int(140 * skor / 100)
            tk.Frame(bar_outer, bg=skor_col, width=fill, height=8).place(x=0, y=0)

            if positif:
                tk.Label(row, text="✔", font=FONTS["label"],
                         fg=COLORS["accent_green"], bg=row_bg).pack(side="right", padx=6)

        # Divider
        tk.Frame(inner, bg=COLORS["border"], height=1).pack(fill="x", padx=36, pady=(14, 6))

        # ── Detail per penyakit ──
        tk.Label(inner, text="DETAIL PER PENYAKIT", font=FONTS["label"],
                 fg=COLORS["accent_teal"], bg=COLORS["bg_dark"]).pack(anchor="w", **pad)

        for nama, data in sorted_hasil:
            skor    = data["skor"]
            detail  = data["detail"]
            positif = skor >= threshold

            dcard = self._card(inner, padx=20, pady=14)
            dcard.pack(fill="x", padx=36, pady=5)

            head = tk.Frame(dcard, bg=COLORS["bg_card"])
            head.pack(fill="x")

            status_col = COLORS["accent_green"] if positif else COLORS["text_secondary"]
            status_txt = "POSITIF" if positif else "NEGATIF"
            tk.Label(head, text=f"  {status_txt} ", font=FONTS["small"],
                     fg=COLORS["bg_dark"] if positif else COLORS["text_muted"],
                     bg=status_col if positif else COLORS["border"]).pack(side="right", padx=4, pady=2)

            tk.Label(head, text=nama, font=FONTS["label"],
                     fg=COLORS["text_primary"], bg=COLORS["bg_card"]).pack(side="left", pady=4)

            tk.Label(dcard, text=f"Skor Total: {skor:.2f}%",
                     font=FONTS["body"], fg=status_col,
                     bg=COLORS["bg_card"]).pack(anchor="w", pady=(2, 8))

            # Gejala rows
            for d in detail:
                g_frame = tk.Frame(dcard, bg=COLORS["bg_card2"],
                                   relief="flat", bd=0)
                g_frame.pack(fill="x", pady=1)

                has_cocok = len(d["rule_cocok"]) > 0
                sym_col = COLORS["accent_teal"] if has_cocok else COLORS["text_muted"]
                sym     = "●" if has_cocok else "○"

                tk.Label(g_frame, text=f" {sym} ", font=FONTS["body"],
                         fg=sym_col, bg=COLORS["bg_card2"]).pack(side="left", padx=(8, 0))

                tk.Label(g_frame,
                         text=f"G{d['gejala']:02d} {d['nama_gejala']}",
                         font=FONTS["body"],
                         fg=COLORS["text_primary"] if has_cocok else COLORS["text_secondary"],
                         bg=COLORS["bg_card2"]).pack(side="left", padx=4, pady=4)

                tk.Label(g_frame,
                         text=f"{d['skor_gejala']:.2f} / {d['bobot_gejala']:.2f}",
                         font=FONTS["small"], fg=sym_col,
                         bg=COLORS["bg_card2"]).pack(side="right", padx=10)

                tk.Label(g_frame,
                         text=f"cocok: {len(d['rule_cocok'])}/{len(d['rules'])}",
                         font=FONTS["small"], fg=COLORS["text_muted"],
                         bg=COLORS["bg_card2"]).pack(side="right", padx=4)

        # Divider
        tk.Frame(inner, bg=COLORS["border"], height=1).pack(fill="x", padx=36, pady=(14, 6))

        # ── Active rules ──
        tk.Label(inner, text="RULE YANG AKTIF", font=FONTS["label"],
                 fg=COLORS["accent_teal"], bg=COLORS["bg_dark"]).pack(anchor="w", **pad)

        rule_card = self._card(inner, padx=20, pady=14)
        rule_card.pack(fill="x", padx=36, pady=5)

        active_list = sorted(rule_aktif)
        if active_list:
            for rno in active_list:
                rrow = tk.Frame(rule_card, bg=COLORS["bg_card"])
                rrow.pack(fill="x", pady=1)
                tk.Label(rrow, text=f" R{rno:02d} ", font=FONTS["small"],
                         fg=COLORS["bg_dark"], bg=COLORS["accent_blue"]).pack(side="left", padx=(0, 8), pady=3)
                tk.Label(rrow, text=nama_rule.get(rno, ""), font=FONTS["small"],
                         fg=COLORS["text_secondary"], bg=COLORS["bg_card"],
                         wraplength=560, justify="left").pack(side="left", pady=3)
        else:
            tk.Label(rule_card, text="Tidak ada gejala yang dipilih.",
                     font=FONTS["body"], fg=COLORS["text_muted"],
                     bg=COLORS["bg_card"]).pack(anchor="w")

        # ── Bottom buttons ──
        btn_row = tk.Frame(inner, bg=COLORS["bg_dark"])
        btn_row.pack(pady=(20, 36), padx=36, anchor="w")

        self._btn(btn_row, "  ↺  DIAGNOSA ULANG  ",
                  command=self._start_interview,
                  bg=COLORS["btn_yes"], hover=COLORS["btn_yes_hover"],
                  width=22).pack(side="left", padx=(0, 12))

        self._btn(btn_row, "  ⌂  BERANDA  ",
                  command=self._show_welcome,
                  bg=COLORS["btn_no"], hover=COLORS["btn_no_hover"],
                  width=16).pack(side="left")

        self._set_status(
            f"  Diagnosis selesai  ·  {len(rule_aktif)} gejala aktif  ·  Threshold {threshold:.0f}%",
            COLORS["accent_green"] if best_skor >= threshold else COLORS["accent_yellow"]
        )

    # ──────────────────────────────────────────
    #  UI HELPERS
    # ──────────────────────────────────────────
    def _card(self, parent, padx=20, pady=16, width=None):
        kwargs = dict(bg=COLORS["bg_card"],
                    relief="flat", bd=0,
                    highlightthickness=1,
                    highlightbackground=COLORS["border"])
        if width:
            kwargs["width"] = width
        f = tk.Frame(parent, **kwargs)
        
        # ✅ ADD THIS LINE — pack the outer frame into the parent
        f.pack(fill="x", padx=0, pady=0)
        
        inner = tk.Frame(f, bg=COLORS["bg_card"])
        inner.pack(padx=padx, pady=pady, fill="both", expand=True)
        return inner

    def _btn(self, parent, text, command, bg, hover, width=None):
        kwargs = dict(text=text, font=FONTS["btn"],
                      fg=COLORS["text_primary"],
                      bg=bg, activebackground=hover,
                      activeforeground=COLORS["text_primary"],
                      relief="flat", cursor="hand2",
                      bd=0, pady=9, padx=6)
        if width:
            kwargs["width"] = width
        b = tk.Button(parent, **kwargs, command=command)
        b.bind("<Enter>", lambda e: b.config(bg=hover))
        b.bind("<Leave>", lambda e: b.config(bg=bg))
        return b


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    app = GastroExpertApp()
    app.mainloop()