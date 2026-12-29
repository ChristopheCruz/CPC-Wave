"""niveaux.py : fait jouer chaque son par le vrai moteur, dans le CPC simulé, et le mesure.

Pour chaque son : le niveau de ses notes tel que l'oreille l'entend à peu près
(filtre K, le plus fort 50 ms de chaque note), la part des points aux butées de la
puce, le centre du spectre, et ce qu'il faudrait changer à « vol » pour rejoindre
les autres.  Chaque onde calculée est comparée au modèle, comme dans test_moteur.py.

    RASM=... python tools/niveaux.py [banque | banque.son | premier-dernier ...]      (1 à 8, 1 à 16)
    SORTIE=dossier                   y met aussi un fichier .wav par son
    REGLER=1                         récrit « vol » dans tools/banques.py (banques 2 à 6), si l'écart dépasse 1 dB
"""
import os
import re
import sys
import time
import wave
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ay_render as R  # noqa: E402
import banc  # noqa: E402
import banques as B  # noqa: E402
import courbes as K  # noqa: E402
import sons as S  # noqa: E402

MS = 1000
CIBLE = -12.2                 # dB : là où sont les sons d'origine, en moyenne


def phrase(k):
    """(note, force, durée, silence) en ms, selon la banque et la lenteur du son."""
    s = dict(S.DEFAUT, **B.tous()[k])
    if k // 16 == 1 or k in (0, 1, 2, 3, 6):
        return [(36, 110, 450, 120), (48, 80, 300, 80), (43, 110, 550, 150)]
    if s["amp"][0] >= 100:
        d = min(1700, 700 + 1.2 * s["amp"][0])
        return [(60, 110, d, 250), (67, 80, d * .7, 250)]
    return [(60, 110, 450, 120), (67, 80, 300, 100), (72, 110, 600, 200)]


def oreille(x, fe):
    f, X = np.fft.rfftfreq(len(x), 1 / fe), np.fft.rfft(x)
    return np.fft.irfft(X / np.sqrt(1 + (60 / np.maximum(f, 1)) ** 4) * (1 + .58 * (f**2 / (f**2 + 1500**2))), len(x))


def un(k):
    s, b = B.tous()[k], banc.Banc(controler=True)
    b.jouer(5 * MS)
    b.pm.reglage(b.c.t, 2, k)
    b.jouer(15 * MS)
    t0, marques = b.c.t, []
    for n, v, d, r in phrase(k):
        t = b.c.t
        marques.append((t, t + d * MS))
        b.pm.note(t, n, v)
        b.jouer(t + d * MS)
        b.pm.relache(b.c.t)
        b.jouer(b.c.t + r * MS)
    e = [(0, r, v) for r, v in banc.PUCE] + [(t, r, v) for t, r, v in b.puce] + [(t, 9, v) for t, _, v in b.points]
    x = R.render(e, b.c.t - t0, t0)
    if os.environ.get("SORTIE"):
        with wave.open("%s/%03d-%s.wav" % (os.environ["SORTIE"], k + 1, s["nom"].replace(" ", "-")), "wb") as f:
            f.setnchannels(1), f.setsampwidth(2), f.setframerate(R.RATE)
            f.writeframes((np.clip(x * .8, -1, 1) * 32767).astype("<i2").tobytes())
    y, m, fen = oreille(x, R.RATE), [], 2205
    for a, z in marques:
        i, j = [int((q - t0) / 1e6 * R.RATE) for q in (a, z)]
        m.append(20 * np.log10(max(np.sqrt(np.mean(y[p:p + fen] ** 2)) for p in range(i, j - fen, fen // 2)) + 1e-9))
    pts = np.array([v for _, _, v in b.points if not v & 16])
    X = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    f = np.fft.rfftfreq(len(x), 1 / R.RATE)
    return dict(k=k, nom=s["nom"], niveaux=m, butees=np.mean((pts == 0) | (pts == 15)) if len(pts) else 0, centre=(X * f).sum() / X.sum(),
                crete=np.abs(x).max(), ligne=np.mean([r.t2 - r.t for r in b.ondes]) / 1000, erreurs=b.erreurs[:3])


def regler(nom, vol):
    """vol=... juste avant amp=(...), dans la définition de ce son."""
    chemin = os.path.join(HERE, "banques.py")
    with open(chemin, encoding="utf-8") as f:
        s = f.read()
    a = s.index('    son("%s"' % nom)
    z = s.index("amp=(", a)
    bloc = re.sub(r"vol=[\d.]+, ", "", s[a:z])
    with open(chemin, "w", encoding="utf-8", newline="\n") as f:
        f.write(s[:a] + bloc + ("vol=%g, " % vol if vol else "") + s[z:])


def numeros(args):
    r = []
    for a in args or ["1", "2", "3", "4", "5", "6"]:
        if "." in a:
            b, i = a.split(".")
            r.append(16 * (int(b) - 1) + int(i) - 1)
        elif "-" in a:
            r += range(int(a.split("-")[0]) - 1, int(a.split("-")[1]))
        else:
            r += range(16 * (int(a) - 1), 16 * int(a))
    return r


if __name__ == "__main__":
    ks, debut = numeros(sys.argv[1:]), time.time()
    if os.environ.get("SORTIE"):
        os.makedirs(os.environ["SORTIE"], exist_ok=True)
    print(" son              niveau de chaque note      moyen   vol  à mettre   butées  centre du spectre  crête  ligne")
    faux = 0
    with Pool(min(12, len(ks))) as p:
        for r in p.imap(un, ks, chunksize=1):
            moyen, vol = float(np.mean(r["niveaux"])), dict(S.DEFAUT, **B.tous()[r["k"]])["vol"]
            voulu = max(0, round((vol + moyen - CIBLE) / K.PAS_DB) * K.PAS_DB)
            faux += bool(r["erreurs"])
            if os.environ.get("REGLER") and abs(voulu - vol) >= 1 and 16 <= r["k"] < 96:
                regler(r["nom"], voulu)
            print("%d.%-2d %-11s %-24s %6.1f %5.2f %7.2f %s %5.0f %% %9.0f Hz %10.2f %5.1f ms  %s" % (
                r["k"] // 16 + 1, r["k"] % 16 + 1, r["nom"], " ".join("%6.1f" % v for v in r["niveaux"]), moyen, vol, voulu,
                "  " if abs(voulu - vol) < 1 else "->", 100 * r["butees"], r["centre"], r["crete"], r["ligne"], r["erreurs"] or ""), flush=True)
    print("%d sons en %.0f s, %d avec une onde fausse" % (len(ks), time.time() - debut, faux))
    sys.exit(bool(faux))
