"""test_docs.py : la documentation est complète et à jour (rien à installer, sauf numpy).

    python tools/test_docs.py            les liens, les images, les pages de référence, les trois langues
    python tools/test_docs.py --web      vérifie aussi les adresses extérieures
"""
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import gen_release as R  # noqa: E402

LANGUES = "en", "fr", "es"
PAGES = {"README": "", "guide": "docs", "sounds": "docs", "settings": "docs"}
AUTRES = ["docs/moteur.md", "docs/liaison.md", "docs/essai.md", "docs/essai-1/README.md", "docs/release-notes.md"]
LIEN = re.compile(r"!?\[[^\[\]]*(?:!\[[^\]]*\]\([^)]*\))?[^\[\]]*\]\(([^)\s]+)\)")
IMAGE = re.compile(r'<img src="([^"]+)" width="\d+%" alt="[^"]+">')


def chemin(page, langue):
    return os.path.join(PAGES[page], page + (".md" if langue == "en" else ".%s.md" % langue))


TOUTES = [chemin(p, l) for p in PAGES for l in LANGUES] + AUTRES


def lire(f):
    with open(os.path.join(ROOT, f), encoding="utf-8") as h:
        return h.read()


def ancres(texte):
    """Les ancres que GitHub donne aux titres, et celles écrites à la main."""
    r = set(re.findall(r'<a id="([^"]+)"></a>', texte))
    for titre in re.findall(r"^#+ (.+)$", re.sub(r"^```.*?^```", "", texte, flags=re.M | re.S), flags=re.M):
        titre = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", titre).lower()
        r.add("".join("-" if c == " " else c for c in titre if c.isalnum() or c in " -_"))
    return r


