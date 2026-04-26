# README – Sistem Pakar
## Prediksi Kelulusan SNBP & SNBT

---

| | |
|---|---|
| **Nama** | [LATIFANIKA NURAFWI] |
| **NIM** | [H1D024099] |
| **Program Studi** | [Informatika] |
| **Fakultas** | [Teknik] |
| **Universitas** | [Universitas Jenderal Soedirman] |
| **Mata Kuliah** | Sistem Pakar / Kecerdasan Buatan |
| **Tahun** | 2026 |

---

## Deskripsi Singkat

Aplikasi web berbasis **Python + Flask** yang menggunakan metode **Forward Chaining + Certainty Factor (CF)** untuk memprediksi peluang lolos seleksi SNBP dan SNBT pada program studi dan universitas pilihan calon mahasiswa.

## Link

[Link Website](https://h1d024099-responsi-kb-pakar.vercel.app/)   

---

## Fitur Utama

- 15 PTN, 88 program studi (S1, D4, D3)
- **SNBP:** prediksi berdasarkan nilai rapor, akreditasi sekolah, alumni, prestasi
- **SNBT:** prediksi berdasarkan 7 skor subtes UTBK (PK, PM, LBI, LBIng, PU, PPU, PBM)
- Hingga 4 pilihan prodi (P1 & P2: S1 | P3: D3/D4 | P4: D3)
- Output: persentase CF + label + alasan tiap aturan + daya tampung & peminat
- Perbandingan side-by-side antar pilihan

---

## Struktur Folder

```
pakar_app/
├── app.py              ← Basis aturan & routing Flask
├── requirements.txt
├── templates/
│   ├── index.html      ← Halaman pilih jalur (SNBP/SNBT)
│   ├── snbp_form.html  ← Form input SNBP
│   ├── snbt_form.html  ← Form input SNBT
│   └── hasil.html      ← Halaman hasil perbandingan
└── static/
    └── style.css
```

---

## Cara Menjalankan

```bash
# 1. Masuk ke folder
cd pakar_app

# 2. Install dependensi
pip install flask

# 3. Jalankan aplikasi
python app.py

# 4. Buka browser
http://localhost:5002
```

---

## Dependensi

```
flask>=3.0.0
```

---

## Metode yang Digunakan

| Komponen | Metode |
|---|---|
| Inferensi | Forward Chaining |
| Penanganan ketidakpastian | Certainty Factor (CF) |
| Aturan SNBP | 30 aturan |
| Aturan SNBT | 19 aturan |
| Output | CF 0–100% + label + penjelasan |

---

## Jalur Seleksi yang Didukung

| Jalur | Dasar Penilaian | Jumlah Pilihan |
|---|---|---|
| SNBP | Nilai rapor S1–S5, akreditasi, alumni, prestasi | 2 (S1) |
| SNBT | 7 subtes UTBK (skor 200–1000) | 4 (S1, D4, D3) |

---

> ⚠️ Hasil prediksi bersifat **estimasi edukatif**, bukan jaminan resmi penerimaan PTN.
