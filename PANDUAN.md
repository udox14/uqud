# PANDUAN Syarh 'Uqud al-Lujjain

> **Status: TERKUNCI (2026-12-04).** Sampel pertama (`01-001`, `01-002`, `01/kitab.json`) disetujui Udox. Format isian (§4), urutan tampilan (matan saja → syarah berselang-seling terjemah), harakat penuh, aturan utuh (§3), aturan SVG kreatif, tema rose kalem + merah marun, satu jilid, dan ambang `AMBANG` di `cek_mutu.py` telah dikunci. Ubah hanya bila Udox minta.

## 1. Tujuan

Buku digital *Syarh 'Uqud al-Lujjain fi Bayan Huquq az-Zaujain* karya Syaikh Muhammad Nawawi al-Bantani (w. 1316 H) untuk pembaca Maktabah/Kitabuna. Isinya:

1. **Teks kitab utuh**: matan *'Uqud al-Lujjain* dan syarah Syaikh Nawawi, **berharakat penuh**, tanpa satu kata pun dikurangi (§3).
2. **Terjemah utuh** per paragraf, berpasangan dengan teks Arab.
3. **Takhrij** setiap hadits/atsar dengan derajatnya (popup angka kecil), plus catatan takhrij bila ada riwayat lemah/palsu.
4. **Penjelasan** setara Fathul Qarib: makna, fiqh Syafi'i (mu'tamad), dalil, visual.
5. **Cara memahami** (`pm`): bagaimana teks yang keras/terdengar timpang dibaca dengan benar (konteks, maqashid, mu'asyarah bil ma'ruf, kaidah fiqh), tanpa mengubah teksnya.
6. **Meluruskan khurafat dan Israiliyat** (`kh`): kisah, klaim, atau riwayat yang tidak berdasar dijelaskan apa adanya, kenapa bermasalah, dan apa penggantinya yang shahih.

Prinsip Udox: **isi kitab tidak boleh dikurangi; memberi catatan boleh.** Catatan sekeras apa pun ditulis di kolom tambahan, bukan dengan memotong atau menghaluskan teks/terjemah.

## 2. Isi folder `C:\DATA\uqud`

| File | Fungsi | Diubah? |
|---|---|---|
| `PANDUAN.md`, `AGENTS.md` | aturan | hanya bila Udox minta |
| `PROGRES.md` | status, istilah baku, catatan antar-chat | **ya, tiap akhir chat** |
| `data.json` | kerangka: 6 bagian (0 Muqaddimah, 1–4 Pasal, 5 Khatimah), 66 bahasan, teks sumber per paragraf | jangan (hasil `sumber/parse.py`) |
| `syarah/NN/kitab.json` | pengantar & kesimpulan tiap bagian | **ya** |
| `syarah/NN/NN-UUU.json` | isian satu bahasan | **ya, ini kerjanya** |
| `ambil.py` | menampilkan teks sumber satu bahasan | tidak |
| `cek_mutu.py` | gerbang mutu (harus `TOTAL ISSUES: 0`) | ambang hanya bila Udox minta |
| `build.py` | validasi + gabung → `dist/Uqudul-Lujjain.html` | tidak |
| `template.html`, `style.css` | pembaca (tema Pink–Merah) | bila perlu fitur baru |
| `jilid.json` | satu jilid | tidak |
| `sumber/` | `uqud-ketabonline.txt` (75 hlm., ketabonline 55172 ← Syamilah Dzahabiyyah), `parse.py` | |

## 3. Aturan "utuh"

