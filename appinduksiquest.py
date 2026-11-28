"""
INDUKSI QUEST - Game latihan induksi matematika
Mata kuliah Himpunan dan Logika, Prodi Statistika

Cara jalan:  streamlit run app.py
"""

import random
import streamlit as st

st.set_page_config(page_title="Induksi Quest", page_icon="🧮", layout="centered")

# ============================================================
# 1. PENGATURAN DASAR (ubah angka di sini kalau mau ganti aturan)
# ============================================================
NYAWA_AWAL = 5      # nyawa saat mulai
NYAWA_MAKS = 5      # nyawa tidak boleh lebih dari ini
BONUS_COMBO = 10    # bonus kalau 3 tahap benar berturut-turut
BATAS_SEDIKIT_SALAH = 2  # salah 0 = jenius, 1 sampai batas ini = lumayan, lebih = perlu belajar

# Tiap soal punya 4 tahap. Format: (nama tahap, poin, nyawa hilang kalau salah)
# Poin mengikuti rubrik dosen: basis 20, hipotesis 20, langkah 40, simpulan 20
TAHAP = [
    ("Basis", 20, 1),
    ("Hipotesis", 20, 1),
    ("Langkah induksi", 40, 2),
    ("Simpulan", 20, 1),
]

NAMA_LEVEL = {1: "Level 1: Mudah", 2: "Level 2: Sedang", 3: "Level 3: Sulit"}


# ============================================================
# 2. BANK SOAL (tambah soal baru dengan menyalin format di bawah)
# ============================================================
def simpulan(domain):
    """Tahap simpulan hampir sama untuk semua soal, jadi dibuat otomatis."""
    return {
        "soal": "Apa simpulan yang benar untuk membuktikan klaim ini?",
        "opsi": [
            f"Basis benar dan langkah induksi terbukti, maka klaim benar untuk semua n {domain}",
            "Klaim sudah benar untuk beberapa nilai n yang dicoba, jadi benar untuk semua n",
            "Hipotesis induksi sudah benar, jadi klaim pasti benar",
            "Langkah induksi terbukti, jadi basis tidak perlu diperiksa",
        ],
        "benar": 0,
        "penjelasan": (
            "Induksi baru lengkap kalau basis DAN langkah induksi sama-sama terbukti. "
            f"Domain simpulan mengikuti basis, yaitu n {domain}. Mencoba beberapa nilai n "
            "bukan bukti, dan hipotesis hanyalah asumsi."
        ),
    }


