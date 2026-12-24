"""test_tranches.py : le découpage en tranches ne change ni le calcul ni le son.

Des programmes de contrôle tirés au hasard (blocs, boucles, sorties anticipées,
sous-programmes, écritures dans la puce, lignes du clavier) tournent dans le CPC simulé :
    - ils donnent le même résultat que sans noyaux, exécutés tout simplement ;
    - la puce reçoit un point toutes les 64 µs, en avance sur rien, et l'onde
      avance dans toutes les tranches (pleine cadence) ou les paires (mi-cadence).

    RASM=... python tools/test_tranches.py [nombre de programmes [premier]]
"""
import os
import random
import subprocess
import sys
import tempfile
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cpcsim  # noqa: E402
import tranches as T  # noqa: E402

CONDS = ["z", "nz", "c", "nc", "p", "m"]


def bloc(rng, prof=0, court=False, appels=True):
    """Du code de contrôle au hasard ; n'écrit que dans A à L et en #3000-#30FF."""
    L = []
    for _ in range(rng.randrange(1, 4) if court else rng.randrange(2, 9)):
        r = rng.random()
        if r < 0.45 or court:
            L.append(rng.choice(["add a,b", "xor c", "ld b,a", "ld c,a", "inc a", "sub c", "rrca", "ld h,#30 : ld l,a : ld (hl),b",
                                 "ld de,#1234 : add hl,de", "ld (#3010),a", "ld a,(#3011) : add a,c", "ld e,a : ld d,e", "adc a,e",
                                 "ld (#3020),hl", "cp b", "ld h,#30 : ld l,7 : ld d,(hl)", "sla b", "srl a : rl c"]))
        elif r < 0.60:
            L += [".court " + rng.choice(CONDS)] + bloc(rng, 9, True) + ([".sinon"] + bloc(rng, 9, True) if rng.random() < .5 else []) + [".fin"]
        elif r < 0.66:
            L.append(rng.choice([".min ", ".max "]) + rng.choice("bcde"))
        elif r < 0.70 and prof < 3 and appels:         # sortie anticipée
            L += [".si " + rng.choice(CONDS)] + bloc(rng, prof + 1) + [".saut fini", ".fin"]
        elif r < 0.80 and prof < 3:
            L += [".si " + rng.choice(CONDS)] + bloc(rng, prof + 1) + ([".sinon"] + bloc(rng, prof + 1) if rng.random() < .5 else []) + [".fin"]
        elif r < 0.85 and prof < 2:
            v = "#30F%d" % prof
            L += ["push af : ld a,%d : ld (%s),a : pop af" % (rng.randrange(1, 4), v), ".boucle"] + bloc(rng, 9) \
                + ["push hl : ld hl,%s : dec (hl) : pop hl" % v, ".jusqua z"]
        elif r < 0.90:
            L += ["ld c,%d : ld d,a" % rng.choice((0, 1, 8)), ".appel m_ay", "ld a,c : ld b,c : ld e,c : or a"]
        elif r < 0.94:
            L += ["ld e,#%02X" % (0x40 + rng.randrange(9)), ".appel m_touches", "ld b,a : ld c,a : ld d,a : ld e,a : ld h,#30 : ld l,a : cp 7"]
        elif r < 0.97 and appels:
            L.append(".appel m_s")
    return L


def simple(texte, p):
    """Le même programme sans noyaux ni durées : du Z80 ordinaire.  p : préfixe des étiquettes."""
    out, n = [], [0]

    def visite(a):
        for x in a:
            if isinstance(x, list):
                n[0] += 1
                k = "%s%d" % (p, n[0])
                if x[0] == ".boucle":
                    out.append("tour_%s:" % k)
                    visite(x[2])
                    out.append(" jp %s,tour_%s" % (T.INVERSE[x[1][0]], k))
                    continue
                out.append(" jp %s,sinon_%s" % (T.INVERSE[x[1][0]], k))
                visite(x[2])
                out.extend([" jp fin_%s" % k, "sinon_%s:" % k])
                visite(x[3] or [])
                out.append("fin_%s:" % k)
                continue
            m, *args = x.split()
            if m in (".min", ".max"):
                n[0] += 1
                k = "%s%d" % (p, n[0])
                out.extend([" cp " + args[0], " jr %s,fin_%s" % ("c" if m == ".min" else "nc", k), " ld a," + args[0], "fin_%s:" % k])
            elif m == ".appel":
                out.append(" call " + args[0])
            elif m == ".saut":
                out.append(" jp " + args[0])
            else:
                out.extend(" " + y for _, y in T._parties(x))
    visite(T.lire(texte))
    return out