- `mt` adalah teks sumber bahasan itu **seluruhnya**: lafaz matan (dalam kurung di sumber) dan syarah Syaikh Nawawi, termasuk kisah, syair, nukilan, dan kalimat yang kita kritik.
- `cek_mutu` membandingkan kerangka huruf `mt` (tanpa harakat dan tanda baca) dengan sumber **kata demi kata**. Kata hilang, bertambah, atau tertukar = gagal `TIDAK UTUH`.
- Salah ketik sumber yang jelas (mis. `وجههل` → `وجهها`, `إته` → `إنه`) dibetulkan lewat `"kor": {"وجههل": "وجهها"}` dan disebut di `catatan`. Jangan membetulkan apa pun yang masih mungkin benar.
- Lafaz matan ditandai `<span class="m">( … )</span>`, sisipan hadits/ayat Syaikh Nawawi `<span class="h">{ … }</span>`. Batasnya harus sama dengan `mt` bawaan (`ambil.py … --html`). Bila kurung sumber jelas rusak (tidak ditutup, dsb.) dan batas matan dibetulkan, tulis penjelasannya di `"mkor"`.
- Penanda halaman cetak lama `< ص 4 >` dibuang dari `mt`.
- Shalawat ditulis seperti di kitab (`صَلَّى اللهُ عَلَيْهِ وَسَلَّمَ`), jangan diganti ﷺ di `mt`. Di terjemah pakai ﷺ.
- Syair (`… >< …`) ditulis sebagai satu `<p>` dengan `<span class="syair">` dan pemisah ` … `.

## 4. Format `syarah/NN/NN-UUU.json`

```json
{
  "id": "01-002",
  "title": "Wasiat Nabi tentang Wanita di Haji Wada'",
  "jn": "dalil",
  "mt": "<p><span class=\"m\">(رُوِيَ عَنِ النَّبِيِّ …)</span> أَيْ آخِرَ حَجِّهِ … <sup class=\"fn\">1</sup></p>",
  "mtr": "<p>Diriwayatkan dari Nabi ﷺ bahwa … (terjemah matan saja)</p>",
  "tr": "<p><b class=\"m\">(Diriwayatkan dari Nabi ﷺ …)</b> yakni haji terakhir beliau … <sup class=\"fn\">1</sup></p>",
  "fn": [{"n": 1, "h": "<p>Diriwayatkan at-Tirmidzi (no. 1163) dan Ibnu Majah (no. 1851) dari 'Amr bin al-Ahwash …</p>", "dk": "hs"}],
  "rk": "<ol class=\"rk\"><li>…</li></ol>",
  "mf": "<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>…</table>", "mfn": 8,
  "ex": "<h4>1. …</h4><p>…</p>",
  "tk": "<p>…catatan takhrij: wajib bila ada derajat df/mw/la…</p>",
  "pm": "<p>…cara memahami…</p>",
  "kh": "<h4>…</h4><p>…</p>",
  "kr": "<p>…opsional…</p>",
  "is": "<p>…pelajaran dan amaliah…</p>",
  "nt": "<section class=\"nb nb-k\">…</section>",
  "kor": {}, "mkor": "", "catatan": "bebas, tidak ditampilkan"
}
```

| Isian | Tampil sebagai | Isi |
|---|---|---|
| `title` | judul bahasan | 2–9 kata |
| `jn` | label jenis | `dalil` (ayat/hadits), `fiqh` (hukum), `kisah` (hikayat), `nasihat` (adab/nasihat) |
| `mtr` | Matan 'Uqud al-Lujjain (terjemah) | terjemah **lafaz matan saja**, utuh dan mengalir, tanpa nomor takhrij. Teks Arab matannya diambil otomatis oleh `build.py` dari isi `<span class="m">` di `mt`, jadi tidak ditulis ulang |
| `mt` | Syarah dan Terjemah | utuh (§3), **harakat penuh** (matan dan syarah), `<p>` mengikuti paragraf sumber; paragraf > ±700 huruf boleh dipecah |
| `tr` | Terjemah | utuh, natural, **jumlah `<p>` sama persis** dengan `mt`; terjemah lafaz matan ditandai `<b class="m">( … )</b>`; penanda `<sup class="fn">n</sup>` di tempat yang sama |
| `fn` | popup takhrij | satu butir per hadits/atsar/ayat-yang-dikutip-sebagai-hadits: `n`, `h` (HTML: sumber, nomor, perawi sahabat, penilaian ulama), `dk` |
| `rk` | Ringkasan Inti | 3–6 butir |
| `mf`, `mfn` | Kosakata | 3 kolom (§9 PANDUAN Ihya), lafaz berharakat + `.sr` bentuk kata bila ada |
| `ex` | Penjelasan | `<h4>1. …</h4>` bernomor: makna kalimat demi kalimat, fiqh mu'tamad, dalil pendukung, visual/tabel |
| `tk` | Catatan Takhrij | wajib bila ada `df`/`mw`/`la`: riwayat mana yang lemah/palsu, siapa yang menilai, apa pengganti shahihnya |
| `pm` | Cara Memahami | wajib di semua bahasan: membaca teks dengan benar (konteks zaman, batasan fiqh, hak timbal balik, kaidah), tanpa membuang teks |
| `kh` | Meluruskan Khurafat dan Israiliyat | wajib untuk jenis `kisah` dan bila ada riwayat `mw`/`la`; boleh dipakai di mana saja ada klaim ganjil |
| `kr` | Catatan Kritis dan Konteks | opsional |
| `is` | Pelajaran dan Amaliah | praktis untuk rumah tangga sekarang |
| `nt` | Miskonsepsi | `<section class="nb nb-k">` + ≥ 1 `.kr` |

