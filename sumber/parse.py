#!/usr/bin/env python3
"""Bangun ../data.json dari sumber/uqud-ketabonline.txt (Syarh 'Uqud al-Lujjain, ketabonline 55172, 75 halaman).

Pembagian bahasan ditetapkan tangan di POTONG (nomor baris sumber, dihitung dari 0) agar tiap bahasan utuh secara tema.
Baris di SAMBUNG adalah lanjutan kalimat yang terpotong pergantian halaman: digabung ke paragraf sebelumnya.
Jalankan ulang hanya bila sumber/koreksi berubah:  python3 sumber/parse.py
"""
import json, os, re, html, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'sumber', 'uqud-ketabonline.txt')

KITAB = [
    # kn, judul Arab, judul Indonesia, baris judul (None = tanpa), daftar bahasan (daftar baris)
    (0, 'مُقَدِّمَةُ الشَّارِحِ وَالْمُصَنِّفِ', 'Muqaddimah', None, [
        [1, 2, 3, 4, 5, 6, 7], [8, 10], [11, 12], [14, 15, 16], [18, 19, 20]]),
    (1, 'الْفَصْلُ الْأَوَّلُ فِيْ بَيَانِ حُقُوْقِ الزَّوْجَةِ الْوَاجِبَةِ عَلَى الزَّوْجِ', 'Pasal 1: Hak Istri atas Suami', 21, [
        [23], [25, 27], [28, 29], [31, 32], [34, 36], [37], [40, 41], [43], [44], [46], [48, 50], [52, 53, 54]]),
    (2, 'الْفَصْلُ الثَّانِيْ فِيْ حُقُوْقِ الزَّوْجِ الْوَاجِبَةِ عَلَى الزَّوْجَةِ', 'Pasal 2: Hak Suami atas Istri', 55, [
        [56, 58], [60], [62, 63, 64], [66, 68], [69, 71], [72, 73, 75], [76, 78], [79, 81, 83], [84, 85], [87, 88, 89],
        [91, 92, 93], [95, 96], [98, 100], [102, 104], [106, 107], [109], [111, 113], [115, 117], [119], [121], [123]]),
    (3, 'الْفَصْلُ الثَّالِثُ فِيْ فَضْلِ صَلَاةِ الْمَرْأَةِ فِيْ بَيْتِهَا وَأَنَّهُ أَفْضَلُ مِنْ صَلَاتِهَا فِيْ الْمَسْجِدِ مَعَ النَّبِيِّ ﷺ', 'Pasal 3: Keutamaan Shalat Wanita di Rumahnya', 125, [
        [128], [130, 132], [134, 135], [137, 138], [140, 142], [144, 145], [147], [150, 151]]),
    (4, 'الْفَصْلُ الرَّابِعُ فِيْ حُرْمَةِ نَظَرِ الرَّجُلِ إِلَى النِّسَاءِ الْأَجْنَبِيَّاتِ وَعَكْسِهِ', 'Pasal 4: Haramnya Memandang Lawan Jenis', 152, [
        [154, 155, 156], [158, 160], [161, 162, 163, 165, 166, 167, 168], [169], [171, 172], [174], [176, 178]]),
    (5, 'خَاتِمَةٌ فِيْ ذِكْرِ أَحْوَالِ بَعْضِ النِّسَاءِ', 'Khatimah: Kisah Para Wanita', 179, [
        [180, 182, 183], [185], [188, 189], [191], [193, 195], [197, 198], [200, 202, 203], [205, 206], [208, 209],
        [211, 212], [214, 216], [218], [220, 221]]),
]
SAMBUNG = {38: 37, 124: 123, 126: 125, 141: 140, 148: 147, 186: 185, 222: 221, 223: 221, 224: 221, 225: 221, 226: 221}

def tebak_jenis(t):
    if re.search(r'^\s*[\{(]?\s*و?حكي|حُكِيَ|حكي|^\s*كان ل|رأيتُ امرأةً|^\s*\(?وَ?كَانَ', t): return 'kisah'
    if re.search(r'يجوز|يحرم|يجب|يُستحب|يستحب|يكره|واجب', t) and not re.search(r'قال صلى|صَلَى اللهُ عَلَيْهِ', t): return 'fiqh'
    if re.search(r'قال الله|قَالَ اللهُ|سورة', t): return 'dalil'
    if re.search(r'صلى الله عليه وسلم|صَلَى اللهُ عَلَيْهِ', t): return 'dalil'
    return 'nasihat'

