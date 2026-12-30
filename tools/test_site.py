"""test_site.py : le site (docs/) est complet et à jour (rien à installer).

    python tools/test_site.py            les pages, les liens, les images, les sons, les trois langues
    python tools/test_site.py --web      vérifie aussi que le site en ligne est celui de ce dossier

Un échec de « à jour » se répare en relançant tools/gen_site.py (les pages) ou
tools/gen_audio.py --notes (l'heure des notes).
"""
import html.parser
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, "docs")
sys.path.insert(0, HERE)
import gen_audio as A  # noqa: E402
import gen_release as R  # noqa: E402
import gen_site as S  # noqa: E402
import test_docs as D  # noqa: E402

READMES = {"en": "README.md", "fr": "README.fr.md", "es": "README.es.md"}
VIDES = {"meta", "link", "br", "img", "input", "hr", "circle", "path", "rect"}
TOUTES = [(l, k) for l in S.PAGES for k in range(3)]


def lire(*chemin):
    with open(os.path.join(ROOT, *chemin), encoding="utf-8") as fh:
        return fh.read()


class Page(html.parser.HTMLParser):
    """Balises bien fermées, identifiants, liens, images, et texte par langue."""

    def __init__(self, texte):
        super().__init__()
        self.pile, self.ids, self.liens, self.images, self.fichiers, self.erreurs, self.titres, self.texte = [], [], [], [], [], [], [], []
        self.feed(texte)
        self.close()
        if self.pile:
            self.erreurs.append("jamais fermées : %s" % self.pile)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a":
            self.liens.append(a["href"])
        if tag == "img":
            self.images.append(a)
        if re.fullmatch(r"h\d|table|figure|pre|ol|ul", tag):
            self.titres.append(tag)
        if "src" in a:
            self.fichiers.append(a["src"])
        if tag == "link" and a.get("rel") in ("icon", "apple-touch-icon", "preload", "stylesheet"):
            self.fichiers.append(a["href"])
        for cle in ("alt", "aria-label", "title", "data-label", "data-quoi", "data-air", "content"):
            if a.get(cle):
                self.texte.append((self.langue(), a[cle]))
        if tag not in VIDES:
            self.pile.append((tag, a.get("lang")))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VIDES:
            self.pile.pop()

    def handle_endtag(self, tag):
        if tag in VIDES:
            return
        if not self.pile or self.pile[-1][0] != tag:
            self.erreurs.append("</%s> ligne %d, attendu %s" % (tag, self.getpos()[0], self.pile[-1:]))
        else:
            self.pile.pop()

    def handle_data(self, data):
        if not {"script", "style", "pre", "code"} & {t for t, _ in self.pile} and data.strip():
            self.texte.append((self.langue(), data))

    def langue(self):
        return next((x for _, x in reversed(self.pile) if x), None)


LUES = {}


def lues():
    if not LUES:
        LUES.update({(l, k): Page(lire("docs", S.PAGES[l][k])) for l, k in TOUTES})
    return LUES


def du_depot(url):
    """Un lien vers un fichier du dépôt sur GitHub -> (chemin, ancre) ; None pour une autre adresse."""
    return url[len(S.FICHIER):].partition("#")[::2] if url.startswith(S.FICHIER) else None


def a_jour():
    pages = S.pages()
    for chemin, texte in pages.items():
        assert lire("docs", chemin) == texte, "docs/%s : relancer tools/gen_site.py" % chemin
    assert lire("docs", "assets", "audio", "notes.js") == A.notes_js(), "relancer tools/gen_audio.py --notes"
    return "%d pages, et l'heure des notes" % len(pages)


def correct():
    for cle, p in lues().items():
        assert not p.erreurs, (cle, p.erreurs)
        assert len(p.ids) == len(set(p.ids)), (cle, "identifiant en double")
        for ref in re.findall(r"url\(#([\w-]+)\)", lire("docs", S.PAGES[cle[0]][cle[1]])):
            assert ref in p.ids, (cle, ref)
    p = Page(lire("docs", "404.html"))                 # GitHub la sert à toutes les adresses inconnues : pas de lien relatif
    assert not p.erreurs and p.liens[:3] == [S.adresse(S.PAGES[x][0]) for x in ("en", "fr", "es")], p.liens
    assert all(x.startswith("https://") for x in p.liens), p.liens
    return "balises, identifiants, page 404"