BANK = [
    # ================= LEVEL 1 (MUDAH): 1 soal, 4 tahap =================
    {
        "level": 1,
        "judul": "Jumlah bilangan ganjil",
        "latex": r"\sum_{i=1}^{n}(2i-1)=n^2,\quad n\ge 1",
        "tahap": [
            {
                "soal": "Basis induksi: nilai n berapa yang dicek, dan apa hasilnya?",
                "opsi": [
                    "n = 1: ruas kiri = 2(1) − 1 = 1, ruas kanan = 1² = 1, keduanya sama",
                    "n = k: ruas kiri = k², ruas kanan = k²",
                    "n = k + 1: ruas kiri = (k + 1)², ruas kanan = (k + 1)²",
                    "n = 2 saja: 1 + 3 = 4 = 2², jadi cukup",
                ],
                "benar": 0,
                "penjelasan": "Basis memeriksa kasus terkecil di dalam domain, yaitu n = 1. Ruas kiri hanya satu suku (1) dan ruas kanan 1² = 1.",
            },
            {
                "soal": "Apa hipotesis induksi yang tepat?",
                "opsi": [
                    "Anggap benar untuk n = k (k ≥ 1): 1 + 3 + … + (2k − 1) = k²",
                    "Anggap benar untuk n = k + 1: 1 + 3 + … + (2k + 1) = (k + 1)²",
                    "Anggap rumus benar untuk semua n ≥ 1",
                    "Anggap k = 1 saja",
                ],
                "benar": 0,
                "penjelasan": "Hipotesis adalah asumsi bahwa rumus benar untuk satu nilai k. Kasus k + 1 justru yang akan dibuktikan, dan 'benar untuk semua n' adalah kesimpulan, bukan asumsi.",
            },
            {
                "soal": "Untuk n = k + 1, ruas kiri = (jumlah sampai suku ke-k) + (2k + 1). Setelah memakai hipotesis, bagaimana hasilnya?",
                "opsi": [
                    "k² + (2k + 1) = k² + 2k + 1 = (k + 1)²",
                    "k² + (2k − 1) = k² + 2k − 1, tidak sama dengan (k + 1)²",
                    "k² + 1 = (k + 1)²",
                    "2k² + 1 = (k + 1)²",
                ],
                "benar": 0,
                "penjelasan": "Suku ke-(k+1) adalah 2(k+1) − 1 = 2k + 1. Jumlah sampai suku ke-k diganti k² (hipotesis), sehingga k² + 2k + 1, yaitu kuadrat sempurna (k + 1)².",
            },
            simpulan("≥ 1"),
        ],
    },
    # ================= LEVEL 2 (SEDANG): 1 soal, 4 tahap =================
    {
        "level": 2,
        "judul": "Jumlah kuadrat",
        "latex": r"\sum_{i=1}^{n} i^2=\frac{n(n+1)(2n+1)}{6},\quad n\ge 1",
        "tahap": [
            {
                "soal": "Basis induksi: apa yang dicek?",
                "opsi": [
                    "n = 1: ruas kiri = 1² = 1, ruas kanan = 1·2·3/6 = 1, sama",
                    "n = 1: ruas kiri = 1, ruas kanan = 1·2·3/6 = 6, tidak sama",
                    "n = k: ruas kiri = k(k + 1)(2k + 1)/6",
                    "n = 0: kedua ruas bernilai 0, jadi basis diambil di n = 0",
                ],
                "benar": 0,
                "penjelasan": "Domain dimulai dari n = 1, jadi basisnya n = 1. Kiri: 1² = 1. Kanan: 1·2·3/6 = 6/6 = 1. Keduanya sama.",
            },
            {
                "soal": "Apa hipotesis induksi yang tepat?",
                "opsi": [
                    "Anggap 1² + 2² + … + k² = k(k + 1)(2k + 1)/6 benar untuk suatu k ≥ 1",
                    "Anggap 1² + 2² + … + (k + 1)² = (k + 1)(k + 2)(2k + 3)/6 benar",
                    "Anggap rumus benar untuk semua n ≥ 1",
                    "Anggap k² = k(k + 1)(2k + 1)/6",
                ],
                "benar": 0,
                "penjelasan": "Hipotesis hanya mengasumsikan rumus benar untuk n = k. Kasus k + 1 adalah yang akan dibuktikan, dan 'semua n' adalah kesimpulan.",
            },
            {
                "soal": "Untuk n = k + 1: k(k + 1)(2k + 1)/6 + (k + 1)². Keluarkan faktor (k + 1), hasilnya?",
                "opsi": [
                    "(k + 1)[k(2k + 1) + 6(k + 1)]/6 = (k + 1)(2k² + 7k + 6)/6 = (k + 1)(k + 2)(2k + 3)/6",
                    "(k + 1)[k(2k + 1) + (k + 1)]/6 = (k + 1)(2k² + 2k + 1)/6, karena penyebut 6 hanya milik suku pertama",
                    "(k + 1)(k + 2)(2k + 1)/6, karena faktor (2k + 1) tetap",
                    "(k + 1)(2k² + 7k + 6)/6 tidak bisa difaktorkan, jadi tidak sama dengan rumus untuk k + 1",
                ],
                "benar": 0,
                "penjelasan": "Suku ke-(k + 1) adalah (k + 1)², dan agar berpenyebut 6 ia menjadi 6(k + 1)²/6. Setelah (k + 1) dikeluarkan: k(2k + 1) + 6(k + 1) = 2k² + 7k + 6 = (k + 2)(2k + 3).",
            },
            simpulan("≥ 1"),
        ],
    },
    # ================= LEVEL 3 (SULIT): 1 soal, 4 tahap =================
    {
        "level": 3,
        "judul": "Ketidaksamaan Bernoulli",
        "latex": r"(1+x)^n \ge 1+nx,\quad x>-1,\ n\ge 1",
        "tahap": [
            {
                "soal": "Basis induksi: apa yang dicek?",
                "opsi": [
                    "n = 1: (1 + x)¹ = 1 + x ≥ 1 + 1·x, benar (kedua ruas sama)",
                    "n = 1: (1 + x)¹ > 1 + x, jadi pertidaksamaan ketat",
                    "n = 0: (1 + x)⁰ = 1 ≥ 1 + 0, jadi basis di n = 0",
                    "n = k: (1 + x)ᵏ ≥ 1 + kx",
                ],
                "benar": 0,
                "penjelasan": "Domain n ≥ 1, jadi basis di n = 1. Kedua ruas sama-sama 1 + x, sehingga ≥ benar lewat kesamaan (bukan ketat).",
            },
            {
                "soal": "Apa hipotesis induksi yang tepat? (x > −1 sudah tertentu, induksi berjalan pada n)",
                "opsi": [
                    "Anggap (1 + x)ᵏ ≥ 1 + kx benar untuk suatu k ≥ 1",
                    "Anggap (1 + x)ᵏ = 1 + kx benar untuk suatu k ≥ 1",
                    "Anggap (1 + x)ᵏ⁺¹ ≥ 1 + (k + 1)x benar",
                    "Anggap (1 + x)ⁿ ≥ 1 + nx benar untuk semua n ≥ 1",
                ],
                "benar": 0,
                "penjelasan": "Hipotesis tetap berupa pertidaksamaan (≥) dan hanya untuk n = k. Mengubahnya jadi persamaan menambah asumsi yang tidak ada.",
            },
            {
                "soal": "Dari (1 + x)ᵏ⁺¹ = (1 + x)(1 + x)ᵏ, alur manakah yang benar sampai ke 1 + (k + 1)x?",
                "opsi": [
                    "Karena 1 + x > 0, kalikan hipotesis dengan (1 + x): (1 + x)ᵏ⁺¹ ≥ (1 + x)(1 + kx) = 1 + (k + 1)x + kx² ≥ 1 + (k + 1)x",
                    "Kalikan hipotesis dengan (1 + x) untuk x sembarang; arah ≥ selalu tetap, jadi (1 + x)ᵏ⁺¹ ≥ (1 + x)(1 + kx)",
                    "(1 + x)(1 + kx) = 1 + (k + 1)x + kx², dan suku kx² boleh diabaikan karena sangat kecil",
                    "Jumlahkan hipotesis dengan (1 + x): (1 + x)ᵏ + (1 + x) ≥ 1 + kx + 1 + x, itulah (1 + x)ᵏ⁺¹",
                ],
                "benar": 0,
                "penjelasan": "Mengalikan pertidaksamaan dengan bilangan positif mempertahankan arahnya. Di sini 1 + x > 0 karena x > −1 (itulah fungsi syarat tersebut). Lalu (1 + x)(1 + kx) = 1 + (k + 1)x + kx², dan kx² ≥ 0. Mengabaikan suku karena 'kecil' bukan bukti, dan menjumlah tidak sama dengan mengalikan.",
            },
            simpulan("≥ 1"),
        ],
    },
]

