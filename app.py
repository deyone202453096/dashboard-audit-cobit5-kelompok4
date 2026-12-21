import streamlit as st

st.set_page_config(
    page_title="Dashboard Audit COBIT 5",
    page_icon="📋",
    layout="wide"
)

st.title("DASHBOARD AUDIT SISTEM INFORMASI")
st.subheader("Kerangka Kerja COBIT 5")

st.markdown("""
Dashboard ini menggabungkan beberapa program audit sistem informasi
berbasis COBIT 5. Pilih salah satu menu di bawah ini (atau lewat
menu di sisi kiri) untuk membuka formulir audit yang diinginkan.
""")

st.divider()

PROGRAM = [
    {
        "file": "pages/1_Audit_Alammu_202453096.py",
        "judul": "Audit SI Penjualan",
        "objek": "CV Seleksi Alam Muria (Alammu)",
        "nim": "202453096",
        "deskripsi": (
            "Formulir untuk mengevaluasi pengelolaan sistem informasi "
            "penjualan pada CV Seleksi Alam Muria. Pertanyaan disusun "
            "berdasarkan lima domain COBIT 5, yaitu EDM, APO, BAI, DSS, "
            "dan MEA, lalu hasilnya ditampilkan dalam bentuk tabel dan grafik."
        ),
        "detail": [
            "30 pertanyaan, dipetakan ke kode proses COBIT 5",
            "Jawaban: Ya, Tidak, atau N/A",
            "Hasil: persentase jawaban Ya dan grafik per domain",
            "Unduh: laporan Excel",
        ],
        "icon": "🛒",
    },
    {
        "file": "pages/2_Audit_Aliz_202453128.py",
        "judul": "Audit SI dan Arsip Digital",
        "objek": "PT Aliz Dinamika",
        "nim": "202453128",
        "deskripsi": (
            "Formulir simulasi audit untuk menilai pengelolaan sistem "
            "informasi dan dokumen digital (arsip). Lima domain COBIT 5 "
            "masing-masing diperiksa lewat lima komponen pemeriksaan, "
            "kemudian dihitung skor dan kategorinya."
        ),
        "detail": [
            "25 pertanyaan (5 domain × 5 komponen)",
            "Skala penilaian 1-5, dari Sangat Buruk sampai Sangat Baik",
            "Hasil: skor, rata-rata, dan kategori per domain",
            "Unduh: laporan PDF",
        ],
        "icon": "🗂️",
    },
    {
        "file": "pages/3_Audit_KAI_202453095.py",
        "judul": "Audit SI Access by KAI",
        "objek": "PT Kereta Api Indonesia (Persero)",
        "nim": "202453095",
        "deskripsi": (
            "Formulir audit sistem pemesanan tiket Access by KAI dengan "
            "acuan COBIT 2019 yang distrukturkan dalam lima komponen COSO. "
            "Auditor mengisi status, skor, dan catatan berdasarkan bukti, "
            "lalu menyusun temuan, rekomendasi, dan kesimpulan."
        ),
        "detail": [
            "40 pertanyaan dalam 5 komponen COSO",
            "Status (Ya, Sebagian, Tidak) dan skor 0-4",
            "Dilengkapi temuan, rekomendasi, kesimpulan, dan log bukti",
            "Unduh: laporan Excel dan CSV",
        ],
        "icon": "🚆",
    },
    {
        "file": "pages/4_Audit_Maju_202453116.py",
        "judul": "Audit SI Berbasis COBIT (Umum)",
        "objek": "PT Maju Jaya (contoh)",
        "nim": "202453116",
        "deskripsi": (
            "Prototipe formulir audit sistem informasi dengan lima domain "
            "COBIT dan lima indikator per domain. Auditor memberi skor "
            "lewat slider, lalu aplikasi menghitung rata-rata, tingkat, "
            "grafik, dan rekomendasi awal untuk tiap domain."
        ),
        "detail": [
            "25 indikator (5 domain × 5 indikator)",
            "Skala penilaian 0-5, dari Belum ada sampai Optimal",
            "Hasil: rata-rata, tingkat, grafik, dan rekomendasi awal",
            "Unduh: hasil audit CSV",
        ],
        "icon": "📊",
    },
]

kolom = st.columns(2)

for i, p in enumerate(PROGRAM):
    with kolom[i % 2]:
        with st.container(border=True):
            st.markdown(f"### {p['icon']} {p['judul']}")
            st.write(f"**{p['objek']}**")
            st.caption(f"NIM {p['nim']}")
            st.write(p["deskripsi"])
            if p["detail"]:
                st.markdown("\n".join(f"- {d}" for d in p["detail"]))
            if p["file"]:
                st.page_link(p["file"], label="Buka formulir audit", icon="➡️")
            else:
                st.button("Belum tersedia", disabled=True, key=f"nonaktif_{i}")
