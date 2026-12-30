"""gen_docs.py : écrit les pages de référence, dans les trois langues.

    docs/sounds.md, sounds.fr.md, sounds.es.md          la liste des sons
    docs/settings.md, settings.fr.md, settings.es.md    les réglages d'un son (tools/doc_reglages.py)

    python tools/gen_docs.py            écrit les six fichiers
    python tools/gen_docs.py --voir     vérifie qu'ils sont à jour (0 : oui)

La liste vient des réglages des sons (tools/sons.py, tools/banques.py) : le nom, et
ce que font la molette de modulation et les notes liées.
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import banques as B  # noqa: E402
import doc_reglages  # noqa: E402
import sons as S  # noqa: E402
import textes as X  # noqa: E402
from ondes import ORGUE  # noqa: E402
from textes import t  # noqa: E402

FICHIERS = {n: dict(en=n + ".md", fr=n + ".fr.md", es=n + ".es.md") for n in ("sounds", "settings")}
LANGUES = [("en", "English"), ("fr", "Français"), ("es", "Español")]


def liens(fichiers):
    """La ligne qui mène aux deux autres langues."""
    return " · ".join("**%s**" % nom if l == X.LANGUE else "[%s](%s)" % (nom, fichiers[l]) for l, nom in LANGUES)


def molette(s):
    """Ce que fait la molette de modulation, d'après les réglages."""
    r = []
    if s.get("accords"):
        s = dict(S.DEFAUT_ACCORDS, **s)
    else:
        s = dict(S.DEFAUT, **s)
        if s["p_mol"]:
            voix, orgue = s["banque"] == S.BANQUE_6 and s["a"][2] < 32, s["banque"] == S.BANQUE_6 and ORGUE <= s["a"][0] < ORGUE + 4
            r.append(t("change la voyelle", "changes the vowel", "cambia la vocal") if voix else
                     t("ajoute des tirettes", "adds drawbars", "añade registros") if orgue else t("change l'onde", "changes the wave", "cambia la onda"))
        if s["c_mol"]:
            r.append(t("ouvre le filtre", "opens the filter", "abre el filtro") if s["c_mol"] > 0 else t("ferme le filtre", "closes the filter", "cierra el filtro"))
    if s["vibmol"]:
        r.append(t("plus de vibrato", "more vibrato", "más vibrato") if s["vib"] else t("vibrato", "vibrato", "vibrato"))
    return ", ".join(r) or "-"


def liees(s):
    s = dict(S.DEFAUT, **s)
    return t("glissent", "glide", "se deslizan") if s["gliss"] else t("s'enchaînent", "legato", "ligadas") if s["legato"] else t("repartent", "restart", "se reinician")


def page_sons():
    L = [t("# Les 112 sons", "# The 112 sounds", "# Los 112 sonidos"), "", liens(FICHIERS["sounds"]), "",
         t("Huit banques de seize sons : ← et → passent de l'une à l'autre. Les sons des banques 1 à 6 ne jouent qu'une note, mais riche : tables d'ondes et filtre. "
           "Ceux de la banque 7 jouent trois notes à la fois. La banque 8 est vide : c'est la place de tes propres sons.",
           "Eight banks of sixteen sounds: ← and → go from one to the next. The sounds of banks 1 to 6 play a single note, but a rich one: wavetables and a filter. "
           "Those of bank 7 play three notes at once. Bank 8 is empty: it is the place for your own sounds.",
           "Ocho bancos de dieciséis sonidos: ← y → pasan de uno a otro. Los sonidos de los bancos 1 a 6 tocan una sola nota, pero rica: tablas de ondas y filtro. "
           "Los del banco 7 tocan tres notas a la vez. El banco 8 está vacío: es el lugar de tus propios sonidos."), "",
         t("- **Prog. :** le programme à choisir sur le clavier MIDI, de 1 à 128. Certains claviers comptent à partir de 0 : enlève alors 1.",
           "- **Prog.:** the program to select on the MIDI keyboard, from 1 to 128. Some keyboards count from 0: subtract 1 on those.",
           "- **Prog.:** el programa que hay que elegir en el teclado MIDI, de 1 a 128. Algunos teclados cuentan desde 0: en ese caso, resta 1."),
         t("- **Molette :** ce que fait la molette de modulation.", "- **Wheel:** what the modulation wheel does.", "- **Rueda:** lo que hace la rueda de modulación."),
         t("- **Notes liées :** ce qui se passe quand tu joues une touche sans avoir lâché la précédente. Le son glisse vers la nouvelle note, s'enchaîne sans nouvelle attaque, ou repart du début.",
           "- **Tied notes:** what happens when you play a key before letting go of the previous one. The sound glides to the new note, carries on without a new attack, or starts again.",
           "- **Notas ligadas:** lo que ocurre al tocar una tecla sin haber soltado la anterior. El sonido se desliza hacia la nueva nota, sigue sin un nuevo ataque, o empieza de nuevo."), ""]
    tous = B.tous()
    for b, nom in enumerate(X.BANQUES[:7]):
        L += ["## %d. %s" % (b + 1, nom), ""]
        accords = b == 6
        L += [t("| N° | Son | Prog. | Molette |", "| No. | Sound | Prog. | Wheel |", "| N.º | Sonido | Prog. | Rueda |")
              + ("" if accords else t(" Notes liées |", " Tied notes |", " Notas ligadas |")), "|---|---|---|---|" + ("" if accords else "---|")]
        for i, s in enumerate(tous[16 * b:16 * b + 16]):
            assert bool(s.get("accords")) == accords
            L.append("| %d | %s | %d | %s |%s" % (i + 1, s["nom"], 16 * b + i + 1, molette(s), "" if accords else " %s |" % liees(s)))
        L.append("")
    return "\n".join(L)


PIED = ("*Page écrite par [tools/gen_docs.py](../tools/gen_docs.py), à partir du programme.*", "*Page written by [tools/gen_docs.py](../tools/gen_docs.py), from the program.*",
        "*Página escrita por [tools/gen_docs.py](../tools/gen_docs.py), a partir del programa.*")


if __name__ == "__main__":
    if "--une" in sys.argv:                            # la langue de cette exécution
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
        sys.stdout.write((page_sons() if sys.argv[-1] == "sounds" else doc_reglages.page(liens(FICHIERS["settings"]))) + "\n" + t(*PIED) + "\n")
        sys.exit(0)
    perime = 0
    for n in FICHIERS:
        for l, _ in LANGUES:
            texte = subprocess.run([sys.executable, os.path.abspath(__file__), "--une", n], env=dict(os.environ, LANGUE=l), check=True, capture_output=True).stdout.decode("utf-8")
            chemin = os.path.join(X.ROOT, "docs", FICHIERS[n][l])
            avant = open(chemin, encoding="utf-8").read() if os.path.exists(chemin) else ""
            if "--voir" in sys.argv:
                perime += avant != texte
            else:
                with open(chemin, "w", encoding="utf-8", newline="\n") as f:
                    f.write(texte)
            print("%-5s docs/%s" % ("OK" if "--voir" not in sys.argv or avant == texte else "FAUTE", FICHIERS[n][l]))
    sys.exit(perime > 0)
