"""test_filtre.py : aucun signal ne fait déborder le filtre (8 bits).

Les tables exactes du Z80, face aux pires signaux possibles : ceux qui poussent la
résonance à chaque instant, et des ondes de toutes les périodes autour d'elle, à
pleine amplitude, à partir d'états défavorables.  Pour chaque coupure (demi-index)
et chaque résonance, la crête la plus haute de tout le calcul.  Les notes graves
(mi-cadence) ont droit à plus de résonance tout en haut : elles sont essayées avec
toutes les images du synthé et les quatre saturations.

    python tools/test_filtre.py [-v]
"""
import os
import sys
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import courbes as K  # noqa: E402
import ondes as O  # noqa: E402

F32 = np.array([[O.signe(h) * 256 + l for l, h in zip(*O.table_f(i))] for i in range(O.NF)], dtype=np.int64)
Q16 = np.array([[O.signe(x) for x in O.table_q(q)] for q in range(O.NQ)], dtype=np.int64)
COUPES = sorted(set(O.table_coupure()))


def grave(n):
    """-> crête pour chaque coupure, toutes ondes et résonances confondues"""
    B = O.banques()
    images = np.array(B[4] + B[6], dtype=np.int64)
    formes = np.array([[O.signe(x) for x in O.table_forme(*f)] for f in O.FORMES], dtype=np.int64)
    plan = np.frombuffer(O.table_resonance(True), dtype=np.uint8).reshape(16, 32)
    Kc, M, _ = K.cycle(K.freq(n), K.FE / 2)
    C, q0, I, f = [x.ravel() for x in np.meshgrid(COUPES, (0, 4, 8, 11, 14), np.arange(128), np.arange(4), indexing="ij")]
    q = plan[q0, C >> 1]
    low = np.zeros(len(C), dtype=np.int64)
    band, crete = low.copy(), np.zeros(len(C))
    for t in range(3 * M):
        x = formes[f, 2 * images[I, int(t * Kc / M % 1 * 256)] & 255]
        b = band >> 8
        low = np.clip(low + F32[(C + 1) >> 1, b & 255], -32768, 32767)
        h = x - (low >> 8) + Q16[q, b & 255]
        band = np.clip(band + F32[C >> 1, np.clip(h, -128, 127) & 255], -32768, 32767)
        crete = np.maximum(crete, np.maximum(np.maximum(np.abs(low), np.abs(band)) / 256, np.abs(h)))
    return [int(np.ceil(crete[C == c].max())) for c in COUPES]


def pire(c, N=9000):
    """-> crête pour chaque résonance"""
    F, Q = (F32[(c + 1) >> 1], F32[c >> 1]), Q16
    plan = np.frombuffer(O.table_resonance(False), dtype=np.uint8).reshape(16, 32)
    rng = np.random.default_rng(c)
    q0, mode = rng.integers(0, 15, N), rng.integers(0, 5, N)
    q = plan[q0, c >> 1]
    A = O.AMP
    f = np.sqrt(O.coef_f((c + 1) >> 1) * O.coef_f(c >> 1))
    per = rng.uniform(.4, 3, N) * np.pi / np.arcsin(min(1, f / 2))
    depart = np.minimum(70, A / np.array([O.amort(i) for i in range(O.NQ)])[q])
    th, ph = rng.uniform(0, 2 * np.pi, N), rng.uniform(0, 1, N)
    low, band, crete = (np.cos(th) * depart * 256).astype(np.int64), (np.sin(th) * depart * 256).astype(np.int64), np.zeros(N)
    for t in range(int(min(2500, 30 * per.max()))):
        p = (t / per + ph) % 1
        x = np.select([mode == 0, mode == 1, mode == 2, mode == 3],
                      [np.where(band >= 0, A, -A), np.where(p < .5, A, -A), np.where(low >= 0, -A, A), np.round(A * (2 * p - 1)).astype(np.int64)],
                      np.round(A * np.sin(2 * np.pi * p)).astype(np.int64))
        b = band >> 8
        low = np.clip(low + F[0][b & 255], -32768, 32767)
        h = x - (low >> 8) + Q[q, b & 255]
        band = np.clip(band + F[1][np.clip(h, -128, 127) & 255], -32768, 32767)
        crete = np.maximum(crete, np.maximum(np.maximum(np.abs(low), np.abs(band)) / 256, np.abs(h)))
    return c, [int(np.ceil(crete[q0 == k].max())) for k in range(15)]


if __name__ == "__main__":
    with Pool() as p:
        g = p.map_async(grave, range(35, K.BASCULE), chunksize=1)
        R = p.map(pire, COUPES, chunksize=1)
        graves = np.max(g.get(), 0)
    if "-v" in sys.argv:
        for c, m in R:
            print("%2d  " % c + " ".join("%3d" % x for x in m))
    haut = max(max(m) for _, m in R)
    assert haut <= 127, [(c, m) for c, m in R if max(m) > 127]
    print("OK    %d coupures x 15 résonances, pires signaux : crête %d sur 127" % (len(R), haut))
    assert graves.max() <= 127, list(zip(COUPES, graves))
    print("OK    notes graves, toutes les ondes : crête %d sur 127" % graves.max())