# ------------------------------------------------------------
# SOAL CADANGAN (tidak dimainkan). Kalau mau memakainya, pindahkan satu blok
# ke dalam BANK di atas, hapus tanda # di depan tiap barisnya, dan ganti soal
# lama di level yang sama.
# ------------------------------------------------------------
#    {
#        "level": 1,
#        "judul": "Jumlah n bilangan asli pertama",
#        "latex": r"1+2+\cdots+n=\frac{n(n+1)}{2},\quad n\ge 1",
#        "tahap": [
#            {
#                "soal": "Basis induksi: apa yang dicek?",
#                "opsi": [
#                    "n = 1: ruas kiri = 1, ruas kanan = 1·2/2 = 1, sama",
#                    "n = 1: ruas kiri = 1, ruas kanan = 1·2/2 = 2, tidak sama",
#                    "n = k: ruas kiri = k(k + 1)/2",
#                    "n = k + 1: ruas kiri = (k + 1)(k + 2)/2",
#                ],
#                "benar": 0,
#                "penjelasan": "Basis adalah kasus terkecil, n = 1. Kanan: 1·2/2 = 1, sama dengan kiri (1).",
#            },
#            {
#                "soal": "Apa hipotesis induksinya?",
#                "opsi": [
#                    "Anggap 1 + 2 + … + k = k(k + 1)/2 benar untuk suatu k ≥ 1",
#                    "Anggap 1 + 2 + … + (k + 1) = (k + 1)(k + 2)/2 benar",
#                    "Anggap rumus benar untuk semua n",
#                    "Anggap k(k + 1)/2 = k",
#                ],
#                "benar": 0,
#                "penjelasan": "Hipotesis hanya mengasumsikan rumus benar untuk n = k. Kasus k + 1 adalah yang akan dibuktikan.",
#            },
#            {
#                "soal": "Untuk n = k + 1 kita punya k(k + 1)/2 + (k + 1). Keluarkan faktor (k + 1), hasilnya?",
#                "opsi": [
#                    "(k + 1)(k/2 + 1) = (k + 1)(k + 2)/2",
#                    "(k + 1)(k + 1)/2",
#                    "k(k + 1)(k + 2)/2",
#                    "(k + 1)(k + 2)",
#                ],
#                "benar": 0,
#                "penjelasan": "Faktor (k + 1) ada di kedua suku: k(k+1)/2 + (k+1) = (k+1)(k/2 + 1) = (k+1)(k+2)/2. Ini sama dengan rumus untuk n = k + 1.",
#            },
#            simpulan("≥ 1"),
#        ],
#    },
##    {
#        "level": 1,
#        "judul": "Keterbagian oleh 8",
#        "latex": r"3^{2n}-1 \text{ habis dibagi } 8,\quad n\ge 1",
#        "tahap": [
#            {
#                "soal": "Basis induksi: apa yang dicek?",
#                "opsi": [
#                    "n = 1: 3² − 1 = 8 = 8·1, habis dibagi 8",
#                    "n = 1: 3¹ − 1 = 2, tidak habis dibagi 8",
#                    "n = 0: 3⁰ − 1 = 0, jadi klaim berlaku mulai n = 0",
#                    "n = k: 3²ᵏ − 1 = 8",
#                ],
#                "benar": 0,
#                "penjelasan": "Domain dimulai dari n = 1, jadi basisnya 3^(2·1) − 1 = 9 − 1 = 8, kelipatan 8.",
#            },
#            {
#                "soal": "Apa hipotesis induksi yang tepat?",
#                "opsi": [
#                    "3²ᵏ − 1 = 8m untuk suatu m ∈ ℤ (k ≥ 1)",
#                    "3²⁽ᵏ⁺¹⁾ − 1 = 8m untuk suatu m ∈ ℤ",
#                    "3²ᵏ − 1 = 8",
#                    "3²ⁿ − 1 = 8m untuk semua n",
#                ],
#                "benar": 0,
#                "penjelasan": "'Habis dibagi 8' ditulis sebagai kelipatan 8: 3²ᵏ − 1 = 8m. Dari sini 3²ᵏ = 8m + 1 akan dipakai di langkah berikutnya.",
#            },
#            {
#                "soal": "Tulis 3²⁽ᵏ⁺¹⁾ = 9·3²ᵏ dan ganti 3²ᵏ = 8m + 1. Bagaimana hasilnya?",
#                "opsi": [
#                    "9(8m + 1) − 1 = 72m + 8 = 8(9m + 1), kelipatan 8",
#                    "3(8m + 1) − 1 = 24m + 2, tidak pasti kelipatan 8",
#                    "9(8m) − 1 = 72m − 1, tidak habis dibagi 8",
#                    "(8m + 9) − 1 = 8m + 8, jadi 3²ᵏ⁺² = 3²ᵏ + 9",
#                ],
#                "benar": 0,
#                "penjelasan": "3²⁽ᵏ⁺¹⁾ = 3²ᵏ·3² = 9·3²ᵏ (bukan 3²ᵏ + 9). Maka 9(8m+1) − 1 = 72m + 9 − 1 = 72m + 8 = 8(9m + 1). Karena m bilangan bulat, 9m + 1 juga bulat.",
#            },
#            simpulan("≥ 1"),
#        ],
#    },
##    {
#        "level": 1,
#        "judul": "Keterbagian oleh 3",
#        "latex": r"n^3-n \text{ habis dibagi } 3,\quad n\ge 1",
#        "tahap": [
#            {
#                "soal": "Basis induksi: apa yang dicek?",
#                "opsi": [
#                    "n = 1: 1³ − 1 = 0 = 3·0, habis dibagi 3",
#                    "n = 1: 1³ − 1 = 0, tidak habis dibagi 3 karena nol",
#                    "n = 3: 27 − 3 = 24 = 3·8 saja sudah cukup",
#                    "n = k: k³ − k = 3m",
#                ],
#                "benar": 0,
#                "penjelasan": "Basis adalah n terkecil di domain, yaitu n = 1. Nol adalah kelipatan 3 (0 = 3·0).",
#            },
#            {
#                "soal": "Apa hipotesis induksi yang tepat?",
#                "opsi": [
#                    "k³ − k = 3m untuk suatu m ∈ ℤ (k ≥ 1)",
#                    "(k + 1)³ − (k + 1) = 3m untuk suatu m ∈ ℤ",
#                    "n³ − n habis dibagi 3 untuk semua n",
#                    "k³ − k = 3",
#                ],
#                "benar": 0,
#                "penjelasan": "Hipotesis: untuk n = k, k³ − k adalah kelipatan 3, ditulis 3m dengan m bilangan bulat.",
#            },
#            {
#                "soal": "Jabarkan (k + 1)³ − (k + 1) = k³ + 3k² + 3k + 1 − k − 1. Setelah memakai k³ − k = 3m, hasilnya?",
#                "opsi": [
#                    "3m + 3(k² + k) = 3(m + k² + k), kelipatan 3",
#                    "3m + 3k² + 1, tidak pasti kelipatan 3",
#                    "3m + k² + k, tidak pasti kelipatan 3",
#                    "3m + 3k² = 3(m + k²), suku 3k tidak muncul",
#                ],
#                "benar": 0,
#                "penjelasan": "(k+1)³ − (k+1) = (k³ − k) + 3k² + 3k = 3m + 3(k² + k) = 3(m + k² + k). Suku 3k tidak boleh hilang dan angka 1 saling habis (+1 − 1).",
#            },
#            simpulan("≥ 1"),
#        ],
#    },
##    {
#        "level": 2,
#        "judul": "Eksponen lebih besar dari kuadrat",
#        "latex": r"2^n > n^2,\quad n\ge 5",
#        "tahap": [
#            {
#                "soal": "Basis induksi: nilai n berapa yang tepat?",
#                "opsi": [
#                    "n = 5: 2⁵ = 32 > 25 = 5², benar",
#                    "n = 1: 2 > 1, jadi cukup mulai dari n = 1",
#                    "n = 2: 4 > 4, benar",
#                    "n = 0: 1 > 0, jadi klaim berlaku mulai n = 0",
#                ],
#                "benar": 0,
#                "penjelasan": "Klaim hanya benar untuk n ≥ 5. Untuk n = 2, 3, 4 gagal (4 > 4, 8 > 9, 16 > 16 semuanya salah), jadi basis harus di n = 5.",
#            },
#            {
#                "soal": "Apa hipotesis induksi yang tepat?",
#                "opsi": [
#                    "Anggap 2ᵏ > k² benar untuk suatu k ≥ 5",
#                    "Anggap 2ᵏ⁺¹ > (k + 1)² benar",
#                    "Anggap 2ⁿ > n² benar untuk semua n ≥ 1",
#                    "Anggap k = 5 saja",
#                ],
#                "benar": 0,
#                "penjelasan": "Hipotesis: 2ᵏ > k² untuk satu k di dalam domain (k ≥ 5).",
#            },
#            {
#                "soal": "Setelah 2ᵏ⁺¹ = 2·2ᵏ > 2k², mengapa 2k² ≥ (k + 1)² untuk k ≥ 5?",
#                "opsi": [
#                    "2k² − (k + 1)² = k² − 2k − 1 = (k − 1)² − 2 ≥ 14 > 0 untuk k ≥ 5",
#                    "Karena 2k² selalu lebih besar dari (k + 1)² untuk semua bilangan bulat k",
#                    "Karena 2ᵏ > k² sudah terbukti untuk semua k",
#                    "Karena k ≥ 5 maka 2 > k",
#                ],
#                "benar": 0,
#                "penjelasan": "Selisihnya k² − 2k − 1 = (k − 1)² − 2. Untuk k ≥ 5, (k − 1)² ≥ 16, jadi selisih ≥ 14 > 0. Pilihan lain keliru: tidak berlaku untuk semua k (k = 2: 8 < 9) atau memakai alasan melingkar.",
#            },
#            simpulan("≥ 5"),
#        ],
#    },
##    {
#        "level": 2,
#        "judul": "Jumlah i · i!",
#        "latex": r"\sum_{i=1}^{n} i\cdot i! = (n+1)!-1,\quad n\ge 1",
#        "tahap": [
#            {
#                "soal": "Basis induksi: apa yang dicek?",
#                "opsi": [
#                    "n = 1: ruas kiri = 1·1! = 1, ruas kanan = 2! − 1 = 1, sama",
#                    "n = 1: ruas kiri = 1, ruas kanan = 2! − 1 = 2, tidak sama",
#                    "n = 0: ruas kiri = 0 (jumlah kosong), ruas kanan = 1! − 1 = 0, jadi basis di n = 0",
#                    "n = k: ruas kiri = (k + 1)! − 1",
#                ],
#                "benar": 0,
#                "penjelasan": "Domain n ≥ 1, jadi basis di n = 1. Kiri: 1·1! = 1. Kanan: 2! − 1 = 2 − 1 = 1.",
#            },
#            {
#                "soal": "Apa hipotesis induksi yang tepat?",
#                "opsi": [
#                    "Anggap 1·1! + 2·2! + … + k·k! = (k + 1)! − 1 benar untuk suatu k ≥ 1",
#                    "Anggap 1·1! + … + (k + 1)·(k + 1)! = (k + 2)! − 1 benar",
#                    "Anggap k·k! = (k + 1)! − 1 (hanya suku terakhir)",
#                    "Anggap rumus benar untuk semua n ≥ 1",
#                ],
#                "benar": 0,
#                "penjelasan": "Yang diasumsikan adalah seluruh jumlah sampai suku ke-k, bukan hanya suku terakhir. Kasus k + 1 adalah yang akan dibuktikan.",
#            },
#            {
#                "soal": "Untuk n = k + 1: (k + 1)! − 1 + (k + 1)·(k + 1)!. Keluarkan (k + 1)!, hasilnya?",
#                "opsi": [
#                    "(k + 1)!·[1 + (k + 1)] − 1 = (k + 2)·(k + 1)! − 1 = (k + 2)! − 1",
#                    "(k + 1)!·(k + 1) − 1, karena suku (k + 1)! pertama ikut habis",
#                    "(k + 1)!·[1 + (k + 1)] − 1 = (k + 1)·(k + 2)! − 1",
#                    "(k + 1)! + (k + 1)! − 1 = 2·(k + 1)! − 1, tidak sama dengan (k + 2)! − 1",
#                ],
#                "benar": 0,
#                "penjelasan": "(k + 1)! muncul di kedua suku: (k + 1)!·(1 + k + 1) − 1 = (k + 2)(k + 1)! − 1. Karena (k + 2)! = (k + 2)·(k + 1)!, hasilnya (k + 2)! − 1.",
#            },
#            simpulan("≥ 1"),
#        ],
#    },
##    {
#        "level": 2,
#        "judul": "Keterbagian oleh 16",
#        "latex": r"5^n-4n-1 \text{ habis dibagi } 16,\quad n\ge 1",
#        "tahap": [
#            {
#                "soal": "Basis induksi: apa yang dicek?",
#                "opsi": [
#                    "n = 1: 5 − 4 − 1 = 0 = 16·0, habis dibagi 16",
#                    "n = 1: 5 − 4 − 1 = 0, tidak habis dibagi 16 karena nol",
#                    "n = 2: 25 − 8 − 1 = 16 saja sudah cukup",
#                    "n = 0: 1 − 0 − 1 = 0, jadi klaim berlaku mulai n = 0",
#                ],
#                "benar": 0,
#                "penjelasan": "Basis adalah n terkecil di domain, yaitu n = 1. Hasilnya 0, dan 0 = 16·0 adalah kelipatan 16.",
#            },
#            {
#                "soal": "Apa hipotesis induksi yang tepat?",
#                "opsi": [
#                    "5ᵏ − 4k − 1 = 16m untuk suatu m ∈ ℤ (k ≥ 1)",
#                    "5ᵏ⁺¹ − 4(k + 1) − 1 = 16m untuk suatu m ∈ ℤ",
#                    "5ᵏ − 4k − 1 = 16",
#                    "5ⁿ − 4n − 1 habis dibagi 16 untuk semua n",
#                ],
#                "benar": 0,
#                "penjelasan": "'Habis dibagi 16' ditulis sebagai kelipatan 16: 5ᵏ − 4k − 1 = 16m. Dari sini 5ᵏ = 16m + 4k + 1 akan dipakai di langkah berikutnya.",
#            },
#            {
#                "soal": "Tulis 5ᵏ⁺¹ = 5·5ᵏ dan ganti 5ᵏ = 16m + 4k + 1. Bagaimana hasil 5ᵏ⁺¹ − 4(k + 1) − 1?",
#                "opsi": [
#                    "5(16m + 4k + 1) − 4k − 5 = 80m + 16k = 16(5m + k), kelipatan 16",
#                    "5(16m) − 4k − 5 = 80m − 4k − 5, tidak habis dibagi 16",
#                    "(16m + 4k + 1) + 5 − 4k − 5 = 16m + 1, tidak habis dibagi 16",
#                    "5(16m + 4k + 1) − 4k − 1 = 80m + 16k + 4, tidak habis dibagi 16",
#                ],
#                "benar": 0,
#                "penjelasan": "Perhatikan 4(k + 1) + 1 = 4k + 5 (bukan 4k + 1). Maka 5(16m + 4k + 1) − 4k − 5 = 80m + 20k + 5 − 4k − 5 = 80m + 16k = 16(5m + k). Juga 5ᵏ⁺¹ = 5·5ᵏ, bukan 5ᵏ + 5.",
#            },
#            simpulan("≥ 1"),
#        ],
#    },
##    {
#        "level": 3,
#        "judul": "Jumlah bilangan Fibonacci",
#        "latex": r"\sum_{i=1}^{n} F_i = F_{n+2}-1,\quad n\ge 1,\quad F_1=F_2=1,\ F_{m+2}=F_{m+1}+F_m",
#        "tahap": [
#            {
#                "soal": "Basis induksi: apa yang dicek?",
#                "opsi": [
#                    "n = 1: ruas kiri = F₁ = 1, ruas kanan = F₃ − 1 = 2 − 1 = 1, sama",
#                    "n = 1: ruas kiri = F₁ = 1, ruas kanan = F₃ − 1 = 3 − 1 = 2, tidak sama",
#                    "n = 1 dan n = 2 keduanya wajib dicek, kalau tidak induksi tidak sah",
#                    "n = k: F₁ + … + F_k = F_{k+2} − 1",
#                ],
#                "benar": 0,
#                "penjelasan": "F₁ = F₂ = 1 dan F₃ = F₂ + F₁ = 2. Untuk n = 1: kiri 1, kanan 2 − 1 = 1. Langkah induksi nanti hanya memakai rekursi untuk k ≥ 1, jadi satu basis cukup.",
#            },
#            {
#                "soal": "Apa hipotesis induksi yang tepat?",
#                "opsi": [
#                    "Anggap F₁ + F₂ + … + F_k = F_{k+2} − 1 benar untuk suatu k ≥ 1",
#                    "Anggap F₁ + F₂ + … + F_{k+1} = F_{k+3} − 1 benar",
#                    "Anggap F_k = F_{k+2} − 1 (hanya suku terakhir)",
#                    "Anggap rumus benar untuk semua n ≥ 1",
#                ],
#                "benar": 0,
#                "penjelasan": "Yang diasumsikan adalah jumlah F₁ sampai F_k untuk satu nilai k. Kasus k + 1 adalah yang akan dibuktikan.",
#            },
#            {
#                "soal": "Untuk n = k + 1: (F₁ + … + F_k) + F_{k+1}. Setelah memakai hipotesis dan rumus rekursi, hasilnya?",
#                "opsi": [
#                    "(F_{k+2} − 1) + F_{k+1} = (F_{k+2} + F_{k+1}) − 1 = F_{k+3} − 1",
#                    "(F_{k+2} − 1) + F_{k+2} = 2F_{k+2} − 1 = F_{k+3} − 1",
#                    "(F_{k+2} − 1) + F_{k+1} = F_{k+3}, karena angka −1 saling menghilangkan",
#                    "(F_{k+2} − 1) + F_{k+1} = F_{k+2}·F_{k+1} − 1",
#                ],
#                "benar": 0,
#                "penjelasan": "Suku ke-(k + 1) adalah F_{k+1}, bukan F_{k+2}. Rekursi memberi F_{k+3} = F_{k+2} + F_{k+1}. Angka −1 tidak hilang karena tidak ada +1 yang menetralkannya.",
#            },
#            simpulan("≥ 1"),
#        ],
#    },
##    {
#        "level": 3,
#        "judul": "Batas jumlah kebalikan kuadrat",
#        "latex": r"\sum_{i=1}^{n}\frac{1}{i^2} \le 2-\frac{1}{n},\quad n\ge 1",
#        "tahap": [
#            {
#                "soal": "Basis induksi: apa yang dicek?",
#                "opsi": [
#                    "n = 1: ruas kiri = 1/1² = 1, ruas kanan = 2 − 1/1 = 1, jadi 1 ≤ 1 benar",
#                    "n = 1: ruas kiri = 1, ruas kanan = 2 − 1 = 1, jadi 1 < 1 benar",
#                    "n = 2: 1 + 1/4 = 5/4 ≤ 3/2 saja sudah cukup",
#                    "n = k: ruas kiri ≤ 2 − 1/k",
#                ],
#                "benar": 0,
#                "penjelasan": "Basis di n = 1, kasus terkecil di domain. Kedua ruas bernilai 1, jadi ≤ benar lewat kesamaan; 1 < 1 salah.",
#            },
#            {
#                "soal": "Apa hipotesis induksi yang tepat? (Petunjuk: batas '≤ 2' saja terlalu lemah untuk dipakai.)",
#                "opsi": [
#                    "Anggap 1/1² + … + 1/k² ≤ 2 − 1/k benar untuk suatu k ≥ 1",
#                    "Anggap 1/1² + … + 1/k² ≤ 2 benar untuk suatu k ≥ 1",
#                    "Anggap 1/1² + … + 1/k² ≤ 2 − 1/(k + 1) benar",
#                    "Anggap 1/1² + … + 1/k² = 2 − 1/k benar",
#                ],
#                "benar": 0,
#                "penjelasan": "Kalau hanya diasumsikan ≤ 2, menambah 1/(k + 1)² bisa melewati 2 dan tidak ada kesimpulan. Klaim yang diberikan (≤ 2 − 1/k) sudah cukup kuat, jadi itulah yang diasumsikan, tetap sebagai pertidaksamaan.",
#            },
#            {
#                "soal": "Setelah hipotesis, jumlah untuk k + 1 ≤ 2 − 1/k + 1/(k + 1)². Mengapa nilai ini ≤ 2 − 1/(k + 1)?",
#                "opsi": [
#                    "Karena 1/(k + 1)² + 1/(k + 1) = (k + 2)/(k + 1)² ≤ 1/k, sebab k(k + 2) = k² + 2k ≤ k² + 2k + 1 = (k + 1)²",
#                    "Karena 1/(k + 1)² ≤ 1/(k + 1), maka 2 − 1/k + 1/(k + 1)² ≤ 2 − 1/k + 1/(k + 1) = 2 − 1/(k(k + 1)), dan itu sudah cukup",
#                    "Karena 1/(k + 1) < 1/k, maka 2 − 1/k < 2 − 1/(k + 1), suku 1/(k + 1)² tidak perlu dihitung",
#                    "Karena 1/(k + 1)² mendekati 0 untuk k besar, jadi bisa diabaikan",
#                ],
#                "benar": 0,
#                "penjelasan": "Yang harus ditunjukkan: −1/k + 1/(k + 1)² ≤ −1/(k + 1), yaitu 1/(k + 1)² + 1/(k + 1) ≤ 1/k. Ruas kiri = (k + 2)/(k + 1)², dan (k + 2)/(k + 1)² ≤ 1/k setara dengan k² + 2k ≤ (k + 1)², selalu benar. Pilihan lain keliru: arah batasnya salah, suku tambahan dibuang, atau memakai alasan 'kecil'.",
#            },
#            simpulan("≥ 1"),
#        ],
#    },
##    {
#        "level": 3,
#        "judul": "Batas bawah jumlah akar",
#        "latex": r"\sum_{i=1}^{n}\frac{1}{\sqrt{i}} \ge \sqrt{n},\quad n\ge 1",
#        "tahap": [
#            {
#                "soal": "Basis induksi: apa yang dicek?",
#                "opsi": [
#                    "n = 1: ruas kiri = 1/√1 = 1, ruas kanan = √1 = 1, jadi 1 ≥ 1 benar",
#                    "n = 1: ruas kiri = 1, ruas kanan = √1 = 1, jadi 1 > 1 benar",
#                    "n = 4: ruas kiri ≈ 2,78 ≥ 2 = √4 saja sudah cukup",
#                    "n = k: ruas kiri ≥ √k",
#                ],
#                "benar": 0,
#                "penjelasan": "Domain n ≥ 1, jadi basis di n = 1. Kedua ruas bernilai 1, sehingga ≥ benar lewat kesamaan; 1 > 1 salah.",
#            },
#            {
#                "soal": "Apa hipotesis induksi yang tepat?",
#                "opsi": [
#                    "Anggap 1/√1 + 1/√2 + … + 1/√k ≥ √k benar untuk suatu k ≥ 1",
#                    "Anggap 1/√1 + … + 1/√(k + 1) ≥ √(k + 1) benar",
#                    "Anggap 1/√k ≥ √k (hanya suku terakhir)",
#                    "Anggap 1/√1 + … + 1/√k = √k benar",
#                ],
#                "benar": 0,
#                "penjelasan": "Yang diasumsikan adalah seluruh jumlah sampai suku ke-k, tetap sebagai pertidaksamaan (≥). Kasus k + 1 adalah yang akan dibuktikan.",
#            },
#            {
#                "soal": "Setelah hipotesis, jumlah untuk k + 1 ≥ √k + 1/√(k + 1). Mengapa nilai ini ≥ √(k + 1)?",
#                "opsi": [
#                    "Kalikan dengan √(k + 1) > 0: √(k(k + 1)) + 1 ≥ k + 1, yaitu √(k(k + 1)) ≥ k, benar karena k(k + 1) ≥ k²",
#                    "Karena 1/√(k + 1) ≥ 0, maka √k + 1/√(k + 1) ≥ √k, dan itu sudah ≥ √(k + 1)",
#                    "Kuadratkan kedua ruas: k + 1/(k + 1) ≥ k + 1, jadi benar",
#                    "Karena √k + 1/√(k + 1) ≈ √(k + 1) untuk k besar, jadi cukup",
#                ],
#                "benar": 0,
#                "penjelasan": "Yang harus ditunjukkan: √k + 1/√(k + 1) ≥ √(k + 1). Kalikan kedua ruas dengan √(k + 1): √(k(k + 1)) + 1 ≥ k + 1, yaitu √(k(k + 1)) ≥ k, benar karena k(k + 1) ≥ k² dan akar mempertahankan urutan. Pilihan lain keliru: √k < √(k + 1) jadi tidak cukup; (a + b)² tidak sama dengan a² + b²; 'mendekati' bukan bukti.",
#            },
#            simpulan("≥ 1"),
#        ],
#    },
#