def liens():
    ids = {os.path.normpath(S.PAGES[l][k]): set(p.ids) for (l, k), p in lues().items()}
    n = depot = 0
    for (l, k), p in lues().items():
        ici = S.PAGES[l][k]
        for lien in p.liens:
            n += 1
            if re.match("https?:", lien):
                assert lien.startswith("https://"), lien
                assert "/releases/" not in lien or lien == R.PAGE or lien in map(R.lien, R.NOMS), (ici, lien)
                if du_depot(lien):
                    f, ancre = du_depot(lien)
                    depot += 1
                    assert os.path.isfile(os.path.join(ROOT, f)), (ici, lien)
                    assert not ancre or ancre in D.ancres(lire(f)), (ici, lien)
                continue
            chemin, _, ancre = lien.partition("#")
            cible = os.path.normpath(os.path.join(os.path.dirname(ici), chemin)) if chemin else os.path.normpath(ici)
            assert os.path.isfile(os.path.join(DOCS, cible)), (ici, lien)
            assert not ancre or ancre in ids[cible], (ici, lien)
    for l in S.PAGES:
        assert {R.lien(n) for n in R.NOMS} <= set(lues()[l, 0].liens), (l, "accueil : téléchargements")
    for l, nom in READMES.items():                     # les README mènent au site dans leur langue
        t = lire(nom)
        for lien in D.LIEN.findall(t):
            if lien.startswith(S.BASE):
                chemin, _, ancre = lien[len(S.BASE):].partition("#")
                chemin = os.path.normpath(chemin + "index.html" if not chemin or chemin.endswith("/") else chemin)
                assert chemin == os.path.normpath(S.PAGES[l][0]) and (not ancre or ancre in ids[chemin]), (nom, lien)
            elif du_depot(lien):
                assert os.path.isfile(os.path.join(ROOT, du_depot(lien)[0])), (nom, lien)
        assert S.BASE in t, nom
    assert S.BASE == "https://%s/" % lire(os.path.join("docs", "CNAME")).strip(), "docs/CNAME n'est pas l'adresse des pages"
    return "%d liens, dont %d vers le dépôt" % (n, depot)


def images():
    vues = set()
    for (l, k), p in lues().items():
        base = os.path.join(DOCS, os.path.dirname(S.PAGES[l][k]))
        for f in p.fichiers:
            assert os.path.isfile(os.path.join(base, f)), (l, k, f)
        for img in p.images:
            f = os.path.relpath(os.path.join(base, img["src"]), DOCS)
            assert img.get("alt"), img
            assert S.taille(f) == (int(img["width"]), int(img["height"])), (f, "taille")
            assert re.search(r"-(en|fr|es)\.png$", f) is None or f.endswith("-%s.png" % l), (l, f, "image d'une autre langue")
            vues.add(f)
    seules = {"assets/img/voisins/" + f for f in os.listdir(os.path.join(DOCS, "assets", "img", "voisins"))} - {f.replace(os.sep, "/") for f in vues}
    assert not seules, ("images dont personne ne se sert", seules)
    assert S.taille("assets/img/og-cpc-wave.png") == (1200, 630)
    return "%d images, celle de partage" % len(vues)


def voisins():
    """SEQ-16, CPC-MIDI et CPC DISK : une partie de l'accueil, le menu et le pied de chaque page, la page 404, les README."""
    for l in S.PAGES:
        S.L = l
        adresses = [(url, autre) for _, _, url, autre, *_ in S.projets()]
        accueil = lire("docs", S.PAGES[l][0])
        partie = accueil[accueil.index('<section id="projects"'):].partition("</section>")[0]
        for url, autre in adresses:
            assert '<a href="%s">' % url in partie and '<a href="%s">' % autre in partie, (l, url)
            assert "](%s)" % url in lire(READMES[l]) and "](%s)" % autre in lire(READMES[l]), (READMES[l], url)
        for k in range(3):
            menu, pied = (re.search(r"<%s\b.*?</%s>" % (x, x), lire("docs", S.PAGES[l][k]), re.S)[0] for x in ("header", "footer"))
            assert '#projects">' in menu and all('<a href="%s">' % url in pied for url, _ in adresses), S.PAGES[l][k]
        assert l != "en" or all('<a href="%s">' % url in lire("docs", "404.html") for url, _ in adresses), "404"
    return "%d projets, dans les trois langues" % len(adresses)


