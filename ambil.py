#!/usr/bin/env python3
"""Keluarkan bahan kerja ringkas (jangan membaca data.json / dist langsung).

Pakai:
  python3 ambil.py --daftar        -> 6 bagian (0 Muqaddimah, 1-4 Pasal, 5 Khatimah): jumlah bahasan & yang sudah disyarah
  python3 ambil.py 1               -> peta Pasal 1: daftar bahasan (id, halaman, panjang, jenis tebakan, cuplikan)
  python3 ambil.py 01-002          -> satu bahasan: teks sumber per paragraf apa adanya (matan 'Uqud di dalam ( ),
                                      sisipan hadits/ayat Syaikh Nawawi di dalam { }) + HTML matan bawaan
  python3 ambil.py 01-002..01-004  -> beberapa bahasan berurutan
Teks sumber inilah patokan "tidak boleh dikurangi": cek_mutu.py membandingkan kerangka huruf mt dengan sumber ini.
"""
import json, os, re, sys, glob, signal
if hasattr(signal, 'SIGPIPE'): signal.signal(signal.SIGPIPE, signal.SIG_DFL)
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass

ROOT = os.path.dirname(os.path.abspath(__file__))
J = json.load(open(os.path.join(ROOT, 'data.json'), encoding='utf-8'))
K = J['KITAB']
U = {u['id']: (k, u) for k in K for u in k['u']}
ORDER = [u['id'] for k in K for u in k['u']]
DONE = {os.path.basename(f)[:-5] for f in glob.glob(os.path.join(ROOT, 'syarah', '[0-9][0-9]', '[0-9][0-9]-[0-9][0-9][0-9].json'))}

def show(uid, html):
    k, u = U[uid]
    print('=' * 72)
    print('[%s] %s · hlm. %s · %d huruf · jenis (tebakan): %s%s' % (uid, k['id'], u['pg'], u['len'], u['jn'],
          '  · (file syarah sudah ada)' if uid in DONE else ''))
    print('-' * 72)
    for i, p in enumerate(u['src'], 1):
        print('  ¶%d  %s' % (i, p))
    if html:
        print('-' * 72)
        print('  HTML: ' + u['mt'])

args = [a for a in sys.argv[1:] if not a.startswith('--')]
if '--daftar' in sys.argv:
    for k in K:
        d = sum(1 for u in k['u'] if u['id'] in DONE)
        print('%d  %2d bahasan  %5d huruf  %s%-46s' % (k['kn'], len(k['u']), sum(u['len'] for u in k['u']),
              ('✓%-3d ' % d) if d else '     ', k['id']))
    sys.exit()
if not args:
    print(__doc__); sys.exit()
a = args[0]
if re.fullmatch(r'\d', a):
    k = K[int(a)]
    print('BAGIAN %d · %s · %s · %d bahasan' % (k['kn'], k['id'], k['ar'], len(k['u'])))
    for u in k['u']:
        print('  %s%s hlm.%-6s %5d h  %-8s %s' % (u['id'], '✓' if u['id'] in DONE else ' ', u['pg'], u['len'], u['jn'], u['tar'][:60]))
    sys.exit()
m = re.fullmatch(r'(\d\d-\d\d\d)(?:\.\.(\d\d-\d\d\d))?', a)
if not m or m.group(1) not in U:
    print('Bahasan tidak dikenal: %s (bentuk: 01-002 atau 01-002..01-005)' % a); sys.exit(1)
i0 = ORDER.index(m.group(1)); i1 = ORDER.index(m.group(2)) if m.group(2) else i0
for uid in ORDER[i0:i1 + 1]:
    show(uid, '--html' in sys.argv)
