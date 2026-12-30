"""reglages.py : les réglages que l'éditeur montre et modifie.

Un réglage = sa place dans le son (tools/sons.py), ses limites, et la façon de
l'écrire en 7 lettres :

    N   un nombre de 0 à 99                S   un nombre signé : -63 à +63
    B   une baisse de volume : pas de 0,75 dB, écrite en dB
    P   une phase : 256 par tour, écrite de 0 à 63
    T   une durée                          H   une fréquence
    E   un mot parmi plusieurs
    F   la famille d'images d'un oscillateur            I   l'image, dans cette famille
Les durées et les fréquences sont des vitesses (tools/courbes.py) : 8 par octave.
L'éditeur avance de 2 en 2 ; 0 veut dire « rien » quand c'est permis.

Une page = 18 rangées : des titres (« § »), des réglages, des rangées vides.

    python tools/reglages.py       montre les pages et les valeurs d'un son
"""
import sons as S
import textes as X

FORMATS = "NSBPTHEFI"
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
    sautv=dict(f="T", champ="bmax"), desac=dict(f="N", champ="phase", mini=0, maxi=15), souffle=mots("souffle", "bruit"))
for _k, _r in REGLAGES.items():
    _r.setdefault("champ", None)
    _r["champ"] = _r["champ"] or _k
    if _r["f"] == "T":
        _r.setdefault("mini", T_MIN), _r.setdefault("maxi", T_MAX)
    _r.setdefault("mini", 0), _r.setdefault("maxi", 0)
    if _k in TRIOS:
        _r["arg"] = TRIOS[_k]
    _r.setdefault("arg", 0)
NOMS = list(REGLAGES)

# Les pages : « § » un titre (textes.SECTIONS), None une rangée vide
RANGEES = 18                                  # de la rangée 3 à la rangée 20
PAGES_RICHE = [
    ["§onde_a", "onde_a", "image_a", "§onde_b", "onde_b", "image_b", "bsuit", "boct", "derive", "phase", "phlfo",
     "§mouvement", "plfo", "penv", "pmol", "psuivi", None, "forme"],
    ["§filtre", "type", "coupe", "q", "cenv", "clfo", "cmol", "cvel", "csuivi", None, "§env2", "att2", "dec2", "sus2", "rel2"],
    ["§env", "att", "dec", "sus", "rel", "§niveau", "vol", "vamp", "gain", "§sub", "sub", "suboct", "§bruit", "bruit", "brp", "brd"],
    ["§lfo", "lfov", "lfof", "lforet", "fondu", None, "§vibrato", "vib", "vibmol", None, "§tremolo", "trem", None, "§note", "transp", "gliss", "legato"]]
PAGES_ACCORDS = [
    ["§motif", "motif", "motifv", None, "§saut", "saut", "sautv", None, "§note", "desac", "transp"],
    ["§bruit", "souffle", "brp", "brd"],
    ["§env", "att", "dec", "sus", "rel", None, "§niveau", "vol", "vamp"],
    ["§lfo", "lfov", "lfof", "lforet", "fondu", None, "§vibrato", "vib", "vibmol", None, "§tremolo", "trem"]]
PAGES = PAGES_RICHE + PAGES_ACCORDS
SECTIONS = list(X.SECTIONS)
assert len(NOMS) < 128 and all(len(p) <= RANGEES and p[0][0] == "§" for p in PAGES)
assert sorted(set(NOMS)) == sorted({n for p in PAGES for n in p if n and n[0] != "§"})

