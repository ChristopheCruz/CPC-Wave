# Essai n° 3 : les banques, l'éditeur, les accords

But : savoir si tout ce qui est nouveau marche sur un vrai CPC 6128. En simulation, tous les essais passent.

**Avant de commencer**

1. [Mets la version 3.0 dans le Pro Micro](guide.fr.md#2-mettre-à-jour-le-pro-micro). Dans le moniteur série, `c` doit répondre `CPC-MIDI v3.0`.
2. Mets [la disquette](../build/cpc-wave-fr.dsk) sur le Gotek [sous un nouveau nom](guide.fr.md#gotek).
3. Tape `RUN"WAVE`.

![Un son à accords](img/accords-fr.png)

## Ce qu'il faut essayer

| À faire | Normal | À me signaler |
|---|---|---|
| Regarder l'image de chargement | « V4 » en haut à droite, une barre qui avance en bas | pas de « V4 » : c'est une ancienne disquette ; un message : lequel ? |
| Regarder le voyant MIDI, en haut à droite | il se remplit dès le démarrage | il reste vide, ou il clignote |
| **Les banques** : f1 à f6, puis les seize sons de chacune | des sons différents, à peu près au même volume | les sons trop forts, trop faibles ou laids (leur numéro suffit) |
| Molette de modulation sur une note tenue | le timbre change, sauf sur Vent, Mer et Pluie | un son où rien ne change |
| **Les accords** : f7, puis trois touches ensemble | trois notes, sans retard | une note qui manque ou qui reste |
| Des accords plaqués vite, avec et sans la pédale | tout s'arrête quand on relâche | une note coincée |
| **L'éditeur** : RETURN, f3, puis Coupure avec ← et → pendant une note | le son s'assombrit et s'éclaircit tout de suite | des craquements, un blocage |
| **Enregistrer** : f7, un nom, une place, Enregistrer | trois à six secondes de silence, « Enregistré ! », et le son est dans la banque 8 | un autre message : lequel ? |
| Éteindre, relancer, f8 | le son enregistré est toujours là | il a disparu, ou la banque est abîmée |
| Jouer deux minutes sans arrêt | tout continue | un blocage, un écran abîmé |

**Fais l'enregistrement sur une copie de la disquette**, pas sur la seule que tu as : c'est la première fois que le synthé écrit sur un vrai lecteur.

## Ce que j'aimerais savoir

1. Les accords marchent-ils au clavier MIDI ? Des notes manquent-elles ?
2. L'enregistrement marche-t-il avec ton Gotek, et le son est-il encore là après un redémarrage ?
3. Quels sons gardes-tu, lesquels faut-il changer ?
4. Le nom CPC-WAVE te convient-il ?

Une vidéo au téléphone, comme pour l'essai n° 1, permettrait de comparer avec la simulation.

## Si des notes manquent

Laisse le synthé tourner et branche aussi le Pro Micro au PC. Dans le moniteur série, tape `c`, joue vingt notes, puis tape `c` encore une fois et envoie-moi les deux réponses. Elles disent si les notes arrivent au Pro Micro et si le CPC les a prises.

## Les essais précédents

| | Date | Disquette | Résultat |
|---|---|---|---|
| [n° 1](essai-1/README.md) | 24 décembre 2026 | six démos calculées d'avance (étiquette `essai-1`) | bon : le même son que la simulation |
| n° 2 | 29 décembre 2026 | `serum-v3.dsk`, seize sons au clavier MIDI (étiquette `essai-2`) | bon |

**La première disquette de l'essai n° 2 ne se chargeait pas bien**, avec le chargeur HxC d'un Gotek. Cause probable : elle portait le même nom que la précédente, ce que le HxC ne supporte pas. Depuis, chaque disquette a son nom et son numéro, et le chargeur contrôle chaque fichier.

**Un défaut trouvé en simulation, et corrigé depuis :** quand quatre notes arrivaient presque en même temps, par exemple un accord plaqué, la dernière pouvait être ignorée.