def langues():
    """Les mêmes parties partout, et chaque page annonce ses deux traductions."""
    for k in range(3):
        a, b, c = (lues()[l, k] for l in ("en", "fr", "es"))
        assert a.titres == b.titres == c.titres, S.PAGES["en"][k]
        assert k or a.ids == b.ids == c.ids, "accueil : identifiants"
        for l in S.PAGES:
            t = lire("docs", S.PAGES[l][k])
            assert '<html lang="%s">' % l in t and '<link rel="canonical" href="%s">' % S.adresse(S.PAGES[l][k]) in t, (l, k)
            for x in S.PAGES:
                assert 'hreflang="%s" href="%s"' % (x, S.adresse(S.PAGES[x][k])) in t, (l, k, x)
    francais = re.compile(r"\b(les|des|une|est|avec|pour|dans|qui|du|et|aux|ce|pas|touche|broche|son|sont)\b", re.I)
    for (l, k), p in lues().items():
        if l != "fr":
            for x, t in p.texte:
                m = francais.search(t)
                assert x != l or not m or l == "es" and m[0].lower() in ("son", "une"), (l, k, t)      # aussi des mots espagnols
    return "mêmes parties en trois langues, rien d'oublié en français"


def sons():
    """112 sons par langue, avec les noms du programme, et un MP3 chacun."""
    code = "import banques as B; print('\\n'.join(s['nom'] for s in B.tous()[:112]))"
    for l in S.PAGES:
        trouves = re.findall(r'<a class="son" href="([^"]+)"[^>]*><b>(\d+)</b> ([^<]+)</a>', lire("docs", S.PAGES[l][0]))
        assert [int(n) for _, n, _ in trouves] == 7 * list(range(1, 17)), l
        assert [os.path.basename(u) for u, _, _ in trouves] == ["%03d.mp3" % i for i in range(1, 113)], l
        r = subprocess.run([sys.executable, "-c", code], cwd=HERE, env=dict(os.environ, LANGUE=l), capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        assert [x for _, _, x in trouves] == r.stdout.strip().split("\n"), (l, "les noms ne sont pas ceux du programme : tools/gen_docs.py, puis tools/gen_site.py")
    fichiers = sorted(os.listdir(os.path.join(DOCS, "assets", "audio")))
    assert fichiers == ["%03d.mp3" % i for i in range(1, 113)] + ["notes.js"], fichiers
    poids = [os.path.getsize(os.path.join(DOCS, "assets", "audio", f)) for f in fichiers[:-1]]
    assert min(poids) > 8000, "un MP3 est presque vide"
    return "112 sons par langue, %.1f Mo de MP3" % (sum(poids) / 1e6)


def en_ligne():
    if "--web" not in sys.argv:
        return "non essayé (--web)"
    fichiers = [os.path.relpath(os.path.join(d, f), DOCS).replace(os.sep, "/") for d, _, fs in os.walk(DOCS) for f in fs
                if f.endswith((".html", ".css", ".js", ".mp3", ".woff2")) or "assets" in d and f.endswith(".png")]
    for f in fichiers:
        r = urllib.request.urlopen(urllib.request.Request(S.BASE + f, headers={"User-Agent": "Mozilla/5.0"}), timeout=30)
        with open(os.path.join(DOCS, f), "rb") as fh:
            assert r.status == 200 and r.read() == fh.read(), (f, "le site en ligne est différent")
    return "%d fichiers identiques sur %s" % (len(fichiers), S.BASE)


if __name__ == "__main__":
    essais = {"à jour": a_jour, "correct": correct, "liens": liens, "images": images, "voisins": voisins, "langues": langues, "sons": sons, "en ligne": en_ligne}
    fautes = 0
    for nom, essai in essais.items():
        try:
            print("OK    %-9s %s" % (nom, essai()), flush=True)
        except AssertionError as e:
            fautes += 1
            print("FAUTE %-9s %s" % (nom, str(e)[:600]), flush=True)
    print("%d essais sur %d" % (len(essais) - fautes, len(essais)))
    sys.exit(fautes > 0)
