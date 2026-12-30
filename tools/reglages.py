"""reglages.py : les réglages que l'éditeur montre et modifie.

Un réglage = sa place dans le son (tools/sons.py), ses limites, et la façon de
l'écrire en 5 lettres :

    N   un nombre de 0 à 99                S   un nombre signé : -63 à +63
    B   une baisse de volume : pas de 0,75 dB, écrite en dB
    P   une phase : 256 par tour, écrite de 0 à 63
    T   une durée                          H   une fréquence
    E   un mot parmi plusieurs
    F   la famille d'images d'un oscillateur            I   l'image, dans cette famille
    M   le nom     L   la place dans la banque de l'utilisateur     O   ce qui s'y trouve
    K   une action
Les durées et les fréquences sont des vitesses (tools/courbes.py) : 8 par octave.
L'éditeur avance de 2 en 2 ; 0 veut dire « rien » quand c'est permis.

    python tools/reglages.py       montre les pages et les valeurs d'un son
"""
import sons as S
import textes as X

FORMATS = "NSBPTHEFIMLOK"
SANS = 128                                    # « rien » est permis (T et H)
T_MIN, T_MAX = 32, 144                        # de 16 s à 1 ms
H_MAX = 104                                   # 31 Hz

# Les familles d'images : (banque, première, dernière, octaves au-dessus de la note)
FAMILLES = [(4, 0, 31, 0), (4, 32, 63, 0), (6, 0, 31, 0), (6, 32, 39, 0), (6, 40, 47, 0), (6, 48, 48, 2), (6, 49, 49, 2), (6, 50, 50, 1),
            (6, 51, 51, 1), (6, 52, 55, 1), (6, 56, 63, 1)]
# Les motifs des accords : quatre pas, en demi-tons
MOTIFS = [(0, 0, 0, 0), (0, 12, 0, 12), (0, 12, 24, 12), (0, 7, 12, 7), (0, 3, 7, 12), (0, 4, 7, 12), (0, 12, 0, -12), (0, 1, 0, 1)]
assert len(FAMILLES) == len(X.FAMILLES) and len(MOTIFS) == len(X.MOTIFS)

MOTS = dict(non_oui=[X.NON, X.OUI], octave=X.OCTAVES, sous=X.SOUS_OCTAVES, forme=X.FORMES, type=X.TYPES, lfo=X.LFO, gain=X.GAINS, motif=X.MOTIFS,
            famille=X.FAMILLES, souffle=X.SOUFFLES)
RANG_MOTS, _n = {}, 0
for _k, _v in MOTS.items():
    RANG_MOTS[_k] = _n
    _n += len(_v)

# Les sommes de trois modulations ne doivent pas dépasser 63 : (premier champ de chaque trio)
TRIOS = {"plfo": 1, "penv": 1, "pmol": 1, "cenv": 2, "clfo": 2, "cmol": 2}


def mots(quoi, champ=None):
    return dict(f="E", champ=champ, mini=0, maxi=len(MOTS[quoi]) - 1, arg=RANG_MOTS[quoi])


REGLAGES = dict(
    onde_a=dict(f="F", champ="apage", mini=0, maxi=len(FAMILLES) - 1, arg=0), image_a=dict(f="I", champ="abase", mini=0, maxi=31, arg=0),
    onde_b=dict(f="F", champ="bpage", mini=0, maxi=len(FAMILLES) - 1, arg=3), image_b=dict(f="I", champ="bbase", mini=0, maxi=31, arg=3),
    bsuit=mots("non_oui"), boct=mots("octave"), derive=dict(f="H", mini=32, maxi=86, arg=SANS), phase=dict(f="P", mini=0, maxi=0, arg=0),
    phlfo=dict(f="S", mini=-63, maxi=63, arg=0), forme=mots("forme"),
    plfo=dict(f="S", mini=-63, maxi=63), penv=dict(f="S", mini=-63, maxi=63), pmol=dict(f="S", mini=-63, maxi=63),
    psuivi=dict(f="S", mini=-32, maxi=32, arg=0),
    type=mots("type"), coupe=dict(f="N", mini=0, maxi=54), q=dict(f="N", mini=0, maxi=14), cenv=dict(f="S", mini=-63, maxi=63),
    clfo=dict(f="S", mini=-63, maxi=63), cmol=dict(f="S", mini=-63, maxi=63), cvel=dict(f="S", mini=-40, maxi=40), csuivi=dict(f="N", mini=0, maxi=27),
    att=dict(f="T"), dec=dict(f="T"), sus=dict(f="B", mini=0, maxi=63), rel=dict(f="T"),
    att2=dict(f="T"), dec2=dict(f="T"), sus2=dict(f="N", mini=0, maxi=63), rel2=dict(f="T"),
    lfov=dict(f="H", mini=32, maxi=H_MAX, arg=0), lfof=mots("lfo"), lforet=mots("non_oui"), fondu=dict(f="T"), vib=dict(f="N", mini=0, maxi=63),
    vibmol=dict(f="N", mini=0, maxi=63), trem=dict(f="N", mini=0, maxi=16), transp=dict(f="S", mini=-24, maxi=24),
    gliss=dict(f="T", mini=32, maxi=88, arg=SANS | 56), legato=mots("non_oui"),
    vol=dict(f="B", mini=0, maxi=40), vamp=dict(f="N", mini=0, maxi=63), gain=mots("gain"), sub=dict(f="N", mini=0, maxi=15), suboct=mots("sous"),
    bruit=dict(f="N", mini=0, maxi=15), brp=dict(f="N", mini=0, maxi=31), brd=dict(f="T", arg=SANS),
    # les accords : d'autres réglages, aux mêmes places
    motif=mots("motif", "abase"), motifv=dict(f="H", champ="amax", mini=32, maxi=H_MAX, arg=0), saut=dict(f="S", champ="bbase", mini=-24, maxi=24),
    sautv=dict(f="T", champ="bmax"), desac=dict(f="N", champ="phase", mini=0, maxi=15), souffle=mots("souffle", "bruit"),
    # la page du son
    nom=dict(f="M"), place=dict(f="L", mini=0, maxi=15), contenu=dict(f="O"), enregistrer=dict(f="K", arg=0), retablir=dict(f="K", arg=1))
