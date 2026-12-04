# Aturan Wajib Proyek Syarh 'Uqud al-Lujjain (`C:\DATA\uqud`)

Melengkapi `PANDUAN.md` dan `PROGRES.md` (ketiganya wajib dibaca di awal sesi). Jangan membaca `data.json` atau `dist/` langsung; pakai `ambil.py`.

## 1. Gerbang mutu
- Setiap bahasan yang ditulis/diubah **wajib lulus** `python3 cek_mutu.py <bahasan/rentang>` dengan **`TOTAL ISSUES: 0`** sebelum `python3 build.py`.
- `python3 build.py` wajib selesai tanpa GALAT. Perbarui `PROGRES.md` di akhir sesi.
- Sebelum satu bagian dinyatakan selesai: `python3 cek_mutu.py N --lengkap` → 0.
- `AMBANG` di `cek_mutu.py` hanya diubah atas permintaan Udox.

## 2. Isi kitab tidak boleh dikurangi
- `mt` memuat **seluruh** teks sumber bahasan (matan + syarah Syaikh Nawawi), berharakat penuh. Pemeriksaan `TIDAK UTUH` tidak boleh diakali.
- `mtr` menerjemahkan lafaz matan saja (wajib, utuh); `tr` menerjemahkan **seluruh** `mt`, termasuk bagian yang dikritik. Dilarang meringkas, melunakkan, atau melompati kalimat.
- Kritik, pelurusan, dan konteks hanya di `tk`, `pm`, `kh`, `kr`, `nt`.
- Koreksi salah ketik sumber hanya lewat `kor`; koreksi batas matan hanya dengan penjelasan di `mkor`.

## 3. Takhrij
- Setiap hadits/atsar di `mt` diberi `<sup class="fn">n</sup>` dan butir `fn` {n, h, dk}. Jangan mengarang nomor hadits atau derajat; ragu → sebut kitab saja / `tq`.
- Ada `df`/`mw`/`la` → `tk` wajib. Ada `mw`/`la` atau jenis `kisah` → `kh` wajib.

## 4. Gaya
- Bahasa Indonesia natural dan hangat untuk pembaca umum; tanpa jargon akademis; tanpa kata "unit"/kode internal di teks pembaca.
- ﷺ di terjemah dan prosa; di `mt` shalawat ditulis seperti kitab. Eja **taubat**.
- Kosakata `mf`: `<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>…`, tanpa `<thead>/<tbody>`; `mfn` = jumlah baris.
- SVG: **kreatif dan ilustratif, bukan kotak-kotak** (timbangan, jalan berkelok, tangga, pohon, rumah, pintu, hati, timeline, dll.; lihat PANDUAN "Aturan SVG"). Wajib ≥ 1 SVG bila L ≥ `viz_L`; `cek_mutu` menolak SVG yang didominasi `rect` (`SVG KOTAK`). Hanya kelas `sv-*`, tanpa `#hex`. Larangan `<a href="#…">`.