def to_html(t):
    """Teks sumber -> HTML matan bawaan: ( … ) = lafaz matan 'Uqud, { … } = nukilan hadits/ayat sisipan Syaikh Nawawi."""
    t = re.sub(r'\s*<\s*ص\s*\d+\s*>\s*', ' ', t)          # penanda halaman cetak lama dibuang dari matan
    t = re.sub(r'\s+', ' ', t).strip()
    e = html.escape(t, quote=False)
    e = e.replace('&gt;&lt;', '…').replace('&lt;', '‹').replace('&gt;', '›')
    out, depth_m, depth_h = [], 0, 0
    for ch in e:
        if ch == '(':
            if depth_m == 0: out.append('<span class="m">')
            depth_m += 1; out.append(ch)
        elif ch == ')' and depth_m:
            out.append(ch); depth_m -= 1
            if depth_m == 0: out.append('</span>')
        elif ch == '{' and depth_h == 0 and depth_m == 0:
            out.append('<span class="h">{'); depth_h = 1
        elif ch == '}' and depth_h:
            out.append('}</span>'); depth_h = 0
        else:
            out.append(ch)
    s = ''.join(out)
    s += '</span>' * depth_m + ('</span>' if depth_h else '')
    return s

def main():
    L = open(SRC, encoding='utf-8').read().split('\n')
    page_of, pg = {}, 0
    for i, l in enumerate(L):
        m = re.match(r'###PAGE (\d+)', l)
        if m: pg = int(m.group(1))
        page_of[i] = pg
    para = {i: l for i, l in enumerate(L) if l and not l.startswith('###') and not l.startswith('##ERR')}
    for c, p in sorted(SAMBUNG.items()):
        para[p] = para[p].rstrip() + ' ' + para.pop(c).strip()
    used = set(SAMBUNG)
    K = []
    for kn, ar, idn, hline, groups in KITAB:
        if hline is not None: used.add(hline)
        k = {'kn': kn, 'rb': 0, 'ar': ar, 'id': idn, 'heads': [], 'u': []}
        for ui, g in enumerate(groups, 1):
            used.update(g)
            ps = [para[i] for i in g]
            pgs = sorted({page_of[i] for i in g} | {page_of[c] for c, p in SAMBUNG.items() if p in g})
            plain = re.sub(r'\s*<\s*ص\s*\d+\s*>\s*', ' ', ' '.join(ps))
            letters = len(re.findall(r'[ء-ي]', plain))
            k['u'].append({
                'id': '%02d-%03d' % (kn, ui), 'hp': None,
                'pg': str(pgs[0]) if pgs[0] == pgs[-1] else '%d–%d' % (pgs[0], pgs[-1]),
                'mt': ''.join('<p>%s</p>' % to_html(p) for p in ps),
                'src': ps, 'len': letters, 'jn': tebak_jenis(plain),
                'tar': re.sub(r'[()\{\}]', '', re.sub(r'[ً-ٰٟ]', '', plain))[:70].strip(), 'fn': []})
        K.append(k)
    lost = [i for i in para if i not in used]
    if lost:
        print('PERINGATAN: baris sumber tidak masuk bahasan mana pun:', lost)
    J = {'meta': {'sumber': "ketabonline.com/ar/books/55172 (asal: asy-Syamilah adz-Dzahabiyyah), 75 halaman",
                  'judul': "Syarh 'Uqud al-Lujjain fi Bayan Huquq az-Zaujain", 'pengarang': 'Muhammad Nawawi bin Umar al-Bantani (w. 1316 H)'},
         'RUBU': [], 'KITAB': K}
    json.dump(J, open(os.path.join(ROOT, 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    n = sum(len(k['u']) for k in K); tot = sum(u['len'] for k in K for u in k['u'])
    print('data.json: %d bagian, %d bahasan, %d huruf Arab' % (len(K), n, tot))
    for k in K:
        print('  %d %-45s %2d bahasan  %6d huruf' % (k['kn'], k['id'], len(k['u']), sum(u['len'] for u in k['u'])))

if __name__ == '__main__':
    main()