def assembler(src, d, nom):
    with open(os.path.join(d, nom + ".asm"), "w") as f:
        f.write("\n".join(src) + "\n")
    r = subprocess.run([T.RASM, nom + ".asm", "-o", nom, "-s", "-sq"], cwd=d, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-3000:]
    with open(os.path.join(d, nom + ".bin"), "rb") as f:
        return f.read(), cpcsim.read_symbols(os.path.join(d, nom + ".sym"))


TOUCHE = 47                                            # ESPACE enfoncée


def essai(graine):
    rng = random.Random(graine)
    texte, ssp = "\n".join(bloc(rng)), "\n".join(bloc(rng, 9, appels=False))
    c = T.Tranches()
    c.appels = bool(graine & 1)                        # noyaux impairs : appelés, ou sur place
    c.poser_sous_puce()
    c.points["fini"] = (40, None)
    c.sous("m_s", 40, ssp)
    c.t = 0
    c.point("depart")
    c.tranche(["ld bc,#2A3B", "ld de,#0102", "ld hl,#3005"])
    c.noyau()                                          # (un noyau simple perd A et F)
    c.controle("ld a,17 : or a\n" + texte + "\n.vers 40")
    c.etiquette("fini")
    c.l += ["        ds 200"]
    rst = []
    for l in T.noyau_rst():
        for nom, i in T._parties(l):
            rst += ([nom + ":"] if nom else []) + [" " + i]
    src = ["org #8"] + rst + ["org #100", "debut:"] + c.l
    ref = ["org #100", "depart:", " ld a,17", " ld bc,#2A3B", " ld de,#0102", " ld hl,#3005", " or a"] + simple(texte, "p") \
        + ["fini: nop", " ds 8", "m_s:"] + simple(ssp, "s") + [" ret"] \
        + ["m_ay: ld b,#F6 : ld e,9 : ld a,#C0 : ret",
           "m_touches: ld h,#82 : ld l,#C0 : ld a,e : and 15 : cp 5 : ld a,#FF : ret nz : ld a,#7F : ret"]
    with tempfile.TemporaryDirectory() as d:
        b1, s1 = assembler(src, d, "a")
        b2, s2 = assembler(ref, d, "b")
    r = cpcsim.CPC(b2, s2, load=0x100)
    r.m.sp, r.m.pc = 0x7F00, s2["DEPART"]
    r.run_until("FINI", 200000)
    attendu = (bytes(r.mem[0x3000:0x3100]), r.m.a, r.m.hl)
    duree = 0
    for demi in (0, 1):
        z = cpcsim.CPC(b1, s1, load=0x8)
        z.keys = {TOUCHE}
        z.strict = [(0, 0x3000)]
        for i in range(256):
            z.mem[0x9300 + i], z.mem[0x9400 + i] = (i + 1) & 255, (i * 7) & 15
        op = 0x7E if demi else 0x6E
        for e in c.retenues + ["m_impair"]:
            z.mem[s1[e.upper()]] = op
        m = z.m
        m.sp, m.pc = 0x7F00, s1["DEPART"]
        m.alt_hl, m.alt_bc, z.ay_sel = 0x9300, 0xF680, 9
        points = []

        def vu(t, reg, val):
            if m.h == 0x93 and reg == 9:               # (l'autre jeu de registres est en place)
                points.append((t + 4, m.l, val))       # (t = le début de l'instruction out)
        z.on_ay = vu
        z.run_until("FINI", 200000)
        # le calcul
        obtenu = (bytes(z.mem[0x3000:0x3100]), m.a, m.hl)
        assert obtenu == attendu, "graine %d : %r au lieu de %r\n%s" % (graine, obtenu[1:], attendu[1:], texte)
        # le son
        n0 = 0
        for n, (t, i, v) in enumerate(points):
            retard = t - T.ENVOI - 64 * n
            assert retard in (0, T.RETARD_AY, T.RETARD_TOUCHES), "graine %d : point %d en retard de %d" % (graine, n, retard)
            n0 += not (demi and n % 2)
            assert i == n0 & 255 and v == (i * 7) & 15, (graine, n, i, n0)
        assert len(points) == (z.t - T.ENVOI) // 64 + 1, (len(points), z.t)
        duree = z.t
    return duree, len(c.l)


if __name__ == "__main__":
    N, debut = (list(map(int, sys.argv[1:3])) + [300, 0][len(sys.argv[1:3]):])
    with Pool() as p:
        R = p.map(essai, range(debut, debut + N), chunksize=4)
    print("OK    %d programmes au hasard, %.1f s de son, à pleine et à mi-cadence : mêmes calculs, un point toutes les 64 µs"
          % (N, 2 * sum(t for t, _ in R) / 1e6))
