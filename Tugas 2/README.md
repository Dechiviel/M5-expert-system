# Sistem Pakar Diagnosis Penyakit Saluran Pernapasan

## Deskripsi
Program ini merupakan sistem pakar sederhana menggunakan library `experta` di Python.
- Menggunakan rule-based system
- Mengambil input gejala dari user (Y/N)
- Menentukan diagnosis berdasarkan rule yang terpenuhi

## Struktur Program

### 1. Class Gejala (Fact)

```python
class Gejala(Fact):
    pass
```

Digunakan untuk menyimpan fakta/gejala dari user.

### 2. Class DiagnosaEngine

```python
class DiagnosaEngine(KnowledgeEngine):
```

Merupakan inti sistem pakar yang berisi rule diagnosis.

## Rule Diagnosis

### Flu

```python
@Rule(Gejala(demam='y'),
      Gejala(batuk='y'),
      Gejala(pilek='y'))
def flu(self):
    print("\nDiagnosis: Kemungkinan Anda terkena FLU")
    print("Saran: Istirahat, minum air hangat, konsumsi vitamin C")
```

### Bronkitis

```python
@Rule(Gejala(batuk='y'),
      Gejala(sesak_napas='y'),
      Gejala(dada_nyeri='y'))
def bronkitis(self):
    print("\nDiagnosis: Kemungkinan Anda terkena BRONKITIS")
    print("Saran: Hindari asap, periksa ke dokter jika berlanjut")
```

### COVID-19

```python
@Rule(Gejala(demam='y'),
      Gejala(batuk='y'),
      Gejala(sesak_napas='y'),
      Gejala(kehilangan_penciuman='y'))
def covid(self):
    print("\nDiagnosis: Kemungkinan Anda terkena COVID-19")
    print("Saran: Isolasi mandiri dan lakukan tes COVID")
```

### Default (Tidak Diketahui)

```python
@Rule(NOT(Gejala(demam='y') |
          Gejala(batuk='y') |
          Gejala(pilek='y') |
          Gejala(sesak_napas='y') |
          Gejala(dada_nyeri='y') |
          Gejala(kehilangan_penciuman='y')))
def tidak_diketahui(self):
    print("\nDiagnosis tidak dapat ditentukan")
    print("Saran: Konsultasikan ke dokter")
```