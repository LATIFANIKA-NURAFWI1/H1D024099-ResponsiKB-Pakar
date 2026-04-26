from flask import Flask, render_template, request, jsonify

app = Flask(__name__, template_folder="../templates", static_folder="../static")
app.secret_key = 'pakar_edu_v2_2025'
app.jinja_env.globals.update(enumerate=enumerate, zip=zip)

UNIVERSITAS_DATA = {
    # ===================== ITB =====================
    "ITB": {
        "nama": "Institut Teknologi Bandung", "kota": "Bandung", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Teknik Informatika": {
                "daya_tampung_snbp": 40, "peminat_snbp": 1600, "daya_tampung_snbt": 60, "peminat_snbt": 4500,
                "mapel_utama": ["Matematika","Fisika","Informatika"],
                "mapel_pendukung": "Fokus pada Matematika (aljabar, kalkulus) dan Fisika. Nilai kedua mapel ini harus di atas rata-rata. Bonus jika punya nilai Informatika tinggi.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA","SMK-TI"], "jenjang": "S1"
            },
            "Teknik Sipil": {
                "daya_tampung_snbp": 50, "peminat_snbp": 800, "daya_tampung_snbt": 60, "peminat_snbt": 2000,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Matematika dan Fisika adalah mapel paling krusial. Pastikan nilainya di atas 85 untuk bersaing.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Arsitektur": {
                "daya_tampung_snbp": 35, "peminat_snbp": 700, "daya_tampung_snbt": 50, "peminat_snbt": 1800,
                "mapel_utama": ["Matematika","Fisika","Seni Rupa"],
                "mapel_pendukung": "Selain Matematika dan Fisika, nilai Seni Rupa/Prakarya menunjukkan bakat desain yang dinilai positif.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Teknik Kimia": {
                "daya_tampung_snbp": 40, "peminat_snbp": 750, "daya_tampung_snbt": 55, "peminat_snbt": 2200,
                "mapel_utama": ["Kimia","Matematika","Fisika"],
                "mapel_pendukung": "Kimia adalah mapel utama yang harus sangat kuat (≥87). Matematika dan Fisika sebagai fondasi teknik.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Teknik Mesin": {
                "daya_tampung_snbp": 50, "peminat_snbp": 900, "daya_tampung_snbt": 65, "peminat_snbt": 2400,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Fisika sangat krusial (mekanika, termodinamika). Matematika sebagai alat analisis teknik.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
        }
    },
    # ===================== UI =====================
    "UI": {
        "nama": "Universitas Indonesia", "kota": "Depok", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Kedokteran": {
                "daya_tampung_snbp": 70, "peminat_snbp": 2100, "daya_tampung_snbt": 70, "peminat_snbt": 5200,
                "mapel_utama": ["Biologi","Kimia","Matematika","Fisika"],
                "mapel_pendukung": "Biologi dan Kimia adalah penentu utama. Nilai keduanya harus ≥93 untuk bersaing. Matematika dan Fisika sebagai penunjang.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Ilmu Komputer": {
                "daya_tampung_snbp": 45, "peminat_snbp": 1400, "daya_tampung_snbt": 55, "peminat_snbt": 3800,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Matematika (terutama logika dan aljabar) adalah fondasi utama. Nilai Matematika harus ≥90 untuk kompetitif.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Hukum": {
                "daya_tampung_snbp": 60, "peminat_snbp": 1100, "daya_tampung_snbt": 70, "peminat_snbt": 2800,
                "mapel_utama": ["PKN","Sejarah","Bahasa Indonesia"],
                "mapel_pendukung": "PKN dan Bahasa Indonesia harus menonjol. Sejarah menunjukkan pemahaman konteks hukum dan kebijakan.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Akuntansi": {
                "daya_tampung_snbp": 60, "peminat_snbp": 900, "daya_tampung_snbt": 60, "peminat_snbt": 2200,
                "mapel_utama": ["Matematika","Ekonomi"],
                "mapel_pendukung": "Ekonomi dan Matematika adalah dua mapel kunci. Nilai Ekonomi menunjukkan pemahaman bisnis dasar.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Psikologi": {
                "daya_tampung_snbp": 55, "peminat_snbp": 950, "daya_tampung_snbt": 60, "peminat_snbt": 2500,
                "mapel_utama": ["Biologi","Sosiologi","Bahasa Indonesia"],
                "mapel_pendukung": "Biologi (neurologi dasar) dan Sosiologi (perilaku sosial) paling relevan. Bahasa Indonesia menunjukkan kemampuan komunikasi.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "D3 Hubungan Masyarakat": {
                "daya_tampung_snbp": 45, "peminat_snbp": 550, "daya_tampung_snbt": 55, "peminat_snbt": 1100,
                "mapel_utama": ["Bahasa Indonesia","Sosiologi","Bahasa Inggris"],
                "mapel_pendukung": "Bahasa Indonesia dan Bahasa Inggris adalah fondasi utama kompetensi humas. Sosiologi menunjang pemahaman masyarakat.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS","Bahasa"], "jenjang": "D3"
            },
        }
    },
    # ===================== UGM =====================
    "UGM": {
        "nama": "Universitas Gadjah Mada", "kota": "Yogyakarta", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Kedokteran": {
                "daya_tampung_snbp": 62, "peminat_snbp": 1850, "daya_tampung_snbt": 62, "peminat_snbt": 4200,
                "mapel_utama": ["Biologi","Kimia","Matematika"],
                "mapel_pendukung": "Biologi (anatomi, fisiologi) dan Kimia (organik, anorganik) wajib sangat tinggi ≥92. Matematika untuk analisis medis.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Kedokteran Gigi": {
                "daya_tampung_snbp": 47, "peminat_snbp": 624, "daya_tampung_snbt": 47, "peminat_snbt": 1350,
                "mapel_utama": ["Biologi","Kimia","Matematika"],
                "mapel_pendukung": "Biologi dan Kimia harus sangat kuat. Kemampuan spasial (Fisika) juga mendukung keterampilan prostodonsi.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Teknik Informatika": {
                "daya_tampung_snbp": 40, "peminat_snbp": 1200, "daya_tampung_snbt": 60, "peminat_snbt": 3200,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Matematika (logika, diskrit) sangat utama. Fisika mendukung pemahaman komputasi fisik dan elektronika.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Hukum": {
                "daya_tampung_snbp": 80, "peminat_snbp": 980, "daya_tampung_snbt": 80, "peminat_snbt": 2100,
                "mapel_utama": ["Bahasa Indonesia","PKN","Sejarah"],
                "mapel_pendukung": "Bahasa Indonesia (kemampuan argumentasi tertulis) dan PKN (dasar hukum tata negara) adalah yang paling dinilai.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Manajemen": {
                "daya_tampung_snbp": 80, "peminat_snbp": 1100, "daya_tampung_snbt": 100, "peminat_snbt": 3000,
                "mapel_utama": ["Ekonomi","Matematika"],
                "mapel_pendukung": "Ekonomi (mikro & makro) dan Matematika (statistika dasar) adalah fondasi utama studi manajemen.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Farmasi": {
                "daya_tampung_snbp": 40, "peminat_snbp": 800, "daya_tampung_snbt": 50, "peminat_snbt": 1800,
                "mapel_utama": ["Kimia","Biologi","Matematika"],
                "mapel_pendukung": "Kimia organik & anorganik paling krusial. Biologi untuk farmakologi. Matematika untuk analisis dosis dan farmakokinetik.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "D4 Teknologi Rekayasa Perangkat Lunak": {
                "daya_tampung_snbp": 30, "peminat_snbp": 400, "daya_tampung_snbt": 45, "peminat_snbt": 800,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Matematika dan logika pemrograman dari pelajaran Informatika sangat mendukung. Fisika untuk komputasi.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA","SMK-TI"], "jenjang": "D4"
            },
            "D3 Akuntansi": {
                "daya_tampung_snbp": 40, "peminat_snbp": 500, "daya_tampung_snbt": 50, "peminat_snbt": 900,
                "mapel_utama": ["Ekonomi","Matematika"],
                "mapel_pendukung": "Ekonomi (akuntansi dasar, laporan keuangan) dan Matematika (aritmatika, pembukuan) adalah mapel kunci.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPS","IPA"], "jenjang": "D3"
            },
        }
    },
    # ===================== UNAIR =====================
    "UNAIR": {
        "nama": "Universitas Airlangga", "kota": "Surabaya", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Kedokteran": {
                "daya_tampung_snbp": 55, "peminat_snbp": 1600, "daya_tampung_snbt": 55, "peminat_snbt": 3800,
                "mapel_utama": ["Biologi","Kimia","Fisika"],
                "mapel_pendukung": "Biologi & Kimia wajib sangat tinggi. Fisika untuk prinsip fisika medis (radiologi, biomedis).",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Kedokteran Gigi": {
                "daya_tampung_snbp": 50, "peminat_snbp": 714, "daya_tampung_snbt": 75, "peminat_snbt": 1592,
                "mapel_utama": ["Biologi","Kimia","Matematika"],
                "mapel_pendukung": "Biologi anatomi kepala-leher dan Kimia untuk bahan kedokteran gigi. Matematika untuk statistik klinis.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Farmasi": {
                "daya_tampung_snbp": 35, "peminat_snbp": 480, "daya_tampung_snbt": 40, "peminat_snbt": 1100,
                "mapel_utama": ["Kimia","Biologi"],
                "mapel_pendukung": "Kimia organik & anorganik sangat penting. Biologi untuk farmakologi dan toksikologi dasar.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Ilmu Hukum": {
                "daya_tampung_snbp": 90, "peminat_snbp": 750, "daya_tampung_snbt": 90, "peminat_snbt": 1800,
                "mapel_utama": ["Bahasa Indonesia","PKN"],
                "mapel_pendukung": "PKN (hukum dasar negara) dan Bahasa Indonesia (kemampuan argumentasi) adalah mapel paling relevan.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Psikologi": {
                "daya_tampung_snbp": 60, "peminat_snbp": 700, "daya_tampung_snbt": 65, "peminat_snbt": 1900,
                "mapel_utama": ["Biologi","Sosiologi","Bahasa Indonesia"],
                "mapel_pendukung": "Biologi (sistem saraf, perilaku) dan Sosiologi (interaksi sosial) sangat mendukung pemahaman psikologi.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "D4 Keselamatan dan Kesehatan Kerja": {
                "daya_tampung_snbp": 35, "peminat_snbp": 350, "daya_tampung_snbt": 40, "peminat_snbt": 750,
                "mapel_utama": ["Biologi","Fisika"],
                "mapel_pendukung": "Biologi (fisiologi kerja, ergonomi) dan Fisika (keselamatan teknis, bahaya mekanis) sangat relevan.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "D4"
            },
        }
    },
    # ===================== ITS =====================
    "ITS": {
        "nama": "Institut Teknologi Sepuluh Nopember", "kota": "Surabaya", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Teknik Informatika": {
                "daya_tampung_snbp": 45, "peminat_snbp": 900, "daya_tampung_snbt": 55, "peminat_snbt": 2800,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Matematika diskrit dan logika sangat menentukan. Fisika untuk komputasi dan elektronika dasar.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Teknik Sipil": {
                "daya_tampung_snbp": 55, "peminat_snbp": 620, "daya_tampung_snbt": 65, "peminat_snbt": 1700,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Fisika mekanika dan statika sangat utama. Matematika untuk analisis struktur dan hidrolika.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Statistika": {
                "daya_tampung_snbp": 40, "peminat_snbp": 500, "daya_tampung_snbt": 50, "peminat_snbt": 1400,
                "mapel_utama": ["Matematika"],
                "mapel_pendukung": "Matematika (statistika, probabilitas, kalkulus) adalah satu-satunya penentu utama. Nilai Matematika harus ≥88.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Teknik Elektro": {
                "daya_tampung_snbp": 50, "peminat_snbp": 700, "daya_tampung_snbt": 60, "peminat_snbt": 2000,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Fisika listrik & magnet sangat kritis untuk teknik elektro. Matematika untuk rangkaian dan sinyal.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "D4 Teknik Otomasi": {
                "daya_tampung_snbp": 35, "peminat_snbp": 320, "daya_tampung_snbt": 45, "peminat_snbt": 850,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Fisika (mekanika, elektronika) dan Matematika (kalkulus, matriks) untuk sistem kontrol otomatis.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA","SMK"], "jenjang": "D4"
            },
            "D3 Teknik Mesin": {
                "daya_tampung_snbp": 40, "peminat_snbp": 380, "daya_tampung_snbt": 50, "peminat_snbt": 900,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Fisika mekanika sangat dominan. Matematika untuk perhitungan teknik dan analisis gaya.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA","SMK"], "jenjang": "D3"
            },
        }
    },
    # ===================== UNPAD =====================
    "UNPAD": {
        "nama": "Universitas Padjadjaran", "kota": "Bandung", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Kedokteran": {
                "daya_tampung_snbp": 55, "peminat_snbp": 1400, "daya_tampung_snbt": 55, "peminat_snbt": 3600,
                "mapel_utama": ["Biologi","Kimia"],
                "mapel_pendukung": "Biologi dan Kimia harus sangat kuat (≥90). Fisika untuk konsep fisika medis. Matematika untuk analisis.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Ilmu Komunikasi": {
                "daya_tampung_snbp": 60, "peminat_snbp": 750, "daya_tampung_snbt": 70, "peminat_snbt": 1900,
                "mapel_utama": ["Bahasa Indonesia","Bahasa Inggris","Sosiologi"],
                "mapel_pendukung": "Bahasa Indonesia (menulis, berbicara) dan Bahasa Inggris (media internasional) paling penting. Sosiologi untuk konteks media.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS","Bahasa"], "jenjang": "S1"
            },
            "Farmasi": {
                "daya_tampung_snbp": 40, "peminat_snbp": 700, "daya_tampung_snbt": 50, "peminat_snbt": 1500,
                "mapel_utama": ["Kimia","Biologi"],
                "mapel_pendukung": "Kimia organik (sintesis obat) dan Biologi (farmakologi, mikrobiologi) adalah fondasi utama farmasi.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Psikologi": {
                "daya_tampung_snbp": 55, "peminat_snbp": 800, "daya_tampung_snbt": 60, "peminat_snbt": 2000,
                "mapel_utama": ["Biologi","Sosiologi"],
                "mapel_pendukung": "Biologi (neurologi, biopsikologi) dan Sosiologi (dinamika kelompok) menjadi dasar akademik psikologi.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Akuntansi": {
                "daya_tampung_snbp": 70, "peminat_snbp": 850, "daya_tampung_snbt": 80, "peminat_snbt": 2200,
                "mapel_utama": ["Matematika","Ekonomi"],
                "mapel_pendukung": "Ekonomi (pembukuan, akuntansi dasar) dan Matematika (hitungan keuangan) adalah pondasi akuntansi.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
        }
    },
    # ===================== UNDIP =====================
    "UNDIP": {
        "nama": "Universitas Diponegoro", "kota": "Semarang", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Kedokteran": {
                "daya_tampung_snbp": 55, "peminat_snbp": 1300, "daya_tampung_snbt": 55, "peminat_snbt": 3400,
                "mapel_utama": ["Biologi","Kimia","Fisika"],
                "mapel_pendukung": "Biologi dan Kimia wajib di atas 89. Fisika untuk fisika medis dan biomekanika.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Teknik Elektro": {
                "daya_tampung_snbp": 70, "peminat_snbp": 650, "daya_tampung_snbt": 80, "peminat_snbt": 1800,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Fisika listrik & elektromagnetisme adalah kunci. Matematika untuk analisis rangkaian dan sinyal.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Ilmu Hukum": {
                "daya_tampung_snbp": 100, "peminat_snbp": 900, "daya_tampung_snbt": 110, "peminat_snbt": 2500,
                "mapel_utama": ["PKN","Sejarah","Bahasa Indonesia"],
                "mapel_pendukung": "PKN (dasar hukum) dan Bahasa Indonesia (penalaran hukum tertulis) paling relevan. Sejarah hukum Indonesia juga penting.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Ilmu Komunikasi": {
                "daya_tampung_snbp": 80, "peminat_snbp": 850, "daya_tampung_snbt": 90, "peminat_snbt": 2200,
                "mapel_utama": ["Bahasa Indonesia","Sosiologi","Bahasa Inggris"],
                "mapel_pendukung": "Bahasa Indonesia dan Bahasa Inggris untuk kemampuan komunikasi multibahasa. Sosiologi untuk konteks media.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS","Bahasa"], "jenjang": "S1"
            },
            "Teknik Sipil": {
                "daya_tampung_snbp": 65, "peminat_snbp": 700, "daya_tampung_snbt": 75, "peminat_snbt": 1900,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Fisika mekanika dan statika sangat dominan. Matematika untuk kalkulus struktural dan hidrolika.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
        }
    },
    # ===================== IPB =====================
    "IPB": {
        "nama": "Institut Pertanian Bogor", "kota": "Bogor", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Teknologi Pangan": {
                "daya_tampung_snbp": 70, "peminat_snbp": 800, "daya_tampung_snbt": 80, "peminat_snbt": 2000,
                "mapel_utama": ["Kimia","Biologi","Matematika"],
                "mapel_pendukung": "Kimia pangan dan Biologi mikrobiologi adalah fondasi. Matematika untuk perhitungan formulasi produk.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Agribisnis": {
                "daya_tampung_snbp": 80, "peminat_snbp": 700, "daya_tampung_snbt": 90, "peminat_snbt": 1800,
                "mapel_utama": ["Ekonomi","Biologi","Matematika"],
                "mapel_pendukung": "Ekonomi untuk bisnis pertanian dan Biologi untuk pemahaman agronomi. Matematika untuk analisis usaha tani.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Kehutanan": {
                "daya_tampung_snbp": 80, "peminat_snbp": 600, "daya_tampung_snbt": 90, "peminat_snbt": 1400,
                "mapel_utama": ["Biologi","Kimia","Geografi"],
                "mapel_pendukung": "Biologi ekologi sangat utama. Kimia untuk analisis tanah/air. Geografi untuk pemahaman lansekap hutan.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Statistika": {
                "daya_tampung_snbp": 50, "peminat_snbp": 550, "daya_tampung_snbt": 60, "peminat_snbt": 1500,
                "mapel_utama": ["Matematika"],
                "mapel_pendukung": "Matematika (statistika, peluang, aljabar linear) adalah satu-satunya penentu utama. Nilai harus ≥86.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
        }
    },
    # ===================== UB =====================
    "UB": {
        "nama": "Universitas Brawijaya", "kota": "Malang", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Kedokteran": {
                "daya_tampung_snbp": 60, "peminat_snbp": 1400, "daya_tampung_snbt": 65, "peminat_snbt": 3500,
                "mapel_utama": ["Biologi","Kimia"],
                "mapel_pendukung": "Biologi dan Kimia sangat dominan (≥88). Fisika untuk konsep fisika medis dasar.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Manajemen": {
                "daya_tampung_snbp": 100, "peminat_snbp": 1200, "daya_tampung_snbt": 130, "peminat_snbt": 3500,
                "mapel_utama": ["Ekonomi","Matematika"],
                "mapel_pendukung": "Ekonomi (manajemen dasar, bisnis) dan Matematika (statistik bisnis) adalah dua mapel utama.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Teknik Informatika": {
                "daya_tampung_snbp": 60, "peminat_snbp": 900, "daya_tampung_snbt": 70, "peminat_snbt": 2500,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Matematika (logika, aljabar boolean) dan Fisika untuk pemahaman perangkat keras dan jaringan.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Ilmu Komunikasi": {
                "daya_tampung_snbp": 90, "peminat_snbp": 900, "daya_tampung_snbt": 100, "peminat_snbt": 2400,
                "mapel_utama": ["Bahasa Indonesia","Sosiologi","Bahasa Inggris"],
                "mapel_pendukung": "Bahasa Indonesia untuk kemampuan menulis dan berbicara publik. Bahasa Inggris untuk media global.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS","Bahasa"], "jenjang": "S1"
            },
            "Akuntansi": {
                "daya_tampung_snbp": 80, "peminat_snbp": 850, "daya_tampung_snbt": 90, "peminat_snbt": 2300,
                "mapel_utama": ["Matematika","Ekonomi"],
                "mapel_pendukung": "Ekonomi akuntansi dan Matematika keuangan menjadi fondasi utama studi akuntansi.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
        }
    },
    # ===================== UNS =====================
    "UNS": {
        "nama": "Universitas Sebelas Maret", "kota": "Surakarta", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Pendidikan Guru SD": {
                "daya_tampung_snbp": 90, "peminat_snbp": 1200, "daya_tampung_snbt": 100, "peminat_snbt": 2800,
                "mapel_utama": ["Bahasa Indonesia","IPS","PKN","Matematika"],
                "mapel_pendukung": "Bahasa Indonesia (komunikasi pedagogik) dan Matematika (mengajar numerasi) paling utama. IPS dan PKN untuk wawasan kebangsaan.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS","Bahasa"], "jenjang": "S1"
            },
            "Ilmu Hukum": {
                "daya_tampung_snbp": 100, "peminat_snbp": 950, "daya_tampung_snbt": 110, "peminat_snbt": 2600,
                "mapel_utama": ["PKN","Sejarah","Bahasa Indonesia"],
                "mapel_pendukung": "PKN (sistem hukum Indonesia) dan Bahasa Indonesia (argumentasi hukum tertulis) adalah yang paling dinilai.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Teknik Industri": {
                "daya_tampung_snbp": 55, "peminat_snbp": 700, "daya_tampung_snbt": 65, "peminat_snbt": 1800,
                "mapel_utama": ["Matematika","Fisika","Ekonomi"],
                "mapel_pendukung": "Matematika (optimasi, statistik) dan Fisika untuk sistem produksi. Ekonomi untuk manajemen biaya industri.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Manajemen": {
                "daya_tampung_snbp": 90, "peminat_snbp": 950, "daya_tampung_snbt": 100, "peminat_snbt": 2500,
                "mapel_utama": ["Ekonomi","Matematika"],
                "mapel_pendukung": "Ekonomi bisnis dan Matematika statistika adalah dua mapel kunci untuk studi manajemen.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
        }
    },
    # ===================== UNSOED =====================
    "UNSOED": {
        "nama": "Universitas Jenderal Soedirman", "kota": "Purwokerto", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Kedokteran": {
                "daya_tampung_snbp": 35, "peminat_snbp": 900, "daya_tampung_snbt": 40, "peminat_snbt": 2500,
                "mapel_utama": ["Biologi","Kimia","Fisika"],
                "mapel_pendukung": "Biologi dan Kimia harus tinggi (≥85). Fisika untuk fisika medis. RS Margono Soekarjo sebagai RS pendidikan.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Ilmu Hukum": {
                "daya_tampung_snbp": 120, "peminat_snbp": 800, "daya_tampung_snbt": 130, "peminat_snbt": 2000,
                "mapel_utama": ["PKN","Bahasa Indonesia","Sejarah"],
                "mapel_pendukung": "PKN (konstitusi, tata hukum) dan Bahasa Indonesia (kemampuan argumentasi) adalah mapel paling relevan.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Teknik Informatika": {
                "daya_tampung_snbp": 65, "peminat_snbp": 700, "daya_tampung_snbt": 75, "peminat_snbt": 1800,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Matematika (logika pemrograman, aljabar boolean) dan Fisika (elektronika dasar) sangat mendukung.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA","SMK-TI"], "jenjang": "S1"
            },
            "Manajemen": {
                "daya_tampung_snbp": 100, "peminat_snbp": 850, "daya_tampung_snbt": 110, "peminat_snbt": 2200,
                "mapel_utama": ["Ekonomi","Matematika"],
                "mapel_pendukung": "Ekonomi bisnis dan Matematika untuk kalkulasi bisnis serta analisis keuangan dasar.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Agroteknologi": {
                "daya_tampung_snbp": 90, "peminat_snbp": 600, "daya_tampung_snbt": 100, "peminat_snbt": 1400,
                "mapel_utama": ["Biologi","Kimia"],
                "mapel_pendukung": "Biologi (fisiologi tanaman, ekologi) dan Kimia (tanah, pupuk) sangat relevan untuk teknologi pertanian.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Ilmu Komunikasi": {
                "daya_tampung_snbp": 90, "peminat_snbp": 750, "daya_tampung_snbt": 100, "peminat_snbt": 1900,
                "mapel_utama": ["Bahasa Indonesia","Sosiologi"],
                "mapel_pendukung": "Bahasa Indonesia (komunikasi tulis-lisan) dan Sosiologi (masyarakat & media) adalah dasar ilmu komunikasi.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS","Bahasa"], "jenjang": "S1"
            },
            "Akuntansi": {
                "daya_tampung_snbp": 90, "peminat_snbp": 700, "daya_tampung_snbt": 100, "peminat_snbt": 1800,
                "mapel_utama": ["Ekonomi","Matematika"],
                "mapel_pendukung": "Ekonomi akuntansi dan Matematika keuangan adalah fondasi langsung studi akuntansi di perguruan tinggi.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "D4 Keselamatan dan Kesehatan Kerja": {
                "daya_tampung_snbp": 40, "peminat_snbp": 350, "daya_tampung_snbt": 50, "peminat_snbt": 800,
                "mapel_utama": ["Biologi","Fisika","Kimia"],
                "mapel_pendukung": "Biologi (fisiologi kerja), Fisika (keselamatan mekanis), dan Kimia (hazardous material) sangat relevan.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "D4"
            },
            "D3 Teknik Sipil": {
                "daya_tampung_snbp": 50, "peminat_snbp": 400, "daya_tampung_snbt": 60, "peminat_snbt": 900,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Fisika mekanika dan Matematika geometri/kalkulus adalah dasar teknik sipil di level vokasi.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA","SMK"], "jenjang": "D3"
            },
        }
    },
    # ===================== UNNES =====================
    "UNNES": {
        "nama": "Universitas Negeri Semarang", "kota": "Semarang", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Pendidikan Matematika": {
                "daya_tampung_snbp": 80, "peminat_snbp": 700, "daya_tampung_snbt": 90, "peminat_snbt": 1900,
                "mapel_utama": ["Matematika"],
                "mapel_pendukung": "Matematika (semua cabang: aljabar, geometri, statistika) adalah mapel utama yang harus sangat menonjol (≥82).",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Pendidikan Bahasa Inggris": {
                "daya_tampung_snbp": 80, "peminat_snbp": 650, "daya_tampung_snbt": 90, "peminat_snbt": 1700,
                "mapel_utama": ["Bahasa Inggris","Bahasa Indonesia"],
                "mapel_pendukung": "Bahasa Inggris harus sangat kuat (≥85). Bahasa Indonesia untuk pedagogi mengajar bahasa.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS","Bahasa"], "jenjang": "S1"
            },
            "Ilmu Hukum": {
                "daya_tampung_snbp": 100, "peminat_snbp": 700, "daya_tampung_snbt": 110, "peminat_snbt": 1800,
                "mapel_utama": ["PKN","Sejarah","Bahasa Indonesia"],
                "mapel_pendukung": "PKN dan Bahasa Indonesia untuk dasar argumentasi hukum. Sejarah untuk konteks perkembangan hukum Indonesia.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
        }
    },
    # ===================== UNY =====================
    "UNY": {
        "nama": "Universitas Negeri Yogyakarta", "kota": "Yogyakarta", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Pendidikan Teknik Informatika": {
                "daya_tampung_snbp": 70, "peminat_snbp": 650, "daya_tampung_snbt": 80, "peminat_snbt": 1700,
                "mapel_utama": ["Matematika","Fisika"],
                "mapel_pendukung": "Matematika (logika, komputasi) dan Fisika (elektronika) mendukung kompetensi mengajar TI di SMK.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA","SMK-TI"], "jenjang": "S1"
            },
            "Psikologi": {
                "daya_tampung_snbp": 65, "peminat_snbp": 700, "daya_tampung_snbt": 75, "peminat_snbt": 1900,
                "mapel_utama": ["Biologi","Sosiologi","Bahasa Indonesia"],
                "mapel_pendukung": "Biologi (dasar psikofisiologi) dan Sosiologi (dinamika kelompok) adalah mapel paling relevan untuk psikologi.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Manajemen": {
                "daya_tampung_snbp": 80, "peminat_snbp": 750, "daya_tampung_snbt": 90, "peminat_snbt": 2000,
                "mapel_utama": ["Ekonomi","Matematika"],
                "mapel_pendukung": "Ekonomi untuk dasar bisnis dan Matematika untuk analisis data bisnis serta statistika manajerial.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
        }
    },
    # ===================== UM =====================
    "UM": {
        "nama": "Universitas Negeri Malang", "kota": "Malang", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Pendidikan Matematika": {
                "daya_tampung_snbp": 75, "peminat_snbp": 650, "daya_tampung_snbt": 85, "peminat_snbt": 1700,
                "mapel_utama": ["Matematika"],
                "mapel_pendukung": "Matematika (semua bidang: aljabar, geometri, kalkulus, statistika) adalah satu-satunya penentu utama (≥80).",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Desain Komunikasi Visual": {
                "daya_tampung_snbp": 60, "peminat_snbp": 600, "daya_tampung_snbt": 70, "peminat_snbt": 1500,
                "mapel_utama": ["Seni Rupa","Matematika","Bahasa Indonesia"],
                "mapel_pendukung": "Seni Rupa/Prakarya menunjukkan bakat desain. Matematika untuk geometri desain. Bahasa Indonesia untuk copywriting.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA","IPS","Bahasa"], "jenjang": "S1"
            },
        }
    },
    # ===================== UNEJ =====================
    "UNEJ": {
        "nama": "Universitas Jember", "kota": "Jember", "akreditasi_inst": "UNGGUL",
        "prodi": {
            "Kedokteran Gigi": {
                "daya_tampung_snbp": 40, "peminat_snbp": 500, "daya_tampung_snbt": 50, "peminat_snbt": 1200,
                "mapel_utama": ["Biologi","Kimia"],
                "mapel_pendukung": "Biologi (anatomi, sel) dan Kimia (bahan gigi, farmakologi dasar) adalah mapel utama kedokteran gigi.",
                "rumpun": "IPA", "jurusan_sma_cocok": ["IPA"], "jenjang": "S1"
            },
            "Agribisnis": {
                "daya_tampung_snbp": 80, "peminat_snbp": 550, "daya_tampung_snbt": 90, "peminat_snbt": 1300,
                "mapel_utama": ["Ekonomi","Biologi"],
                "mapel_pendukung": "Ekonomi untuk manajemen usaha pertanian dan Biologi untuk ilmu tanaman dan budidaya.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
            "Ilmu Hukum": {
                "daya_tampung_snbp": 100, "peminat_snbp": 650, "daya_tampung_snbt": 110, "peminat_snbt": 1600,
                "mapel_utama": ["PKN","Bahasa Indonesia"],
                "mapel_pendukung": "PKN dan Bahasa Indonesia adalah mapel paling relevan untuk dasar studi hukum.",
                "rumpun": "IPS", "jurusan_sma_cocok": ["IPA","IPS"], "jenjang": "S1"
            },
        }
    },
}

for univ, univ_info in UNIVERSITAS_DATA.items():
    for prodi, prodi_info in univ_info['prodi'].items():
        rasio_snbp = prodi_info['peminat_snbp'] / max(prodi_info['daya_tampung_snbp'], 1)
        rasio_snbt = prodi_info['peminat_snbt'] / max(prodi_info['daya_tampung_snbt'], 1)
        if 'pg_raport' not in prodi_info:
            prodi_info['pg_raport'] = round(80 + min(15, rasio_snbp * 0.3), 1)
        if 'pg_utbk_snbt' not in prodi_info:
            prodi_info['pg_utbk_snbt'] = int(550 + min(250, rasio_snbt * 5))

def cf_combine(cf1, cf2):
    if cf1 >= 0 and cf2 >= 0: return cf1 + cf2 * (1 - cf1)
    elif cf1 < 0 and cf2 < 0: return cf1 + cf2 * (1 + cf1)
    else: return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))

