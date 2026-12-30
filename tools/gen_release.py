"""gen_release.py : les fichiers d'une version à publier, dans build/release/.

    ./build.sh, puis python tools/gen_release.py

Prépare les trois disquettes, le firmware (compilé, et en archive pour l'IDE Arduino) et
les notes, puis affiche la commande qui publie.

La version est celle de l'image de chargement (VERSION, dans gen_screen.py).  Elle est
dans le nom de chaque disquette : le firmware HxC d'un Gotek confond deux images de même nom.
"""
import io
import os
import re
import shutil
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SORTIE = os.path.join(ROOT, "build", "release")
GH = "https://github.com/ChristopheCruz/CPC-Wave"
LANGUES = "fr", "en", "es"


def lire(*chemin):
    with open(os.path.join(ROOT, *chemin), encoding="utf-8") as fh:
        return fh.read()


VERSION = re.search(r'^VERSION = "(V\d+)"', lire("tools", "gen_screen.py"), re.M)[1]              # V6
FIRMWARE = re.search(r"CPC-MIDI v(\d\.\d)", lire("promicro", "promicro.ino"))[1]                 # 3.0
ETIQUETTE = VERSION.lower()                                                                    # l'étiquette git et le nom de la version sur GitHub
PAGE = GH + "/releases/tag/" + ETIQUETTE


def disquette(langue):
    return "cpc-wave-%s-%s.dsk" % (ETIQUETTE, langue)


ZIP, HEX = "promicro-v%s.zip" % FIRMWARE, "promicro-v%s.hex" % FIRMWARE
NOMS = [disquette(l) for l in LANGUES] + [ZIP, HEX]


def lien(nom):
    """L'adresse où télécharger ce fichier."""
    assert nom in NOMS, nom
    return "%s/releases/download/%s/%s" % (GH, ETIQUETTE, nom)


def notes():
    """docs/release-notes.md sans son titre ; ses liens mènent aux pages de cette version."""
    s = lire("docs", "release-notes.md")
    titre, _, texte = s.partition("\n")
    assert titre == "# CPC-Wave " + VERSION, titre
    return re.sub(r"\]\((?!https?:)([^)]+)\)", lambda m: "](%s/blob/%s/docs/%s)" % (GH, ETIQUETTE, m[1]), texte.strip()) + "\n"


def archive():
    """L'IDE Arduino veut promicro.ino dans un dossier du même nom."""
    tampon = io.BytesIO()
    with zipfile.ZipFile(tampon, "w", zipfile.ZIP_DEFLATED) as z:
        for nom, source in ("promicro/promicro.ino", ("promicro", "promicro.ino")), ("promicro/LICENSE", ("LICENSE",)):
            z.writestr(zipfile.ZipInfo(nom, (2026, 12, 30, 12, 0, 0)), lire(*source).encode(), zipfile.ZIP_DEFLATED)
    return tampon.getvalue()


def ecrire():
    shutil.rmtree(SORTIE, ignore_errors=True)
    os.makedirs(SORTIE)
    for l in LANGUES:
        shutil.copy(os.path.join(ROOT, "build", "cpc-wave-%s.dsk" % l), os.path.join(SORTIE, disquette(l)))
    shutil.copy(os.path.join(ROOT, "promicro", HEX), SORTIE)
    for nom, contenu in (ZIP, archive()), ("notes.md", notes().encode()):
        with open(os.path.join(SORTIE, nom), "wb") as fh:
            fh.write(contenu)


if __name__ == "__main__":
    ecrire()
    for n in sorted(os.listdir(SORTIE)):
        print("%8d octets  build/release/%s" % (os.path.getsize(os.path.join(SORTIE, n)), n))
    print("\ncd build/release && gh release create %s --repo %s --target <commit> --title \"CPC-Wave %s\" --notes-file notes.md %s"
          % (ETIQUETTE, GH.split("github.com/")[1], VERSION, " ".join(NOMS)))
    print("(--prerelease tant que cette version n'a pas été essayée sur un vrai CPC)")
