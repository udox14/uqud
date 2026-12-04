# PROGRES Syarh 'Uqud al-Lujjain

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-04 09:41 WIB_

- Bahasan berterjemah: **3 / 66** · bersyarah: **3**
- Takhrij tercatat: 5
- File syarah bahasan: B01: 3 bahasan
<!-- OTOMATIS:SELESAI -->

## Status

- 2026-12-04: Proyek dibuat. Sumber: ketabonline 55172 (75 hlm.) diambil lengkap ke `sumber/uqud-ketabonline.txt`. Kerangka 6 bagian, 66 bahasan, ±55 ribu huruf Arab gundul.
- Sampel pertama: `01/kitab.json`, `01-001` (ayat mu'asyarah bil ma'ruf), `01-002` (wasiat Haji Wada') **disetujui**. PANDUAN dan AMBANG **TERKUNCI 2026-12-04**.
- Revisi setelah sampel: tema dikalemkan (rose pudar + merah marun); tiap bahasan dibuka "Matan 'Uqud al-Lujjain" (Arab matan otomatis + `mtr`) sebelum syarah; SVG wajib kreatif (cek `SVG KOTAK`).
- Eksekusi ditunda atas keputusan Udox.
- 2026-12-04: Eksekusi dimulai. `01-003` (hak istri riwayat Mu'awiyah bin Haidah + niat membayar mahar) selesai sebagai sampel eksekusi, `mkor` untuk kurung rusak hadits kedua. Menunggu review Udox. Posisi berikutnya: **01-004**.
- 2026-12-04: `build.py` `matan_only()` diperbaiki atas izin Udox: kotak Matan kini memulai paragraf baru bila `<p>` di `mt` dibuka `<span class="m">` berawalan قال/روي/عن (hadits baru). 01-001 dan 01-002 tidak berubah.

## Keputusan Udox

- Isi kitab tidak boleh dikurangi sama sekali; catatan boleh.
- Tema warna pink dan merah, versi kalem (rose pudar + merah marun); pink terang awal terlalu mencolok.
- Catatan kritis sampai cara memahaminya (`pm`), dan khurafat/Israiliyat dijelaskan (`kh`).
- Satu jilid. Metode/tools mengikuti proyek Ihya, disesuaikan.

## Istilah baku

| Arab | Dipakai |
|---|---|
| مُعَاشَرَةٌ بِالْمَعْرُوْفِ | mu'asyarah bil ma'ruf (pergaulan yang patut) |
| نُشُوْزٌ | nusyuz (pembangkangan istri terhadap kewajiban nikah) |
| قِوَامَةٌ | qiwamah (kepemimpinan dan tanggung jawab suami) |
| نَفَقَةٌ | nafkah |
| كِسْوَةٌ | pakaian (kiswah) |
| قَسْمٌ | giliran (qasm) |

## Rencana eksekusi (belum diputuskan)

Usulan: Pasal 2 dan Pasal 4 dikerjakan Claude (takhrij paling rawan, Israiliyat Dawud); Pasal 3 dan Khatimah boleh Gemini (Antigravity) dengan audit takhrij acak; Muqaddimah terakhir.

## Catatan antar-chat

- Pembagian bahasan ada di `sumber/parse.py` (`KITAB`, `SAMBUNG`). Jangan diubah setelah ada bahasan yang disyarah tanpa izin Udox.
- Kurung sumber yang rusak (perlu `mkor`): 01-003, 02-002, 02-003, 02-010…02-013, 02-017, 05-001, 05-006, 05-007 (cek dengan `ambil.py … --html`).