def cf_list_combine(cf_list):
    if not cf_list: return 0.0
    result = cf_list[0]
    for cf in cf_list[1:]: result = cf_combine(result, cf)
    return result

def hitung_rata_rapor(sem):
    valid = [v for v in sem if v is not None and v > 0]
    return sum(valid) / len(valid) if valid else 0

def tren_nilai(sem):
    valid = [v for v in sem if v is not None and v > 0]
    if len(valid) < 2: return "stabil"
    diffs = [valid[i+1]-valid[i] for i in range(len(valid)-1)]
    avg = sum(diffs)/len(diffs)
    return "naik" if avg > 1.5 else ("turun" if avg < -1.5 else "stabil")

def rasio_persaingan(peminat, daya_tampung):
    return peminat / max(daya_tampung, 1)

def label_cf(cf):
    pct = cf * 100
    if pct >= 75: return "Sangat Tinggi", "cf-sangat-tinggi"
    elif pct >= 55: return "Tinggi", "cf-tinggi"
    elif pct >= 35: return "Sedang", "cf-sedang"
    elif pct >= 15: return "Rendah", "cf-rendah"
    else: return "Sangat Rendah", "cf-sangat-rendah"

#  SNBP
def inferensi_snbp(data, prodi_info):
    cf_list, pengurang, alasan = [], [], []
    rata_rapor  = hitung_rata_rapor(data['semester'])
    tren        = tren_nilai(data['semester'])
    akreditasi  = data['akreditasi_sekolah']
    peringkat   = data['peringkat_sekolah']
    kesesuaian  = data['kesesuaian_jurusan']
    nilai_mapel = data['nilai_mapel_pendukung']
    alumni      = data['alumni_diterima']
    tdk_daftar  = data.get('alumni_tdk_daftar', False)
    prestasi    = data.get('prestasi', [])
    pg_raport   = prodi_info['pg_raport']
    rasio       = rasio_persaingan(prodi_info['peminat_snbp'], prodi_info['daya_tampung_snbp'])

    # Akreditasi
    if akreditasi == "A":
        cf_list.append(0.25); alasan.append(("✅ R-A1","+0.25","Akreditasi A — kuota SNBP lebih besar (5% eksklusif dari daya tampung)"))
    elif akreditasi == "B":
        cf_list.append(0.12); alasan.append(("✅ R-A2","+0.12","Akreditasi B — mendapat kuota SNBP meski lebih kecil"))
    else:
        cf_list.append(0.05); pengurang.append(0.08)
        alasan.append(("⚠️ R-A3","+0.05/-0.08","Akreditasi C — kuota SNBP sangat terbatas"))

    # Peringkat
    if peringkat == 1:
        cf_list.append(0.20); alasan.append(("✅ R-B1","+0.20","Sekolah 10 besar kab/kota — lebih diunggulkan dalam seleksi"))
    elif peringkat == 2:
        cf_list.append(0.10); alasan.append(("✅ R-B2","+0.10","Sekolah 20 besar kab/kota — cukup kompetitif"))
    else:
        pengurang.append(0.05); alasan.append(("⚠️ R-B3","-0.05","Sekolah di luar 20 besar kab/kota — kuota lebih ketat"))

    # Nilai Rapor vs PG
    selisih = rata_rapor - pg_raport
    if selisih >= 3:
        cf_list.append(0.30); alasan.append(("✅ R-C1","+0.30",f"Rata-rata rapor ({rata_rapor:.2f}) sangat di atas PG ({pg_raport}) — margin aman +{selisih:.1f}"))
    elif 0 <= selisih < 3:
        cf_list.append(0.18); alasan.append(("✅ R-C2","+0.18",f"Rata-rata rapor ({rata_rapor:.2f}) di atas PG ({pg_raport}) — memenuhi syarat dasar"))
    elif -3 <= selisih < 0:
        cf_list.append(0.05); pengurang.append(0.12)
        alasan.append(("⚠️ R-C3","+0.05/-0.12",f"Rapor ({rata_rapor:.2f}) sedikit di bawah PG ({pg_raport}) — risiko cukup tinggi"))
    else:
        pengurang.append(0.25); alasan.append(("❌ R-C4","-0.25",f"Rapor ({rata_rapor:.2f}) jauh di bawah PG ({pg_raport}) — kemungkinan tidak lolos besar"))

    # Kenaikan nilai rapor
    if tren == "naik":
        cf_list.append(0.10); alasan.append(("✅ R-D1","+0.10","Tren nilai NAIK — dinilai positif sebagai perbaikan konsisten"))
    elif tren == "stabil":
        cf_list.append(0.05); alasan.append(("✅ R-D2","+0.05","Tren nilai STABIL — tidak ada penurunan signifikan"))
    else:
        pengurang.append(0.12); alasan.append(("❌ R-D3","-0.12","Tren nilai TURUN — faktor risiko signifikan dalam seleksi SNBP"))

    # Kesesuaian Jurusan
    if kesesuaian == "Sangat Sesuai":
        cf_list.append(0.15); alasan.append(("✅ R-E1","+0.15","Jurusan SMA Sangat Sesuai dengan prodi tujuan"))
    elif kesesuaian == "Sesuai":
        cf_list.append(0.08); alasan.append(("✅ R-E2","+0.08","Jurusan SMA Sesuai dengan prodi tujuan"))
    else:
        pengurang.append(0.15); alasan.append(("❌ R-E3","-0.15","Jurusan SMA Kurang Sesuai — berisiko tidak memenuhi persyaratan"))

    # Nilai Mapel Pendukung
    if nilai_mapel >= 90:
        cf_list.append(0.12); alasan.append(("✅ R-F1","+0.12",f"Nilai mapel pendukung sangat tinggi ({nilai_mapel}) — keunggulan kompetitif"))
    elif nilai_mapel >= 80:
        cf_list.append(0.07); alasan.append(("✅ R-F2","+0.07",f"Nilai mapel pendukung baik ({nilai_mapel})"))
    elif nilai_mapel < 70:
        pengurang.append(0.08); alasan.append(("❌ R-F3","-0.08",f"Nilai mapel pendukung rendah ({nilai_mapel}) — perlu ditingkatkan"))

    # Alumni
    if alumni >= 5:
        cf_list.append(0.15); alasan.append(("✅ R-G1","+0.15",f"Ada {alumni} alumni diterima — rekam jejak sekolah sangat baik"))
    elif alumni >= 2:
        cf_list.append(0.08); alasan.append(("✅ R-G2","+0.08",f"{alumni} alumni diterima — sekolah punya rekam jejak di prodi ini"))
    elif alumni == 1:
        cf_list.append(0.04); alasan.append(("✅ R-G3","+0.04","1 alumni diterima — ada preseden, meski kecil"))
    else:
        pengurang.append(0.05); alasan.append(("⚠️ R-G4","-0.05","Tidak ada alumni yang diterima — kuota bisa diprioritaskan sekolah lain"))

    if tdk_daftar:
        pengurang.append(0.08); alasan.append(("⚠️ R-G5","-0.08","Ada alumni diterima SNBP tapi tidak daftar ulang — mengurangi kuota sekolah"))

    # Rasio Persaingan
    if rasio >= 30:
        pengurang.append(0.12); alasan.append(("❌ R-H1",f"-0.12",f"Persaingan sangat ketat (1:{rasio:.0f}) — daya tampung sangat terbatas"))
    elif rasio >= 15:
        pengurang.append(0.06); alasan.append(("⚠️ R-H2",f"-0.06",f"Persaingan cukup ketat (1:{rasio:.0f})"))
    else:
        alasan.append(("✅ R-H3","0.00",f"Tingkat persaingan moderat (1:{rasio:.0f})"))

    # Prestasi
    if "olimpiade_nasional" in prestasi:
        cf_list.append(0.20); alasan.append(("R-I1","+0.20","Juara olimpiade tingkat nasional — nilai tambah sangat signifikan"))
    if "olimpiade_provinsi" in prestasi:
        cf_list.append(0.12); alasan.append(("R-I2","+0.12","Juara olimpiade tingkat provinsi"))
    if "olimpiade_kota" in prestasi:
        cf_list.append(0.06); alasan.append(("R-I3","+0.06","Juara olimpiade tingkat kota/kabupaten"))
    if "olahraga_nasional" in prestasi:
        cf_list.append(0.10); alasan.append(("R-I4","+0.10","Prestasi olahraga tingkat nasional"))
    if "seni_nasional" in prestasi:
        cf_list.append(0.08); alasan.append(("R-I5","+0.08","Prestasi seni/budaya tingkat nasional"))

    cf_pos = cf_list_combine(cf_list) if cf_list else 0.0
    total_neg = sum(pengurang)
    cf_final = max(0.0, min(1.0, cf_pos - total_neg))
    return round(cf_final,3), alasan, round(cf_pos,3), round(total_neg,3)

