# how to run
```
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
```

# UTS Kecerdasan Tiruan
## Sistem Penentuan Prioritas Bantuan Sosial Menggunakan Fuzzy Logic

---

# 1. Latar Belakang

Penyaluran bantuan sosial (bansos) sering mengalami kendala dalam proses penentuan prioritas penerima bantuan. Penilaian yang masih dilakukan secara manual dapat menyebabkan ketidaktepatan sasaran dan proses pengambilan keputusan menjadi kurang objektif.

Untuk membantu proses tersebut, dibuat sistem berbasis Artificial Intelligence menggunakan metode Fuzzy Logic untuk menentukan tingkat prioritas penerima bantuan sosial berdasarkan kondisi ekonomi masyarakat.

---

# 2. Tujuan Sistem

Tujuan sistem yang dibuat adalah:

- Membantu menentukan prioritas penerima bantuan sosial.
- Mengurangi subjektivitas dalam proses seleksi penerima bantuan.
- Mempercepat proses pengambilan keputusan.
- Memberikan rekomendasi prioritas bantuan secara otomatis.

---

# 3. Metode yang Digunakan

Metode AI yang digunakan adalah:

## Fuzzy Logic

Fuzzy Logic digunakan karena mampu menangani data yang bersifat tidak pasti dan menggunakan pendekatan linguistik seperti:

- Rendah
- Sedang
- Tinggi

Pada sistem ini metode fuzzy digunakan untuk menentukan tingkat prioritas bantuan berdasarkan:

- Total income
- Jumlah anggota keluarga

---

# 4. Dataset

Dataset diperoleh dari Kaggle dan telah dilakukan preprocessing agar sesuai dengan kebutuhan sistem.

Kolom yang digunakan:

| Kolom | Keterangan |
|---|---|
| Total_income | Total pendapatan masyarakat |
| Family_mem | Jumlah anggota keluarga |

---

# 5. Preprocessing Data

Tahapan preprocessing yang dilakukan:

1. Memilih atribut yang relevan.
2. Menghapus data yang tidak digunakan.
3. Normalisasi nilai income dan jumlah keluarga.
4. Konversi data numerik untuk proses fuzzy.

---

# 6. Arsitektur Sistem

## Alur Sistem

```text
Input Data
↓
Preprocessing
↓
Fuzzyfikasi
↓
Rule Evaluation
↓
Defuzzifikasi
↓
Output Prioritas
```

---

# 7. Membership Function

## Variabel Input

### Income
- Low
- Medium
- High

### Family
- Small
- Medium
- Large

## Variabel Output

### Priority
- Low
- Medium
- High

---

# 8. Rule Fuzzy

Contoh rule yang digunakan:

1. IF income low AND family large THEN priority high
2. IF income low AND family medium THEN priority high
3. IF income medium AND family medium THEN priority medium
4. IF income high THEN priority low

---

# 9. Implementasi Sistem

Bahasa pemrograman yang digunakan:

- Python

Library yang digunakan:

- pandas
- numpy
- scikit-fuzzy
- matplotlib

Fitur implementasi:

- Input manual
- Proses seluruh dataset
- Visualisasi grafik fuzzy
- Penyimpanan hasil otomatis
- Perhitungan membership degree
- Evaluasi rule fuzzy

---

# 10. Hasil Implementasi

Sistem berhasil melakukan:

- Perhitungan fuzzy
- Penentuan prioritas bantuan
- Visualisasi membership function
- Pembuatan grafik hasil fuzzy
- Analisis seluruh dataset

Contoh output:

```text
Nilai Prioritas : 78.5
Kategori        : PRIORITAS TINGGI
```

---

# 11. Struktur Project

```text
UTS-KECERDASAN-TIRUAN/
│
├── app.py
├── data.csv
├── requirements.txt
├── screenshot/
└── README.md
```

---

# 12. Kesimpulan

Sistem berbasis Fuzzy Logic berhasil digunakan untuk membantu menentukan prioritas penerima bantuan sosial berdasarkan total pendapatan dan jumlah anggota keluarga.

Metode fuzzy mampu memberikan keputusan yang lebih fleksibel dan sesuai terhadap kondisi masyarakat yang memiliki ketidakpastian data.