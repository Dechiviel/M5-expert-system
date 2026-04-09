# Sistem Pakar Diagnosis Penyakit Gastro Usus

Sistem ini merupakan Sistem Pakar berbasis aturan (rule-based) yang digunakan untuk mendiagnosis penyakit gastro usus berdasarkan gejala yang diberikan oleh pengguna melalui model pertanyaan Ya/Tidak.

Metode yang digunakan:

- Forward Chaining (berbasis input gejala)
- Pembobotan gejala dan rule
- Perhitungan skor kecocokan (%)

Terdapat 2 versi, yaitu program interaktif berbasis CLI dan GUI

## Cara Kerja

### 1. Input Gejala (Wawancara)

Sistem menanyakan semua pertanyaan (rule) dan user bisa menjawab y (ya) atau n (tidak).

Semua jawaban y (ya) akan disimpan sebagai rule aktif

### 2. Struktur Knowledge Base

```python
knowledge_base = {
    "Nama Penyakit": {
        kode_gejala: [rule1, rule2, ...]
    }
}
```

Penyakit memiliki beberapa gejala dan gejala memiliki beberapa rule (pertanyaan)

### 3. Perhitungan Bobot

Bobot per gejala

```python
bobot_gejala = 100 / jumlah_gejala
```

Bobot per rule
```python
bobot_rule = bobot_gejala / jumlah_rule_dalam_gejala
```

### 4. Perhitungan Skor

Untuk setiap gejala:

```python
skor_gejala = bobot_rule × jumlah_rule_yang_cocok
```

Total skor penyakit:
```python
skor_total = jumlah semua skor_gejala
```

### 5. Penentuan Diagnosis

Jika skor >= threshold maka positif.

Jika skor < threshold maka negatif.

## Struktur Program

| Fungsi               | Deskripsi                    |
| -------------------- | ---------------------------- |
| `getAllRule()`       | Mengambil semua rule unik    |
| `tanya()`            | Input Y/N dari user          |
| `kumpulkan_gejala()` | Mengumpulkan rule aktif      |
| `hitung_skor()`      | Menghitung skor per penyakit |
| `diagnosa()`         | Menentukan hasil akhir       |
