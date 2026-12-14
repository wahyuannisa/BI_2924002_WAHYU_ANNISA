# Analisis diskon, margin dan retur ritel pada Sample Superstore

Kecerdasan Bisnis • Kelompok 04 • Informatika • UIN Sjech M. Djamil Djambek Bukittinggi
Wira Afriyani Putri (2924027), Wahyu Annisa Efriati (2924002), Vhirginia Callista Amanda (2924022).

## Artikel ilmiah

Buka folder **05_article** untuk membaca [artikel PDF](../05_article/UAS_BI_Kelompok04_Artikel.pdf) atau mengedit [naskah Word](../05_article/UAS_BI_Kelompok04_Artikel.docx) karya Wira Afriyani Putri, Vhirginia Callista Amanda, dan Wahyu Annisa Efriati.

## Berkas utama

Berkas UAS_BI_Kelompok04_Final.pbix di 03_pbix merupakan salinan identik berkas akhir yang disimpan oleh Wira. Terdapat delapan halaman. Tiga halaman analisis utama berada di tab Ringkasan Kinerja, Produk & Diskon serta Wilayah & Pelanggan. Status tersimpan berada pada Validasi 2026.

01_data_raw menyimpan data sumber. 02_data_clean berisi data bersih, kamus data dan log pembersihan. 03_pbix memuat satu PBIX, katalog, kueri M dan DAX. Kueri M adalah dokumentasi proyek dengan sumber tertanam. Measures.dax memuat definisi terpisah. Uji.dax berisi kueri evaluasi untuk model yang sudah memiliki ukuran terkait.

04_output memuat laporan proyek. Laporan halaman 5 memuat tanggapan R01 serta bukti perubahan. Halaman 8–15 berisi perbandingan tampilan. Halaman 16–18 berisi bukti teknis. Halaman 19–22 memuat delapan gambar dari folder 04_Pemeriksaan_Akhir. Nama teknis sumber tetap dipertahankan pada arsip sebelum revisi.

04_output juga memuat slide dan video presentasi berteks tanpa suara berdurasi 2 menit 40 detik. Demonstrasi Power BI merupakan bagian terpisah dari presentasi. 06_documentation memuat catatan kontribusi, subfolder validasi dengan kode reproduksi, inventaris berkas P9–P14 dan 27 tangkapan layar asli.

## Jejak data dan etika

Repositori proyek https://github.com/wiraafriyanip/BI_2924027_wira_afriyani_putri

Sample Superstore berasal dari arsip P11 dengan model bersih P10. Ekspor P14 dipakai sebagai pembanding historis. Parameter manfaat dan biaya mengikuti skenario praktikum P13. Dataset merupakan simulasi untuk pembelajaran. Catatan P9 mendokumentasikan pilihan kelompok. Berkas ini tidak memberikan lisensi baru untuk publikasi data rinci. Batasi akses pada kelompok dan penilai yang berwenang. Tampilkan hasil agregat serta lindungi data pelanggan dalam berkas sumber. Kode R01 digunakan untuk menjaga privasi responden.

ChatGPT membantu pemeriksaan berkas, penyusunan kode, perhitungan, dokumentasi, adaptasi templat, penyusunan artikel dan presentasi serta rancangan revisi dashboard. Wira menyimpan dan memberikan PBIX akhir, tangkapan layar dan tanggapan pengguna. Kelompok bertanggung jawab atas verifikasi, kepatuhan pada ketentuan pengampu, interpretasi dan penggunaan AI. Tanya jawab dilakukan secara langsung dan lisan. Tanggapan R01 direproduksi dari lima jawaban yang diterima. Konfirmasi Wira dipisahkan dari pernyataan responden.

## Artikel

Naskah untuk UAS menggunakan templat Word JSINBIS yang ditautkan oleh Universitas Diponegoro. Wira Afriyani Putri merupakan penulis pertama, Vhirginia Callista Amanda penulis kedua, dan Wahyu Annisa Efriati penulis ketiga. Kontribusi kelompok tercatat dalam berkas terpisah. Pedoman tertulis dalam templat digunakan untuk margin, dua kolom dan abstrak dua bahasa. Daftar pustaka mengikuti pedoman sitasi nama dan tahun serta APA edisi keenam pada laman penulis. Metadata penerbitan jurnal tidak dicantumkan karena naskah merupakan tugas perkuliahan.
https://ejournal.undip.ac.id/index.php/jsinbis/about/submissions
https://docs.google.com/document/d/1_RWgLOGaCC3UGurgZsJzgK8J_Hq2GwBG/edit

## Pemeriksaan ulang

Simpan ZIP asli sebagai cadangan luring. Ekstrak utuh. SHA256SUMS berisi sidik berkas relatif terhadap folder utama proyek. Gunakan Python dengan pandas, numpy dan openpyxl. Jalankan perintah berikut dari 06_documentation/validasi.

    python reproduksi.py

Skrip membaca workbook dan lima CSV, memeriksa konsistensi serta menghasilkan perhitungan artikel di terminal. Lembar Bukti akhir membandingkan 15 nilai pada gambar akhir dengan penghitungan sumber. Lembar Interaksi PBIX berasal dari tautan visual di definisi laporan. Uji struktur bukan pengujian klik di Power BI Desktop. Angka simulasi dinyatakan dalam satuan sumber, kecuali skenario anggaran yang dinyatakan dalam rupiah.