# SNBT
def inferensi_snbt(data, prodi_info):
    cf_list, pengurang, alasan = [], [], []

    skor_bind   = data.get('skor_b_indo', 0)
    skor_bing   = data.get('skor_b_inggris', 0)
    skor_matpen = data.get('skor_mat_penalaran', 0)
    skor_pu     = data.get('skor_penalaran_umum', 0)
    skor_ppu    = data.get('skor_ppu', 0)
    skor_pk     = data.get('skor_pk', 0)
    skor_pbm    = data.get('skor_pbm', 0)
    kesesuaian  = data.get('kesesuaian_jurusan', 'Sesuai')
    akreditasi  = data.get('akreditasi_sekolah', 'B')

    pg_utbk = prodi_info['pg_utbk_snbt']
    rasio   = rasio_persaingan(prodi_info['peminat_snbt'], prodi_info['daya_tampung_snbt'])

    # Hitung rata-rata 7 subtest
    subtest_scores = [skor_bind, skor_bing, skor_matpen, skor_pu, skor_ppu, skor_pk, skor_pbm]
    valid_scores = [s for s in subtest_scores if s > 0]
    skor_total = sum(valid_scores) / len(valid_scores) if valid_scores else 0

    selisih = skor_total - pg_utbk

    # Skor UTBK vs PG
    if selisih >= 30:
        cf_list.append(0.50); alasan.append(("✅ R-A1","+0.50",f"Rata-rata UTBK ({skor_total:.1f}) sangat di atas PG ({pg_utbk}) — margin aman +{selisih:.1f}"))
    elif selisih >= 10:
        cf_list.append(0.38); alasan.append(("✅ R-A2","+0.38",f"Rata-rata UTBK ({skor_total:.1f}) di atas PG ({pg_utbk}) — cukup aman"))
    elif 0 <= selisih < 10:
        cf_list.append(0.25); alasan.append(("⚠️ R-A3","+0.25",f"Rata-rata UTBK ({skor_total:.1f}) tipis di atas PG ({pg_utbk}) — batas rawan"))
    elif -20 <= selisih < 0:
        cf_list.append(0.10); pengurang.append(0.12)
        alasan.append(("❌ R-A4","+0.10/-0.12",f"Rata-rata UTBK ({skor_total:.1f}) sedikit di bawah PG ({pg_utbk})"))
    elif -40 <= selisih < -20:
        pengurang.append(0.18); alasan.append(("❌ R-A5","-0.18",f"Rata-rata UTBK ({skor_total:.1f}) di bawah PG ({pg_utbk}) — peluang kecil"))
    else:
        pengurang.append(0.30); alasan.append(("❌ R-A6","-0.30",f"Rata-rata UTBK ({skor_total:.1f}) jauh di bawah PG ({pg_utbk})"))

    # Skor individual
    alasan.append(("INFO","—",f"Rincian skor: B.Indo={skor_bind}, B.Ing={skor_bing}, MatPen={skor_matpen}, PU={skor_pu}, PPU={skor_ppu}, PK={skor_pk}, PBM={skor_pbm}"))

    rumpun = prodi_info.get('rumpun','IPA')
    if skor_pu >= 700: cf_list.append(0.10); alasan.append(("✅ R-B1","+0.10",f"Penalaran Umum tinggi ({skor_pu}) — komponen utama TPS"))
    elif skor_pu < 550: pengurang.append(0.07); alasan.append(("❌ R-B2","-0.07",f"Penalaran Umum rendah ({skor_pu}) — perlu latihan intensif"))

    if rumpun == "IPA":
        if skor_matpen >= 700: cf_list.append(0.12); alasan.append(("✅ R-B3","+0.12",f"Penalaran Matematika tinggi ({skor_matpen}) — sangat relevan untuk SAINTEK"))
        elif skor_matpen < 550: pengurang.append(0.10); alasan.append(("❌ R-B4","-0.10",f"Penalaran Matematika rendah ({skor_matpen}) — krusial untuk SAINTEK"))
        if skor_pk >= 680: cf_list.append(0.08); alasan.append(("✅ R-B5","+0.08",f"Pengetahuan Kuantitatif tinggi ({skor_pk}) — mendukung prodi eksakta"))
    else:
        if skor_bind >= 680: cf_list.append(0.08); alasan.append(("✅ R-B6","+0.08",f"Literasi B.Indonesia tinggi ({skor_bind}) — sangat relevan untuk SOSHUM"))
        if skor_ppu >= 680: cf_list.append(0.07); alasan.append(("✅ R-B7","+0.07",f"PPU tinggi ({skor_ppu}) — sangat relevan untuk SOSHUM"))
        if skor_pbm >= 680: cf_list.append(0.06); alasan.append(("✅ R-B8","+0.06",f"Pemahaman Bacaan & Menulis tinggi ({skor_pbm}) — mendukung literasi SOSHUM"))

    if skor_bing >= 680: cf_list.append(0.06); alasan.append(("✅ R-B9","+0.06",f"Literasi B.Inggris tinggi ({skor_bing})"))

    # Persaingan
    if rasio >= 50: pengurang.append(0.15); alasan.append(("❌ R-D1",f"-0.15",f"Persaingan SNBT sangat ketat (1:{rasio:.0f}) — prodi sangat favorit"))
    elif rasio >= 25: pengurang.append(0.08); alasan.append(("⚠️ R-D2",f"-0.08",f"Persaingan SNBT ketat (1:{rasio:.0f})"))
    else: alasan.append(("✅ R-D3","0.00",f"Persaingan SNBT moderat (1:{rasio:.0f})"))

    cf_pos = cf_list_combine(cf_list) if cf_list else 0.0
    total_neg = sum(pengurang)
    cf_final = max(0.0, min(1.0, cf_pos - total_neg))
    return round(cf_final,3), alasan, round(cf_pos,3), round(total_neg,3), round(skor_total,1)