# ============================================================
# 3. KONDISI GAME (nyawa, skor, level, dll.)
# ============================================================
def mulai_ulang():
    """Mengatur ulang game dari awal."""
    s = st.session_state
    s.nyawa = NYAWA_AWAL
    s.skor = 0
    s.idx = 0              # nomor soal sekarang
    s.tahap = 0            # tahap sekarang (0 sampai 3)
    s.combo = 0            # jumlah tahap benar berturut-turut
    s.salah = 0            # total jawaban salah selama permainan
    s.coba_lagi = False    # True kalau pemain sedang mengulang setelah salah
    s.umpan_balik = None   # None, "benar", atau "salah"
    s.pesan = ""
    s.catatan = ""
    s.urutan = None        # urutan pilihan yang diacak
    s.percobaan = 0        # untuk mereset pilihan radio
    s.status = "main"      # "main", "menang", atau "kalah"


if "nyawa" not in st.session_state:
    mulai_ulang()
if "skor_tertinggi" not in st.session_state:
    st.session_state.skor_tertinggi = 0
if "salah" not in st.session_state:
    st.session_state.salah = 0


def data_tahap():
    return BANK[st.session_state.idx]["tahap"][st.session_state.tahap]


def periksa(kunci):
    """Dipanggil saat tombol 'Periksa jawaban' ditekan."""
    s = st.session_state
    pilihan = s.get(kunci)
    if pilihan is None:
        return
    s.catatan = ""
    _, poin_penuh, nyawa_hilang = TAHAP[s.tahap]

    if pilihan == data_tahap()["benar"]:
        poin = poin_penuh // 2 if s.coba_lagi else poin_penuh
        bonus = 0
        if not s.coba_lagi:
            s.combo += 1
            if s.combo == 3:
                bonus = BONUS_COMBO
                s.combo = 0
        s.skor += poin + bonus
        s.umpan_balik = "benar"
        s.pesan = f"+{poin} poin" + (f" dan bonus combo +{bonus}" if bonus else "")
        if s.coba_lagi:
            s.pesan += " (setengah poin karena mengulang)"
    else:
        s.nyawa -= nyawa_hilang
        s.salah += 1
        s.combo = 0
        s.coba_lagi = True
        s.percobaan += 1
        s.umpan_balik = "salah"
        s.pesan = f"Nyawa berkurang {nyawa_hilang}."
        if s.nyawa <= 0:
            s.nyawa = 0
            s.status = "kalah"
            s.skor_tertinggi = max(s.skor_tertinggi, s.skor)