for _k, _r in REGLAGES.items():
    if _r["f"] in "MLOK":
        _r["champ"] = "banque"
    elif not _r.get("champ"):
        _r["champ"] = _k
    if _r["f"] == "T":
        _r.setdefault("mini", T_MIN), _r.setdefault("maxi", T_MAX)
    _r.setdefault("mini", 0), _r.setdefault("maxi", 0)
    if _k in TRIOS:
        _r["arg"] = TRIOS[_k]
    _r.setdefault("arg", 0)
NOMS = list(REGLAGES)

SON = ["nom", "place", "contenu", "enregistrer", "retablir"]
PAGES_RICHE = [["onde_a", "image_a", "onde_b", "image_b", "bsuit", "boct", "derive", "phase", "phlfo", "forme"], ["plfo", "penv", "pmol", "psuivi"],
               ["type", "coupe", "q", "cenv", "clfo", "cmol", "cvel", "csuivi"], ["att", "dec", "sus", "rel", "att2", "dec2", "sus2", "rel2"],
               ["lfov", "lfof", "lforet", "fondu", "vib", "vibmol", "trem", "transp", "gliss", "legato"],
               ["vol", "vamp", "gain", "sub", "suboct", "bruit", "brp", "brd"], SON]
PAGES_ACCORDS = [["motif", "motifv", "saut", "sautv", "desac", "transp"], ["att", "dec", "sus", "rel"],
                 ["lfov", "lfof", "lforet", "fondu", "vib", "vibmol", "trem"], ["vol", "vamp", "souffle", "brp", "brd"], SON]
assert len(PAGES_RICHE) == len(X.PAGES_RICHE) and len(PAGES_ACCORDS) == len(X.PAGES_ACCORDS)
PAGES = PAGES_RICHE + PAGES_ACCORDS
assert len(NOMS) <= 64 and all(len(p) <= 13 for p in PAGES)

