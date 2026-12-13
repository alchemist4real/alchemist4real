# Pembelajaran Mesin untuk Skrining Risiko Endometriosis Dini di Pelayanan Primer: Desain Platform dan Peta Jalan Implementasi untuk Indonesia

> **Kongres:** 22nd International Clinical & Scientific Congress for Restorative Reproductive Medicine (IIRRM Congress 2026) - **Status:** Abstrak Diterima
> **Penyelenggara:** IIRRM · Orlando, Florida, Amerika Serikat · 9-10 Oktober 2026
> **Penulis:** Ahmad Muqorrobin (anggota tim penulis, Universitas Jenderal Soedirman)
> **Jadwal:** Diajukan 4 Juni 2026 · Diterima 18 Agustus 2026
> **Catatan:** Abstrak diterima oleh panitia ilmiah kongres. Penulis tidak hadir dan tidak mempresentasikan abstrak ini di kongres.

---

## ABSTRAK

**Latar Belakang:** Endometriosis masih sangat kurang terdiagnosis di seluruh dunia. Penyakit ini memengaruhi sekitar 190 juta wanita usia reproduktif secara global, namun rata-rata waktu dari timbulnya gejala hingga diagnosis yang dikonfirmasi adalah 6-10 tahun. Di Indonesia, tiga faktor struktural memperparah keterlambatan ini: konfirmasi bedah membutuhkan spesialis ginekologi (SpOG) yang terkonsentrasi secara tidak proporsional di wilayah perkotaan Jawa (59% dari total nasional); pusat layanan kesehatan primer (FKTP) tidak memiliki protokol skrining berbasis gejala yang terstandarisasi; dan hanya 475 spesialis yang mencakup seluruh wilayah timur. Sebagian besar kasus baru terdiagnosis setelah berkembang ke stadium lanjut, ketika pilihan pengobatan lebih sedikit dan biaya jauh lebih tinggi.

**Tujuan:** Untuk mendeskripsikan desain, kerangka kerja teknis, dan peta jalan implementasi bertahap dari platform digital berbasis pembelajaran mesin untuk skrining risiko endometriosis berdasarkan gejala di lingkungan perawatan primer Indonesia.

**Metode:** Desain platform didasarkan pada sintesis bukti dan analisis sistem kesehatan nasional. Bukti klinis diambil dari meta-analisis 45 studi pembelajaran mesin yang menunjukkan bahwa model yang menggunakan fitur gejala klinis mencapai area di bawah kurva (AUC) sebesar 0,796 (95% CI: 0,770-0,822), sensitivitas 0,80, dan spesifisitas 0,76 pada set validasi eksternal, tanpa prosedur invasif apa pun (Zhang dkk., 2026). Arsitektur platform diselaraskan dengan sistem interoperabilitas kesehatan nasional Satu Sehat Indonesia dan jalur rujukan bertingkat yang ada. Kriteria gejala klinis dipetakan terhadap pedoman POGI (Perhimpunan Obstetri dan Ginekologi Indonesia), dan kepatuhan terhadap peraturan dirancang di bawah jalur Perangkat Lunak sebagai Alat Kesehatan (SaMD) sesuai peraturan kesehatan nasional.

**Hasil:** Platform ini menggunakan kuesioner terstruktur yang mencakup tingkat keparahan dismenore, dispareunia, diskezia, nyeri panggul kronis, subfertilitas, dan riwayat keluarga. Model gradient boosting dan random forest menghasilkan skor risiko tiga tingkat (rendah, sedang, tinggi), yang masing-masing dikaitkan dengan keluaran yang dapat ditindaklanjuti secara langsung: edukasi berbasis gejala dengan panduan kunjungan ulang (rendah); rekomendasi pemeriksaan fisik dengan tindak lanjut perawatan primer (sedang); dan surat rujukan terstruktur yang dihasilkan secara otomatis ke SpOG (tinggi). Semua keluaran secara eksplisit menggambarkan alat ini sebagai alat bantu skrining, bukan instrumen diagnostik, sehingga menjaga tanggung jawab hukum medis pada klinisi berlisensi. Implementasi mengikuti tiga fase: validasi klinis prospektif pada minimal 500 subjek di rumah sakit mitra (tahun 0-2); uji coba di seluruh wilayah perkotaan, pedesaan, dan daerah yang kurang terlayani (tahun 2-3); dan perluasan skala nasional hingga minimal 30% dari pusat kesehatan primer, dengan memprioritaskan Indonesia bagian timur (tahun 3-5).

**Kesimpulan:** Platform ini mengatasi dua kesenjangan yang sebelumnya belum teratasi dalam perawatan endometriosis di Indonesia: tidak adanya model pembelajaran mesin yang divalidasi secara lokal, dan kurangnya alat skrining yang terintegrasi ke dalam alur kerja perawatan primer. Sesuai dengan prinsip-prinsip kedokteran reproduksi restoratif, platform ini memungkinkan identifikasi dan koreksi dini patologi endometriosis sebelum terjadi gangguan reproduksi yang ireversibel. Hasil yang diproyeksikan adalah pengurangan rata-rata keterlambatan diagnosis dari 6-10 tahun menjadi kurang dari 3 tahun, dengan deteksi kasus yang lebih besar pada stadium I-II, ketika intervensi dapat paling baik mempertahankan fungsi reproduksi alami dan kesuburan jangka panjang.

**Pengungkapan AI:** Kecerdasan buatan digunakan untuk membantu dalam penyusunan dan penyempurnaan teks abstrak ini.

**Kata kunci:** endometriosis, pembelajaran mesin, deteksi dini, perawatan primer, Indonesia
