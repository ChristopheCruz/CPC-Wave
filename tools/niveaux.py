"""niveaux.py : fait jouer chaque son par le vrai moteur, dans le CPC simulé, et le mesure.

Pour chaque son : le niveau de ses notes tel que l'oreille l'entend à peu près
(filtre K, le plus fort 50 ms de chaque note), la part des points aux butées de la
puce, le centre du spectre, et ce qu'il faudrait changer à « vol » pour rejoindre
les autres.  Chaque onde calculée est comparée au modèle, comme dans test_moteur.py.
Un son à accords (banque 7) joue un accord, une note seule, un autre accord ; seuls
les accords comptent : trois voix sonnent plus fort qu'une.

    RASM=... python tools/niveaux.py [banque | banque.son | premier-dernier ...]      (1 à 8, 1 à 16)
    SORTIE=dossier                   y met aussi un fichier .wav par son
    REGLER=1                         récrit « vol » dans tools/banques.py (banques 2 à 7), si l'écart dépasse 1 dB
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
import test_accords  # noqa: E402

MS = 1000
CIBLE = -13.4                 # dB : là où sont les sons d'origine, en moyenne
CIBLE_ACCORDS = CIBLE + 3


def phrase(k):
    """(notes, force, durée, silence) en ms, selon la banque et la lenteur du son."""
    s = dict(S.DEFAUT, **B.tous()[k])
    if s.get("accords"):
        d = 500 + 1.6 * s["amp"][0]
        return [((60, 64, 67), 110, d, 250), (72, 100, d * .7, 200), ((57, 60, 65), 90, d, 350)]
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
    poly = bool(s.get("accords"))
    if poly:
        test_accords.Suivi(b)
        b.pm.reglage(0, 8, 3)
    b.jouer(5 * MS)
    b.pm.reglage(b.c.t, 2, k)
    b.jouer(b.c.t + (40 if poly else 10) * MS)
    t0, marques = b.c.t, []
    for notes, v, d, r in phrase(k):
        t = b.c.t
        if not poly or not isinstance(notes, int):
            marques.append((t, t + d * MS))
        notes = [notes] if isinstance(notes, int) else notes
        for n in notes:
            b.pm.note(t, n, v)
        b.jouer(t + d * MS)
        for n in notes:
            b.pm.relache(b.c.t, n if poly else None)
        b.jouer(b.c.t + r * MS)
    if poly:
        b.erreurs += b.suivi.fautes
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
                crete=np.abs(x).max(), ligne=np.mean([r.t2 - r.t for r in b.ondes]) / 1000 if b.ondes else 0, erreurs=b.erreurs[:3])


LISTES = "", "BASSES", "SOLOS", "NAPPES", "CLAVIERS", "VOIX_FX", "ACCORDS"            # (la première est dans tools/sons.py)


def regler(liste, nom, vol):
    """vol=... juste avant amp=(...), ou à la fin, dans la définition de ce son."""
    chemin = os.path.join(HERE, "banques.py")
    with open(chemin, encoding="utf-8") as f:
        s = f.read()
    a = s.index('    son("%s"' % nom, s.index("\n%s = [" % liste))
    z = min(x for x in (s.find("\n    son(", a), s.find("\n]", a)) if x > 0)
    bloc = re.sub(r"\bvol=[\d.]+, *", "", re.sub(r", vol=[\d.]+", "", s[a:z]))      # (il peut commencer une ligne)
    if vol:
        i = bloc.find("amp=(")
        bloc = bloc[:i] + "vol=%g, " % vol + bloc[i:] if i > 0 else re.sub(r"\)([^)]*)$", r", vol=%g)\1" % vol, bloc)
    with open(chemin, "w", encoding="utf-8", newline="\n") as f:
        f.write(s[:a] + bloc + s[z:])


def numeros(args):
    r = []
    for a in args or ["1", "2", "3", "4", "5", "6", "7"]:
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
            voulu = max(0, round((vol + moyen - (CIBLE_ACCORDS if r["k"] // 16 == 6 else CIBLE)) / K.PAS_DB) * K.PAS_DB)
            faux += bool(r["erreurs"])
            if os.environ.get("REGLER") and abs(voulu - vol) >= 1 and 16 <= r["k"] < 112:
                regler(LISTES[r["k"] // 16], r["nom"], voulu)
            print("%d.%-2d %-11s %-24s %6.1f %5.2f %7.2f %s %5.0f %% %9.0f Hz %10.2f %5.1f ms  %s" % (
                r["k"] // 16 + 1, r["k"] % 16 + 1, r["nom"], " ".join("%6.1f" % v for v in r["niveaux"]), moyen, vol, voulu,
                "  " if abs(voulu - vol) < 1 else "->", 100 * r["butees"], r["centre"], r["crete"], r["ligne"], r["erreurs"] or ""), flush=True)
    print("%d sons en %.0f s, %d avec une onde fausse" % (len(ks), time.time() - debut, faux))
    sys.exit(bool(faux))
