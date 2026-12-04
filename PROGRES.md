# PROGRES Syarh 'Uqud al-Lujjain

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-04 09:08 WIB_

- Bahasan berterjemah: **2 / 66** · bersyarah: **2**
- Takhrij tercatat: 3
- File syarah bahasan: B01: 2 bahasan
<!-- OTOMATIS:SELESAI -->

## Status

- 2026-12-04: Proyek dibuat. Sumber: ketabonline 55172 (75 hlm.) diambil lengkap ke `sumber/uqud-ketabonline.txt`. Kerangka 6 bagian, 66 bahasan, ±55 ribu huruf Arab gundul.
- Sampel pertama: `01/kitab.json`, `01-001` (ayat mu'asyarah bil ma'ruf), `01-002` (wasiat Haji Wada') **disetujui**. PANDUAN dan AMBANG **TERKUNCI 2026-12-04**.
- Revisi setelah sampel: tema dikalemkan (rose pudar + merah marun); tiap bahasan dibuka "Matan 'Uqud al-Lujjain" (Arab matan otomatis + `mtr`) sebelum syarah; SVG wajib kreatif (cek `SVG KOTAK`).
- Eksekusi ditunda atas keputusan Udox. Posisi berikutnya: **01-003**.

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
