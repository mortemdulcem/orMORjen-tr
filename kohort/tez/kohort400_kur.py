# -*- coding: utf-8 -*-
"""0CG: 400 denek tez kohort tablosu (arastirmaci olcumu). Cinsiyet OKUNMAZ.
Kullanim: python3 kohort400_kur.py <mukerrer.json>   (mukerrer.json: {"denekB": "denekA", ...} B cikar, A kalir)"""
import json, glob, re, csv, sys, hashlib, os
K = '/home/claude/ormorjen-tr/kohort'
CIFT = ['OW', 'OH', 'derinlik', 'hacimK', 'hacim', 'OI', 'APalan', 'APcevre',
        'kal_sup', 'kal_inf', 'kal_med', 'kal_lat']
TEK = ['IOD_mf', 'IOD_d', 'BOW_ek', 'BOW_fmo', 'centroid',
       'AI_OW', 'AI_OH', 'AI_derinlik', 'AI_hacim', 'AI_OI', 'AI_APalan', 'AI_APcevre']
muk = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
satir = []
for n in range(1, 401):
    d = 'denek%d' % n
    f = [x for x in (K + '/elle_duzeltme/%s_ELLE_OLCUM.json' % d, K + '/kor_test/elle/%s_ELLE_OLCUM.json' % d) if os.path.exists(x)]
    assert len(f) == 1, (d, f)
    j = json.load(open(f[0])); o = j['olcum']; den = j.get('denetim', {})
    s = {'denek': d, 'kaynak': 'elle_duzeltme' if 'elle_duzeltme' in f[0] else 'kor_test/elle'}
    for p in CIFT:
        for t in ('sag', 'sol'):
            s['%s_%s' % (p, t)] = o.get('%s_%s' % (p, t))
        a, b = s['%s_sag' % p], s['%s_sol' % p]
        s['%s_ort' % p] = round((a + b) / 2, 4) if a is not None and b is not None else None
    for p in TEK:
        s[p] = o.get(p)
    # 2026-12-21: elle_olc AI_* MUTLAK yaziyor; onayli protokol (2026-10-26) ISARETLI: (sag-sol)/ort*100.
    # |isaretli| == kayitli denetimi 400/400 tuttu; burada isaretli yeniden hesaplanir (AI_hacim hacimK uzerinden).
    for ai, p in (('AI_OW', 'OW'), ('AI_OH', 'OH'), ('AI_derinlik', 'derinlik'), ('AI_hacim', 'hacimK'),
                  ('AI_OI', 'OI'), ('AI_APalan', 'APalan'), ('AI_APcevre', 'APcevre')):
        a, b = s[p + '_sag'], s[p + '_sol']
        v = round((a - b) / ((a + b) / 2) * 100, 2)
        assert abs(abs(v) - o[ai]) <= 0.011, (d, ai, v, o[ai])
        s[ai] = v
    uy = den.get('uyari') or []
    s['kapi_RED'] = ';'.join('%s:%s' % (u.get('kapi'), u.get('taraf', u.get('olcu', ''))) for u in uy if u.get('sonuc') == 'RED')
    s['kapi_UYARI'] = ';'.join('%s:%s' % (u.get('kapi'), u.get('taraf', u.get('olcu', ''))) for u in uy if u.get('sonuc') == 'UYARI')
    s['isaretli'] = int(bool(s['kapi_RED']) or den.get('hacim_veri_setine_yazilabilir') is False)
    s['mukerrer_of'] = muk.get(d, '')
    s['analize_girer'] = int(not s['mukerrer_of'])
    satir.append(s)
yol = K + '/tez/kohort400.csv'
with open(yol, 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(satir[0])); w.writeheader(); w.writerows(satir)
print('yazildi', yol, len(satir), 'satir; analize giren', sum(s['analize_girer'] for s in satir),
      '; isaretli', sum(s['isaretli'] for s in satir if s['analize_girer']))
print('SHA256', hashlib.sha256(open(yol, 'rb').read()).hexdigest())