@app.route('/')
def index():
    return render_template('index.html', UNIVERSITAS_DATA=UNIVERSITAS_DATA)

@app.route('/get_prodi/<univ_id>')
def get_prodi(univ_id):
    prodi_list = list(UNIVERSITAS_DATA.get(univ_id,{}).get('prodi',{}).keys())
    return jsonify(prodi_list)

@app.route('/snbp', methods=['GET','POST'])
def snbp_form():
    if request.method == 'GET':
        return render_template('snbp_form.html', UNIVERSITAS_DATA=UNIVERSITAS_DATA)

    errors = []
    univ1  = request.form.get('univ1',''); prodi1 = request.form.get('prodi1','')
    univ2  = request.form.get('univ2',''); prodi2 = request.form.get('prodi2','')
    if not univ1 or not prodi1: errors.append("Pilihan 1: Universitas dan Program Studi wajib dipilih.")
    if not univ2 or not prodi2: errors.append("Pilihan 2: Universitas dan Program Studi wajib dipilih.")

    semester = []
    for i in range(1,6):
        v = request.form.get(f'sem{i}','')
        try: semester.append(float(v) if v.strip() else 0)
        except: semester.append(0)

    if all(v==0 for v in semester): errors.append("Nilai rapor minimal satu semester harus diisi.")

    try:
        akreditasi  = request.form.get('akreditasi','B')
        peringkat   = int(request.form.get('peringkat','3'))
        nilai_mapel = float(request.form.get('nilai_mapel','75'))
        alumni_p1   = int(request.form.get('alumni_p1','0'))
        alumni_p2   = int(request.form.get('alumni_p2','0'))
        tdk1        = request.form.get('alumni_tdk_daftar1','') == 'ya'
        tdk2        = request.form.get('alumni_tdk_daftar2','') == 'ya'
        kesesuaian1 = request.form.get('kesesuaian1','Sesuai')
        kesesuaian2 = request.form.get('kesesuaian2','Sesuai')
        prestasi    = request.form.getlist('prestasi')
    except:
        errors.append("Data tidak valid.")
        return render_template('snbp_form.html', UNIVERSITAS_DATA=UNIVERSITAS_DATA, errors=errors)

    if errors:
        return render_template('snbp_form.html', UNIVERSITAS_DATA=UNIVERSITAS_DATA, errors=errors)

    pi1 = UNIVERSITAS_DATA[univ1]['prodi'][prodi1]
    pi2 = UNIVERSITAS_DATA[univ2]['prodi'][prodi2]

    d1 = {'semester':semester,'akreditasi_sekolah':akreditasi,'peringkat_sekolah':peringkat,
          'nilai_mapel_pendukung':nilai_mapel,'alumni_diterima':alumni_p1,'alumni_tdk_daftar':tdk1,
          'kesesuaian_jurusan':kesesuaian1,'prestasi':prestasi}
    d2 = {'semester':semester,'akreditasi_sekolah':akreditasi,'peringkat_sekolah':peringkat,
          'nilai_mapel_pendukung':nilai_mapel,'alumni_diterima':alumni_p2,'alumni_tdk_daftar':tdk2,
          'kesesuaian_jurusan':kesesuaian2,'prestasi':prestasi}

    cf1,al1,cp1,cn1 = inferensi_snbp(d1,pi1)
    cf2,al2,cp2,cn2 = inferensi_snbp(d2,pi2)
    l1,b1 = label_cf(cf1); l2,b2 = label_cf(cf2)
    rata_rapor = hitung_rata_rapor(semester)
    tren = tren_nilai(semester)

    return render_template('hasil.html',
        jalur="SNBP",
        univ1=UNIVERSITAS_DATA[univ1]['nama'], prodi1=prodi1,
        cf1=round(cf1*100,1), label1=l1, badge1=b1, alasan1=al1,
        pg1=pi1['pg_raport'], rasio1=round(rasio_persaingan(pi1['peminat_snbp'],pi1['daya_tampung_snbp']),1),
        dt1=pi1['daya_tampung_snbp'], pm1=pi1['peminat_snbp'],
        mapel1=pi1.get('mapel_utama',[]), mapel_info1=pi1.get('mapel_pendukung',''),
        univ2=UNIVERSITAS_DATA[univ2]['nama'], prodi2=prodi2,
        cf2=round(cf2*100,1), label2=l2, badge2=b2, alasan2=al2,
        pg2=pi2['pg_raport'], rasio2=round(rasio_persaingan(pi2['peminat_snbp'],pi2['daya_tampung_snbp']),1),
        dt2=pi2['daya_tampung_snbp'], pm2=pi2['peminat_snbp'],
        mapel2=pi2.get('mapel_utama',[]), mapel_info2=pi2.get('mapel_pendukung',''),
        rata_rapor=round(rata_rapor,2), tren=tren, semester=semester, akreditasi=akreditasi,
    )