Kode derajat `dk`: `sh` shahih · `hs` hasan · `df` dha'if · `mw` maudhu' · `la` tidak ditemukan asalnya · `mq` mauquf (ucapan sahabat/tabi'in) · `rj` merujuk takhrij sebelumnya · `tq` sumber saja (kisah/ucapan ulama yang tidak dinilai).

### Urutan tampilan satu bahasan

1. **Matan 'Uqud al-Lujjain**: teks Arab matan saja (otomatis dari `mt`) lalu terjemahnya (`mtr`).
2. **Syarah dan Terjemah**: `mt` (matan merah tebal + syarah Syaikh Nawawi) berselang-seling dengan `tr` per paragraf.
3. Ringkasan, Kosakata, Penjelasan, Catatan Takhrij, Cara Memahami, Khurafat & Israiliyat, Catatan Kritis, Amaliah, Miskonsepsi.

## 5. Takhrij

- Tidak ada kitab takhrij resmi untuk 'Uqud al-Lujjain. Takhrij disusun dari kitab induk (Shahihain, Sunan, Musnad Ahmad, al-Mu'jam ath-Thabarani, al-Mustadrak) dan penilaian huffazh yang dikenal (at-Tirmidzi, al-Hakim/adz-Dzahabi, al-Mundziri *at-Targhib*, al-Haitsami *Majma' az-Zawa'id*, al-'Iraqi *al-Mughni*, Ibnu Hajar, as-Suyuthi, al-Albani sebagai pembanding modern).
- **Jangan mengarang nomor hadits atau penilaian.** Bila tidak yakin nomornya, sebut kitab dan bab saja. Bila tidak yakin derajatnya, pilih `tq` dan jelaskan di `h`.
- Riwayat yang tidak ditemukan dalam kitab hadits yang dikenal → `la`, dengan kalimat "tidak kami temukan dalam kitab-kitab hadits yang mu'tabar".
- Kajian FK3 (*Wajah Baru Relasi Suami-Istri: Telaah Kitab 'Uqud al-Lujjayn*, LKiS 2001) boleh disebut sebagai pembanding, bukan satu-satunya dasar.

## 6. Kedalaman (TERKUNCI, lihat `AMBANG`)

L = jumlah huruf Arab gundul bahasan (`ambil.py`). Ex minimal = rasio × L (dalil 2,2 · fiqh 2,4 · kisah 1,5 · nasihat 1,8), dengan batas bawah dan atas. `<h4>` bertambah dengan L. Visual/tabel wajib di atas ambang tertentu. `pm` ≥ 500–700 huruf, `kh` ≥ 450 huruf bila wajib, `is` ≥ 400–450 huruf.

## 7. Rujukan

- Fiqh: *Fath al-Qarib* & *Nihayat az-Zain* (Syaikh Nawawi sendiri), *Minhaj ath-Thalibin*, *Tuhfat al-Muhtaj*, *Nihayat al-Muhtaj*, *Fath al-Mu'in*, *I'anat ath-Thalibin*. "Syarh an-Nihayah 'ala al-Ghayah" yang sering dinukil Syaikh Nawawi adalah *Nihayat al-Amal* karya Syaikh Muhammad al-Mishri (syarah *Ghayat al-Ikhtishar*).
- Tafsir: ath-Thabari, Ibnu Katsir, al-Qurthubi, ar-Razi, *Marah Labid* (Syaikh Nawawi).
- Akhlak: *Ihya'* Kitab Adab an-Nikah (al-Ghazali), *az-Zawajir* (Ibnu Hajar al-Haitami), *Tanbih al-Ghafilin* (Abu al-Laits).
- Rujukan luar `sumber/` → parafrase Indonesia dengan atribusi, **tanpa kutipan Arab karangan sendiri dan tanpa nomor halaman**. Ayat dengan rujukan QS. surah:ayat.

## 8. Gaya bahasa

Sama dengan PANDUAN Ihya §8: Indonesia natural dan hangat, tanpa jargon akademis, tanpa kata "unit"/kode internal; ﷺ untuk Nabi; *radhiyallahu 'anhu* lengkap; **taubat**. Nada catatan: hormat kepada Syaikh Nawawi dan pengarang matan, jujur soal kualitas riwayat, adil kepada suami dan istri. Hindari bahasa yang menghakimi kelompok mana pun (pesantren maupun pengkritik kitab).

## 9. Katalog komponen

Semua komponen PANDUAN Ihya §9 berlaku (`.viz` + `.flow`/`.fork`/`.ladder`, `.tbl cmp`, `.faidah`, `.kisah`, `.kasus`, `.cards`, `.nb nb-k`/`.kr`, `.peta`, `.ksl`, `.pill`, SVG kelas `sv-*`), **kecuali** kotak `figure.dalil` (tidak ada sumber syarah digital pendamping). Tambahan:

- Matan di `mt`: `<span class="m">`, sisipan hadits/ayat `<span class="h">`, syair `<span class="syair">`.
- Terjemah lafaz matan di `tr`: `<b class="m">`.

### Aturan SVG: kreatif, bukan kotak-kotak (permintaan Udox)

- Setiap bahasan dengan L ≥ ambang `viz_L` **wajib punya minimal satu `<svg>` ilustratif**. Alur `.flow` dari kotak HTML tidak lagi dihitung sebagai visual utama.
- SVG harus **bercerita lewat bentuk**, bukan deretan kotak berisi teks. Pakai metafora yang cocok dengan isi:
  timbangan (hak timbal balik), jalan berkelok dengan perhentian (tahapan nusyuz), tangga/anak tangga (tingkatan pahala atau dosa), pohon (cabang hukum), lingkaran sebab-akibat, peta rumah dengan ruang-ruang (izin masuk, khalwat), jam/hari (giliran), gerbang/pintu (pintu-pintu surga), wajah/mata (pandangan), timeline berliku (kisah), hati, cahaya, rantai, gelombang.
- `cek_mutu` menolak SVG yang `rect`-nya lebih banyak dari bentuk organik (`circle`, `ellipse`, `path`) atau yang bentuk organiknya kurang dari 3 (`SVG KOTAK`).
- Variasikan antar-bahasan: jangan memakai metafora yang sama berturut-turut. Tetap hanya kelas `sv-*`, tanpa `#hex`, teks tidak keluar bingkai, cek tampilan mode gelap.

## 10. Alur satu chat

1. Baca `PANDUAN.md`, `AGENTS.md`, `PROGRES.md`.
2. `python3 ambil.py N` → peta bagian; `python3 ambil.py NN-UUU --html` → teks sumber + HTML matan bawaan.
3. Tulis `syarah/NN/NN-UUU.json`; sekali per bagian `syarah/NN/kitab.json`.
4. `python3 cek_mutu.py NN-UUU` → `TOTAL ISSUES: 0`.
5. `python3 build.py` → `dist/Uqudul-Lujjain.html`.
6. Perbarui `PROGRES.md`, lapor singkat ke Udox.