def liens():
    n, images, web = 0, set(), set()
    for f in TOUTES:
        texte = lire(f)
        for cible in LIEN.findall(texte) + IMAGE.findall(texte):
            n += 1
            if cible.startswith("http"):
                web.add(cible)
                continue
            fichier, _, ancre = cible.partition("#")
            vers = os.path.normpath(os.path.join(os.path.dirname(f), fichier)) if fichier else f
            assert os.path.exists(os.path.join(ROOT, vers)), "%s -> %s : absent" % (f, cible)
            if ancre:
                assert ancre in ancres(lire(vers)), "%s -> %s : pas de telle partie" % (f, cible)
            if vers.endswith(".png"):
                images.add(vers.replace(os.sep, "/"))
    suivis = subprocess.run(["git", "ls-files", "docs"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
    seules = {x for x in suivis if x.endswith(".png") and not x.startswith("docs/assets/")} - images      # assets/ : le site (test_site.py)
    assert not seules, "images dont personne ne se sert : %s" % sorted(seules)
    if "--web" in sys.argv:
        for u in sorted(web):
            r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20)
            assert r.status == 200, (u, r.status)
    return "%d liens, %d images ; %d adresses extérieures%s" % (n, len(images), len(web), " essayées" if "--web" in sys.argv else "")


def forme(texte):
    """Ce que les trois langues doivent avoir en commun : titres, tableaux, étapes, images."""
    return [("titre", m[1].count("#")) if m[1] else ("table", m[0].count("|")) if m[2] else ("étape", m[3]) if m[3] else ("image", "badge" if "shields.io" in m[4] else re.sub(r"-(fr|en|es)\.png", "", m[4]))
            for m in re.finditer(r"^(#+) .*$|^(\|).*$|^(\d+)\. .*$|^!\[[^\]]*\]\(([^)]*)\)", texte, flags=re.M)]


def langues():
    n = 0
    for p in PAGES:
        a, b, c = (forme(lire(chemin(p, l))) for l in LANGUES)
        assert a == b == c, "%s : les trois langues n'ont pas la même forme (%d, %d, %d éléments)" % (p, len(a), len(b), len(c))
        n += len(a)
        for l in LANGUES:                              # chaque page montre les images et les pages de sa langue
            texte = lire(chemin(p, l))
            for autre in set(LANGUES) - {l}:
                assert "-%s.png" % autre not in texte, (p, l, "image dans une autre langue")
            propres = [x for x in LIEN.findall(texte) if re.search(r"(guide|sounds|settings)(\.\w\w)?\.md", x)]
            etrangers = [x for x in propres if not re.search(r"(guide|sounds|settings)%s\.md" % ("" if l == "en" else r"\." + l), x)]
            assert len(etrangers) == (0 if p == "README" else 2), (p, l, etrangers)
    return "4 pages en trois langues : mêmes titres, tableaux, étapes et images (%d éléments)" % n


def references():
    r = subprocess.run([sys.executable, os.path.join(HERE, "gen_docs.py"), "--voir"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout
    return "la liste des sons et les réglages sont ceux du programme"


def noms():
    """Le nom du synthé, les disquettes et le firmware cités sont bien ceux du dépôt ; les fichiers à télécharger, ceux de cette version."""
    code = "import textes as X; print(X.NOM, X.LANCEUR)"
    nom, lanceur = subprocess.run([sys.executable, "-c", code], cwd=HERE, capture_output=True, text=True, check=True).stdout.split()
    version = re.search(r"CPC-MIDI v(\d\.\d)", lire("promicro/promicro.ino"))[1]
    for f in TOUTES:
        texte = lire(f)
        assert f in AUTRES or 'RUN"' + lanceur in texte or "README" not in f and "guide" not in f, (f, "RUN")
        for v in re.findall(r"promicro-v(\d\.\d)\.hex", texte):
            assert v == version, (f, "firmware", v)
        for d in re.findall(r"build/([\w-]+\.dsk)", texte):
            assert d.startswith(nom.lower()) and os.path.exists(os.path.join(ROOT, "build", d)), (f, d)
        for adresse in re.findall(r"%s/releases/download/[^)\s]+" % re.escape(R.GH), texte):
            assert adresse in map(R.lien, R.NOMS), (f, adresse)
        for d in re.findall(r"cpc-wave-v\d+-\w\w\.dsk", texte):
            assert d in R.NOMS, (f, d)
    for l in LANGUES:                                  # chaque README mène à la disquette de sa langue et au firmware
        texte = lire(chemin("README", l))
        assert "](%s)" % R.lien(R.disquette(l)) in texte and "](%s)" % R.lien(R.ZIP) in texte, (l, "README : téléchargements")
        assert R.disquette(l) in R.notes() and R.ZIP in R.notes() and R.HEX in R.notes(), (l, "notes de publication")
    return "%s %s, RUN\"%s, firmware %s" % (nom, R.VERSION, lanceur, version)


def prive():
    """Rien de personnel dans ce qui est suivi : ni chemin de la machine, ni adresse."""
    motif = re.compile(r"/home/\w+|[A-Z]:\\\\?Users|/mnt/c/|[\w.]+@(?!users\.noreply)[\w-]+\.\w{2,}")
    fichiers = [f for f in subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
                if f and os.path.exists(os.path.join(ROOT, f)) and f != "tools/test_docs.py"]
    for f in fichiers:
        with open(os.path.join(ROOT, f), "rb") as h:
            texte = h.read().decode("latin-1")
        for auteur in ("cody@zone38.net", "peter.hull@oikoi.com"):      # les auteurs des deux polices : leur licence demande de les citer
            texte = texte.replace(auteur, "")
        m = motif.search(texte) if not f.endswith((".png", ".dsk", ".mp3", ".woff2")) else None
        assert not m, (f, m[0])
    return "%d fichiers suivis, rien de personnel" % len(fichiers)


if __name__ == "__main__":
    fautes = 0
    for nom, essai in dict(liens=liens, langues=langues, references=references, noms=noms, prive=prive).items():
        try:
            print("OK    %-11s %s" % (nom, essai()), flush=True)
        except AssertionError as e:
            fautes += 1
            print("FAUTE %-11s %s" % (nom, e), flush=True)
    print("%d essais sur 5" % (5 - fautes))
    sys.exit(fautes > 0)