TEMPS = [X.duree(262144 / 2 ** ((T_MAX - 2 * i) / 8)) for i in range((T_MAX - T_MIN) // 2 + 1)]
HERTZ = [X.hertz(2 ** ((T_MIN + 2 * i) / 8) / 262.144) for i in range((H_MAX - T_MIN) // 2 + 1)]
SECONDES = [u for _, u in TEMPS].index("S")   # à partir de cette ligne de la table : des secondes
assert all(u == ("S" if i >= SECONDES else "MS") for i, (_, u) in enumerate(TEMPS))


def reglages(page):
    """Les réglages d'une page, sans les titres : (rangée, nom)."""
    return [(i, n) for i, n in enumerate(page) if n and n[0] != "§"]


def signe(b):
    return b - 256 if b > 127 else b


def famille(banque, page):
    """La famille d'une image (sa page entre #40 et #7F)."""
    return max(i for i, (b, a, _, _) in enumerate(FAMILLES) if b == banque & 7 and a <= page - 0x40)


def ecrire(nom, bloc):
    """La valeur d'un réglage, d'après les octets du son : 7 lettres, calées à droite."""
    r, s = REGLAGES[nom], dict(zip(S.CHAMPS, bloc))
    v, f = s[r["champ"]], r["f"]
    if f == "N":
        x = "%d" % v
    elif f == "S":
        x = "%+d" % signe(v) if v else "0"
    elif f == "B":
        x = X.NON if v == 63 else "%d DB" % -((3 * v + 2) >> 2)
    elif f == "P":
        x = "%d" % (v >> 2)
    elif f in "TH" and not v:
        x = X.RIEN
    elif f == "T":
        x = "%s %s" % TEMPS[(T_MAX - v - (r["arg"] & 127)) >> 1]
    elif f == "H":
        x = HERTZ[(v - T_MIN) >> 1] + " HZ"
    elif f == "E":
        x = (X.MOTIFS if nom == "motif" else [m for l in MOTS.values() for m in l][r["arg"]:])[v]
    else:
        o = "a" if nom.endswith("_a") else "b"
        k = famille(s["banque"], s[o + "page"])
        x = X.FAMILLES[k] if f == "F" else "%d" % (s[o + "page"] - 0x40 - FAMILLES[k][1] + (s[o + "base"] >> 1))
    assert len(x) <= X.LARGE_VALEUR
    return x.rjust(X.LARGE_VALEUR)


def modifier(nom, bloc, pas):
    """Les octets du son après une touche : pas = -1 ou 1, quatre fois plus si elle reste enfoncée, dix fois plus avec SHIFT."""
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
def mots_pour_noms():
    """Les noms de réglages et les titres, sans doublon."""
    return list(dict.fromkeys([X.REGLAGES[n] for n in NOMS] + [X.SECTIONS[n] for n in SECTIONS]))


def table_noms():
    """Chaque nom : sa longueur, ses lettres.  -> (octets, {nom : sa place})"""
    d, ou = b"", {}
    for m in mots_pour_noms():
        ou[m] = len(d)
        d += bytes([len(m)]) + X.coder(m)
    return d + bytes(X.LARGE_NOM - 1), ou     # (le programme en copie toujours 14 : ce qui suit doit exister)


def table_reglages(adresse):
    """7 octets chacun : où est son nom, sa place dans le son, limites (+ 128, sauf T et H), format, argument."""
    ou, r = table_noms()[1], b""
    for n in NOMS:
        d = REGLAGES[n]
        plus = 0 if d["f"] in "TH" else 128
        assert -plus <= d["mini"] <= d["maxi"] < 256 - plus
        r += (adresse + ou[X.REGLAGES[n]]).to_bytes(2, "little") + bytes([S.CHAMPS.index(d["champ"]), d["mini"] + plus, d["maxi"] + plus,
                                                                          FORMATS.index(d["f"]), d["arg"]])
    return r


def table_sections(adresse):
    ou = table_noms()[1]
    return b"".join((adresse + ou[X.SECTIONS[n]]).to_bytes(2, "little") for n in SECTIONS)


def table_pages():
    """18 octets par page : 0 rien, 1 + un réglage, 128 + un titre."""
    code = lambda n: 0 if not n else 128 + SECTIONS.index(n[1:]) if n[0] == "§" else 1 + NOMS.index(n)       # noqa: E731
    return b"".join(bytes(code(n) for n in p).ljust(RANGEES, b"\0") for p in PAGES)


def table_mots():
    return b"".join(X.coder(m.rjust(X.LARGE_VALEUR)) for l in MOTS.values() for m in l)


def quatre(texte):
    """Quatre lettres en deux octets : 0 à 9, 10 pour la virgule, 15 pour un espace."""
    n = [15 if c == " " else 10 if c in ",." else int(c) for c in texte.rjust(4)]
    return bytes([n[0] << 4 | n[1], n[2] << 4 | n[3]])


CHIFFRES = bytes([X.CODE[c] for c in "0123456789"] + [X.CODE[X.decimal(".")]] + [0] * 5)       # ce que dessine chacun de ces nombres


def table_temps():
    return b"".join(quatre(x) for x, _ in TEMPS)


def table_hertz():
    return b"".join(quatre(x) for x in HERTZ)


def table_familles():
    """4 octets : banque, première image (page), dernière position (x 2), ses demi-tons de trop."""
    return b"".join(bytes([0xC0 | b, 0x40 + a, 2 * (z - a), 12 * o]) for b, a, z, o in FAMILLES)


if __name__ == "__main__":
    b = S.bloc(S.SONS[0])
    for titre, pages in ((X.ONGLETS[0], PAGES_RICHE), (X.ONGLETS[1], PAGES_ACCORDS)):
        for i, p in enumerate(pages):
            print("f%d %s" % (i + 2, titre[i + 1]))
            for n in p:
                print("    " + ("" if not n else X.SECTIONS[n[1:]] if n[0] == "§" else "%-15s%s" % (X.REGLAGES[n], ecrire(n, b) if pages is PAGES_RICHE else "")))
