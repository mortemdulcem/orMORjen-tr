# -*- coding: utf-8 -*-
"""0CG §9 parametre 43: PC1 ve PC2 boyunca ortalama bicimden +-3 SS uca ince plaka spline izgarasi (on/koronal izdusum, x-z)."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Z = np.load('gm_ara.npz'); M, W, sd, AD = Z['M'], Z['W'], Z['sd'], list(Z['AD'])
def tps(src, dst):
    n = len(src); U = lambda r: np.where(r > 0, r**2 * np.log(r + 1e-300), 0)
    K = U(np.linalg.norm(src[:, None] - src[None], axis=2)); P = np.c_[np.ones(n), src]
    L = np.zeros((n + 3, n + 3)); L[:n, :n] = K; L[:n, n:] = P; L[n:, :n] = P.T
    Y = np.zeros((n + 3, 2)); Y[:n] = dst; c = np.linalg.solve(L, Y)
    return lambda q: U(np.linalg.norm(q[:, None] - src[None], axis=2)) @ c[:n] + np.c_[np.ones(len(q)), q] @ c[n:]
pr = lambda S: S[:, [0, 2]]     # LPS: +x hastanin solu -> on gorunumde izleyicinin sagi; z yukari
src = pr(M); lo, hi = src.min(0), src.max(0); pad = (hi - lo) * 0.15
gx = np.linspace(lo[0] - pad[0], hi[0] + pad[0], 25); gz = np.linspace(lo[1] - pad[1], hi[1] + pad[1], 13)
fig, ax = plt.subplots(2, 2, figsize=(11, 6.2))
for i, pc in enumerate((0, 1)):
    for j, s in enumerate((-3, 3)):
        dst = pr(M + s * sd[pc] * W[pc].reshape(M.shape)); f = tps(src, dst); a = ax[i, j]
        for x in gx:
            q = f(np.c_[np.full(gz.size, x), gz]); a.plot(q[:, 0], q[:, 1], color='#9aa5b1', lw=0.6)
        for z in gz:
            q = f(np.c_[gx, np.full(gx.size, z)]); a.plot(q[:, 0], q[:, 1], color='#9aa5b1', lw=0.6)
        a.scatter(src[:, 0], src[:, 1], s=14, color='#b0b0b0', zorder=3, label='ortalama biçim')
        a.scatter(dst[:, 0], dst[:, 1], s=20, color='#1f4e79', zorder=4, label=f'PC{pc+1} {s:+d} SS')
        for k, ad in enumerate(AD): a.annotate(ad, dst[k], fontsize=6.5, xytext=(3, 3), textcoords='offset points')
        a.set_aspect('equal'); a.set_xticks([]); a.set_yticks([]); a.set_title(f'PC{pc+1}, {s:+d} SS', fontsize=10)
        a.legend(fontsize=6.5, loc='lower right', frameon=False)
fig.suptitle('İnce plaka spline deformasyon ızgarası — ön görünüm (n=393; 12 landmark)', fontsize=11)
fig.tight_layout(); fig.savefig('p43_ince_plaka_spline.png', dpi=200); print('ok')