def lanjut():
    """Dipanggil saat tombol 'Lanjut' ditekan."""
    s = st.session_state
    s.umpan_balik = None
    s.pesan = ""
    s.coba_lagi = False
    s.urutan = None
    s.percobaan += 1
    if s.tahap < len(TAHAP) - 1:
        s.tahap += 1
        return
    # soal selesai, pindah ke soal berikutnya
    s.tahap = 0
    s.idx += 1
    if s.idx >= len(BANK):
        s.status = "menang"
        s.skor_tertinggi = max(s.skor_tertinggi, s.skor)
    elif BANK[s.idx]["level"] > BANK[s.idx - 1]["level"]:
        s.nyawa = min(s.nyawa + 1, NYAWA_MAKS)
        s.catatan = f"Level sebelumnya tuntas! Sekarang masuk {NAMA_LEVEL[BANK[s.idx]['level']]}. Bonus +1 nyawa."


# ============================================================
# 4. TAMPILAN
# ============================================================

st.markdown(
    """
    <style>
    .judul {background: linear-gradient(135deg, #1a1f5c, #0b7a8a); color: white;
            padding: 1.2rem 1.4rem; border-radius: 16px; margin-bottom: 1rem;}
    .judul h1 {margin: 0; font-size: 1.8rem; color: white;}
    .judul p {margin: .2rem 0 0 0; opacity: .9;}
    .kartu {border: 2px solid #1a1f5c33; border-radius: 14px; padding: 1rem 1.2rem;
            margin: .6rem 0 1rem 0; background: #f4f6ff;}
    .kartu h4 {margin: 0 0 .3rem 0; color: #1a1f5c;}
    .lencana {display: inline-block; background: #c9a00b; color: white; font-weight: 700;
              padding: .15rem .7rem; border-radius: 999px; font-size: .85rem;}
    .nyawa {font-size: 1.6rem; letter-spacing: 2px;}
    @media (prefers-color-scheme: dark) {
      .kartu {background: #1b2038; border-color: #4a54a8;}
      .kartu h4 {color: #aab4ff;}
    }
    </style>
    <div class="judul">
      <h1>🧮 Induksi Quest</h1>
      <p>Latihan induksi matematika: Himpunan dan Logika, Prodi Statistika</p>
      <p>3 level berurutan (Mudah, Sedang, Sulit), tiap level 4 tahap</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---- Panel samping: aturan main ----
with st.sidebar:
    st.header("Aturan main")
    st.markdown(
        f"""
- Mulai dengan **{NYAWA_AWAL} nyawa**.
- Tiap soal punya 4 tahap: **Basis, Hipotesis, Langkah induksi, Simpulan**.
- Poin: basis 20, hipotesis 20, langkah 40, simpulan 20.
- Salah di langkah induksi: **−2 nyawa**. Tahap lain: **−1 nyawa**.
- Setelah salah, boleh mengulang tapi poinnya **setengah**.
- 3 tahap benar berturut-turut (tanpa mengulang): **bonus +{BONUS_COMBO}**.
- Ada 3 level berurutan: Mudah, Sedang, Sulit. Tiap level punya 1 soal berbeda dengan 4 tahap.
- Naik level: **+1 nyawa** (maksimal {NYAWA_MAKS}). Level tidak bisa diulang.
- Setelah level Sulit selesai, permainan tamat.
        """
    )
    st.metric("Skor tertinggi", st.session_state.skor_tertinggi)
    st.button("🔄 Mulai ulang", on_click=mulai_ulang)

s = st.session_state

# ---- Layar akhir: kalah ----
if s.status == "kalah":
    st.error("💀 Game over, nyawa habis.")
    st.metric("Skor akhir", s.skor)
    st.write(f"Kamu sampai di {NAMA_LEVEL[BANK[s.idx]['level']]}, tahap {s.tahap + 1} dari {len(TAHAP)}. Coba lagi dan baca penjelasannya baik-baik.")
    st.button("Main lagi", on_click=mulai_ulang, type="primary")
    st.stop()

# ---- Layar akhir: menang ----
if s.status == "menang":
    st.balloons()
    st.success(
        "🎉 Selamat buat yang bisa melewatinya! Semua level (Mudah, Sedang, Sulit) tuntas. "
        "Kamu pintar banget, kamu winner! 🏆"
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("Skor akhir", s.skor)
    c2.metric("Nyawa tersisa", s.nyawa)
    c3.metric("Jawaban salah", s.salah)
    if s.salah == 0:
        st.markdown("## 🧠 Kamu jenius!")
    elif s.salah <= BATAS_SEDIKIT_SALAH:
        st.markdown("## 👍 Not perfect, but not bad")
    else:
        st.markdown("## 📚 Lebih banyak belajar yaa!!")
    st.button("Main lagi", on_click=mulai_ulang, type="primary")
    st.stop()

# ---- Status permainan ----
soal = BANK[s.idx]
nama_tahap, poin_tahap, nyawa_hilang = TAHAP[s.tahap]

k1, k2, k3 = st.columns(3)
k1.metric("Level", soal["level"])
k2.metric("Skor", s.skor)
k3.markdown(
    f"<div style='font-size:.85rem;opacity:.7'>Nyawa</div>"
    f"<div class='nyawa'>{'❤️' * s.nyawa}{'🖤' * (NYAWA_MAKS - s.nyawa)}</div>",
    unsafe_allow_html=True,
)
st.progress((s.idx * len(TAHAP) + s.tahap) / (len(BANK) * len(TAHAP)))

_chip = []
for _lv, _nm in ((1, "Mudah"), (2, "Sedang"), (3, "Sulit")):
    if _lv < soal["level"]:
        _chip.append(f"✅ {_nm}")
    elif _lv == soal["level"]:
        _chip.append(f"▶️ **{_nm}**")
    else:
        _chip.append(f"🔒 {_nm}")
st.markdown("  →  ".join(_chip))

if s.catatan:
    st.info(s.catatan)

# ---- Kartu soal ----
st.markdown(
    f"<div class='kartu'><h4>{NAMA_LEVEL[soal['level']]} | {soal['judul']}</h4>"
    f"<span class='lencana'>Tahap {s.tahap + 1}/{len(TAHAP)}: {nama_tahap}</span> "
    f"<span style='opacity:.7'>({poin_tahap} poin, salah −{nyawa_hilang} nyawa)</span></div>",
    unsafe_allow_html=True,
)
st.write("**Buktikan dengan induksi matematika:**")
st.latex(soal["latex"])

tahap_ini = data_tahap()
st.subheader(tahap_ini["soal"])

# ---- Jawaban benar: tampilkan penjelasan dan tombol lanjut ----
if s.umpan_balik == "benar":
    st.success(f"✅ Benar! {s.pesan}")
    st.info(tahap_ini["penjelasan"])
    label = "Lanjut ke tahap berikutnya ➡️" if s.tahap < len(TAHAP) - 1 else "Soal berikutnya ➡️"
    st.button(label, on_click=lanjut, type="primary")
else:
    # Acak urutan pilihan satu kali per tahap supaya posisi jawaban benar tidak tetap
    if s.urutan is None:
        s.urutan = list(range(len(tahap_ini["opsi"])))
        random.shuffle(s.urutan)

    if s.umpan_balik == "salah":
        st.error(f"❌ Belum tepat. {s.pesan} Petunjuk: {tahap_ini['penjelasan']}")

    kunci = f"pilihan_{s.idx}_{s.tahap}_{s.percobaan}"
    st.radio(
        "Pilih jawaban:",
        options=s.urutan,
        format_func=lambda i: tahap_ini["opsi"][i],
        index=None,
        key=kunci,
    )
    st.button(
        "Periksa jawaban",
        on_click=periksa,
        args=(kunci,),
        disabled=s.get(kunci) is None,
        type="primary",
    )
