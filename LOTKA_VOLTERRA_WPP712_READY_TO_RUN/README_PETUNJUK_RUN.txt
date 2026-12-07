# Paket siap-run: Lotka–Volterra WPPNRI 712 (2019–2025)

## Isi paket
- `notebooks/Pemodelan_Lotka_Volterra_WPP712_2019-2025.ipynb`: notebook pengolahan, simulasi skenario, grafik, dan sensitivitas.
- `data/raw/`: dua CSV sumber KKP yang diunggah pengguna.
- `data/processed/`: hasil agregasi awal.
- `parameters/`: tabel parameter, skenario, dan workbook parameter.
- `references/Daftar_Pustaka.txt`: daftar pustaka yang diberikan pengguna.
- `outputs/`: folder tujuan grafik dan tabel saat notebook dijalankan.

## Cara menjalankan di Windows
1. Ekstrak ZIP ke folder proyek yang diinginkan.
2. Buka Anaconda Prompt / Miniconda Prompt.
3. Masuk ke folder hasil ekstrak, misalnya:
   `cd D:\PROJECT_LOTKA_VOLTERRA_WPP712_READY_TO_RUN`
4. Buat environment:
   `conda create -n lotka-wpp712 python=3.11 -y`
5. Aktifkan:
   `conda activate lotka-wpp712`
6. Instal dependensi:
   `python -m pip install -r requirements.txt`
7. Jalankan Jupyter:
   `jupyter lab`
8. Buka notebook di folder `notebooks`, lalu pilih **Run > Run All Cells**.

## Catatan penting metodologi
Data KKP adalah produksi tangkapan, bukan biomassa atau kelimpahan. State `N` dan `P` dalam model adalah indeks relatif yang dibentuk dengan membagi produksi setiap komoditas dengan nilai maksimum masing-masing. Ini bukan indeks CPUE tervalidasi.

Model yang digunakan adalah Rosenzweig–MacArthur dengan respons Holling tipe II. `m=1.13 tahun^-1` adalah pembanding dari Chodrijah et al. (2013) untuk tongkol komo di Laut Jawa berdasarkan sampel 2012. Nilai `r`, `K`, `a`, `h`, dan `e` pada tabel skenario adalah asumsi eksploratif untuk demonstrasi, bukan parameter biologis terukur atau hasil fitting.

Tujuh titik observasi tahunan tidak cukup untuk mengestimasi enam parameter model secara bebas. Notebook sengaja tidak mengklaim kalibrasi, validasi prediksi, atau estimasi stok. Gunakan hasil sebagai simulasi skenario dengan keterbatasan yang dinyatakan jelas.

## Aturan ekstraksi data
- Ikan teri: semua baris `Kelompok Ikan == TERI`; nama kategori asli tetap tersedia pada `data/processed/detail_teri_kkp.csv`.
- Tongkol komo: hanya baris `Jenis Ikan == TONGKOL KOMO`.
- Periode: 2019–2025.

## Menjalankan website interaktif
Setelah environment aktif dan dependensi terpasang:
`streamlit run app.py`
Website akan terbuka di browser lokal. Gunakan slider untuk mengubah parameter skenario.