@app.route('/snbt', methods=['GET','POST'])
def snbt_form():
    if request.method == 'GET':
        return render_template('snbt_form.html', UNIVERSITAS_DATA=UNIVERSITAS_DATA)

    errors = []
    univ1=request.form.get('univ1',''); prodi1=request.form.get('prodi1','')
    univ2=request.form.get('univ2',''); prodi2=request.form.get('prodi2','')
    univ3=request.form.get('univ3',''); prodi3=request.form.get('prodi3','')
    univ4=request.form.get('univ4',''); prodi4=request.form.get('prodi4','')

    if not univ1 or not prodi1: errors.append("Pilihan 1: Universitas dan Program Studi wajib dipilih.")
    if not univ2 or not prodi2: errors.append("Pilihan 2: Universitas dan Program Studi wajib dipilih.")

    try:
        skor_bind   = float(request.form.get('skor_b_indo',0) or 0)
        skor_bing   = float(request.form.get('skor_b_inggris',0) or 0)
        skor_matpen = float(request.form.get('skor_mat_penalaran',0) or 0)
        skor_pu     = float(request.form.get('skor_penalaran_umum',0) or 0)
        skor_ppu    = float(request.form.get('skor_ppu',0) or 0)
        skor_pk     = float(request.form.get('skor_pk',0) or 0)
        skor_pbm    = float(request.form.get('skor_pbm',0) or 0)
    except:
        errors.append("Skor UTBK tidak valid.")

    kes1 = request.form.get('kesesuaian1', 'Sesuai')
    kes2 = request.form.get('kesesuaian2', 'Sesuai')
    kes3 = request.form.get('kesesuaian3', 'Sesuai')
    kes4 = request.form.get('kesesuaian4', 'Sesuai')

    if errors:
        return render_template('snbt_form.html', UNIVERSITAS_DATA=UNIVERSITAS_DATA, errors=errors)

    base_data = {'skor_b_indo':skor_bind,'skor_b_inggris':skor_bing,'skor_mat_penalaran':skor_matpen,
                 'skor_penalaran_umum':skor_pu,'skor_ppu':skor_ppu,'skor_pk':skor_pk,'skor_pbm':skor_pbm,}

    pi1 = UNIVERSITAS_DATA[univ1]['prodi'][prodi1]
    cf1,al1,_,_,st1 = inferensi_snbt({**base_data,'kesesuaian_jurusan':kes1}, pi1)
    l1,b1 = label_cf(cf1)

    pi2 = UNIVERSITAS_DATA[univ2]['prodi'][prodi2]
    cf2,al2,_,_,st2 = inferensi_snbt({**base_data,'kesesuaian_jurusan':kes2}, pi2)
    l2,b2 = label_cf(cf2)

    cf3,al3,l3,b3,st3,pi3,univ3_nama = 0,[],'',' ',0,{},''
    if univ3 and prodi3 and univ3 in UNIVERSITAS_DATA and prodi3 in UNIVERSITAS_DATA[univ3]['prodi']:
        pi3 = UNIVERSITAS_DATA[univ3]['prodi'][prodi3]
        cf3,al3,_,_,st3 = inferensi_snbt({**base_data,'kesesuaian_jurusan':kes3}, pi3)
        l3,b3 = label_cf(cf3); univ3_nama = UNIVERSITAS_DATA[univ3]['nama']

    cf4,al4,l4,b4,st4,pi4,univ4_nama = 0,[],'',' ',0,{},''
    if univ4 and prodi4 and univ4 in UNIVERSITAS_DATA and prodi4 in UNIVERSITAS_DATA[univ4]['prodi']:
        pi4 = UNIVERSITAS_DATA[univ4]['prodi'][prodi4]
        cf4,al4,_,_,st4 = inferensi_snbt({**base_data,'kesesuaian_jurusan':kes4}, pi4)
        l4,b4 = label_cf(cf4); univ4_nama = UNIVERSITAS_DATA[univ4]['nama']

    # Rata-rata skor (semua 7 subtest)
    all_scores = [skor_bind,skor_bing,skor_matpen,skor_pu,skor_ppu,skor_pk,skor_pbm]
    valid = [s for s in all_scores if s > 0]
    skor_avg = round(sum(valid)/len(valid),1) if valid else 0

    return render_template('hasil.html',
        jalur="SNBT",
        univ1=UNIVERSITAS_DATA[univ1]['nama'], prodi1=prodi1,
        cf1=round(cf1*100,1), label1=l1, badge1=b1, alasan1=al1,
        pg1=pi1['pg_utbk_snbt'], rasio1=round(rasio_persaingan(pi1['peminat_snbt'],pi1['daya_tampung_snbt']),1),
        dt1=pi1['daya_tampung_snbt'], pm1=pi1['peminat_snbt'], skor_total1=st1,
        univ2=UNIVERSITAS_DATA[univ2]['nama'], prodi2=prodi2,
        cf2=round(cf2*100,1), label2=l2, badge2=b2, alasan2=al2,
        pg2=pi2['pg_utbk_snbt'], rasio2=round(rasio_persaingan(pi2['peminat_snbt'],pi2['daya_tampung_snbt']),1),
        dt2=pi2['daya_tampung_snbt'], pm2=pi2['peminat_snbt'], skor_total2=st2,
        univ3=univ3_nama, prodi3=prodi3,
        cf3=round(cf3*100,1), label3=l3, badge3=b3, alasan3=al3,
        pg3=pi3.get('pg_utbk_snbt',0), rasio3=round(rasio_persaingan(pi3.get('peminat_snbt',1),pi3.get('daya_tampung_snbt',1)),1),
        dt3=pi3.get('daya_tampung_snbt',0), pm3=pi3.get('peminat_snbt',0), skor_total3=st3,
        univ4=univ4_nama, prodi4=prodi4,
        cf4=round(cf4*100,1), label4=l4, badge4=b4, alasan4=al4,
        pg4=pi4.get('pg_utbk_snbt',0), rasio4=round(rasio_persaingan(pi4.get('peminat_snbt',1),pi4.get('daya_tampung_snbt',1)),1),
        dt4=pi4.get('daya_tampung_snbt',0), pm4=pi4.get('peminat_snbt',0), skor_total4=st4,
        skor_avg=skor_avg,
        skor_bind=skor_bind, skor_bing=skor_bing, skor_matpen=skor_matpen,
        skor_pu=skor_pu, skor_ppu=skor_ppu, skor_pk=skor_pk, skor_pbm=skor_pbm,
    )

if __name__ == '__main__':
    app.run(debug=True, port=5002)