TEMPS = [X.duree(262144 / 2 ** ((T_MAX - 2 * i) / 8)) for i in range((T_MAX - T_MIN) // 2 + 1)]
HERTZ = [X.hertz(2 ** ((T_MIN + 2 * i) / 8) / 262.144) for i in range((H_MAX - T_MIN) // 2 + 1)]


def signe(b):
    return b - 256 if b > 127 else b


def famille(banque, page):
    """La famille d'une image (sa page entre #40 et #7F)."""
    return max(i for i, (b, a, _, _) in enumerate(FAMILLES) if b == banque & 7 and a <= page - 0x40)


def ecrire(nom, bloc, autre=None):
    """Les 5 lettres d'un réglage, d'après les octets du son."""
    r, s = REGLAGES[nom], dict(zip(S.CHAMPS, bloc))
    v, f = s[r["champ"]], r["f"]
    if f == "N":
        return "%5d" % v
    if f == "S":
        return "%5s" % ("%+d" % signe(v) if v else "0")
    if f == "B":
        return X.NON.ljust(5) if v == 63 else "%5d" % -((3 * v + 2) >> 2)
    if f == "P":
        return "%5d" % (v >> 2)
    if f in "TH" and not v:
        return "%5s" % X.RIEN
    if f == "T":
        return TEMPS[(T_MAX - v - (r["arg"] & 127)) >> 1].ljust(5)
    if f == "H":
        return HERTZ[(v - T_MIN) >> 1].ljust(5)
    if f == "E":
        return (X.MOTIFS if nom == "motif" else [m for l in MOTS.values() for m in l][r["arg"]:])[v].ljust(5)
    o = "a" if nom.endswith("_a") else "b"
    k = famille(s["banque"], s[o + "page"])
    if f == "F":
        return X.FAMILLES[k].ljust(5)
    if f == "I":
        return "%5d" % (s[o + "page"] - 0x40 - FAMILLES[k][1] + (s[o + "base"] >> 1))
    raise ValueError(f)


def modifier(nom, bloc, pas):
    """Les octets du son après une touche : pas = -1 ou 1, ou quatre fois plus si elle reste enfoncée."""
    r, s = REGLAGES[nom], dict(zip(S.CHAMPS, bloc))
    c, f, sens = r["champ"], r["f"], 1 if pas > 0 else -1
    v, borne = s[c], lambda x: max(r["mini"], min(r["maxi"], x))                 # noqa: E731
    if f in "NESB":
        n = borne((signe(v) if r["mini"] < 0 else v) + (sens if f == "E" else -pas if f == "B" else pas)) & 255
        trio = {1: ("plfo", "penv", "pmol"), 2: ("cenv", "clfo", "cmol")}.get(r["arg"] if f == "S" else 0, ())
        if trio and sum(abs(signe(n if x == c else s[x])) for x in trio) > 63:
            n = v
        s[c] = n
    elif f == "P":
        s[c] = v + 4 * pas & 255
    elif f in "TH":
        rang = (-2 if not v else r["maxi"] - v if f == "T" else v - r["mini"]) + 2 * pas
        if rang < 0 and r["arg"] & SANS:
            s[c] = 0
        else:
            rang = max(0, min(r["maxi"] - r["mini"], rang))
            s[c] = r["maxi"] - rang if f == "T" else r["mini"] + rang
    elif f in "FI":
        o = "a" if nom.endswith("_a") else "b"
        k = famille(s["banque"], s[o + "page"])
        if f == "I":
            _, premiere, derniere, _ = FAMILLES[k]
            i = max(0, min(derniere - premiere, s[o + "page"] - 0x40 - premiere + (s[o + "base"] >> 1) + pas))
            s[o + "page"], s[o + "base"], s[o + "max"] = 0x40 + premiere, 2 * i, 2 * (derniere - premiere)
        else:
            avant, k = k, (k + sens) % len(FAMILLES)
            banque, premiere, derniere, octaves = FAMILLES[k]
            for x in "ab" if banque != s["banque"] & 7 else o:
                s[x + "page"], s[x + "base"], s[x + "max"] = 0x40 + premiere, 0, 2 * (derniere - premiere)
            s["banque"] = 0xC0 | banque
            if o == "a":                      # (la note reste à la même octave)
                s["transp"] = max(-24, min(24, signe(s["transp"]) + 12 * (FAMILLES[avant][3] - octaves))) & 255
    return bytes(s[x] for x in S.CHAMPS)


# --- les tables lues par le programme (tools/gen_fenetre.py) ----------------------------------------
def table_reglages():
    """12 octets chacun : nom (7 lettres), place dans le son, limites (+ 128, sauf T et H), format, argument."""
    r = b""
    for n in NOMS:
        d = REGLAGES[n]
        plus = 0 if d["f"] in "TH" else 128
        assert -plus <= d["mini"] <= d["maxi"] < 256 - plus
        r += X.coder(X.REGLAGES.get(n, ""), 7) + bytes([S.CHAMPS.index(d["champ"]), d["mini"] + plus, d["maxi"] + plus,
                                                        FORMATS.index(d["f"]), d["arg"]])
    return r


def table_pages():
    """16 octets par page : combien de réglages, lesquels."""
    return b"".join(bytes([len(p)] + [NOMS.index(n) for n in p]).ljust(16, b"\0") for p in PAGES)


def table_mots():
    return b"".join(X.coder(m, 5) for l in MOTS.values() for m in l)


def table_temps():
    return b"".join(X.coder(x, 5) for x in TEMPS)


def table_hertz():
    return b"".join(X.coder(x, 5) for x in HERTZ)


def table_familles():
    """4 octets : banque, première image (page), dernière position (x 2), ses demi-tons de trop."""
    return b"".join(bytes([0xC0 | b, 0x40 + a, 2 * (z - a), 12 * o]) for b, a, z, o in FAMILLES)


if __name__ == "__main__":
    for titre, pages in (("riche", PAGES_RICHE), ("accords", PAGES_ACCORDS)):
        for i, p in enumerate(pages):
            print("%-8s f%d  %s" % (titre, i + 1, "  ".join(p)))
    b = S.bloc(S.SONS[0])
    for p in PAGES_RICHE[:-1]:
        for n in p:
            print("  %-7s %s" % (X.REGLAGES[n], ecrire(n, b)))
