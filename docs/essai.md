# Essai n° 2 : jouer au clavier MIDI

But : savoir si le synthé se joue sur un vrai CPC 6128, à travers le Pro Micro, sans note manquée.

Il faut d'abord [mettre à jour le Pro Micro](jouer.md#2-mettre-à-jour-le-pro-micro-une-seule-fois), puis mettre [la disquette](../build/serum.dsk) sur le Gotek [sous un nouveau nom](jouer.md#3-mettre-la-disquette-sur-un-gotek) et taper `RUN"SERUM`.

**La première disquette de cet essai ne se chargeait pas bien** (24 décembre 2026) : `RUN"NOEL` marchait, `RUN"SERUM` non, avec le chargeur HxC d'un Gotek. Cause probable : elle portait le même nom que la précédente, ce que le HxC ne supporte pas. Depuis la version 3, chaque disquette a son nom et son numéro, et le chargeur contrôle chaque fichier.

![L'écran du synthé](img/son01.png)

## Ce qu'il faut essayer

| À faire | Normal | À me signaler |
|---|---|---|
| Regarder l'image de chargement | « V3 » en haut à droite, une barre qui avance en bas | pas de « V3 » : c'est une ancienne disquette ; un message : lequel ? |
| Regarder le voyant MIDI, en haut à droite | il se remplit dès le démarrage | il reste vide, ou il clignote |
| Jouer des notes séparées, sur tout le clavier | chaque touche donne sa note, juste, sans retard sensible | une note muette, fausse ou en retard |
| Jouer très vite, puis plusieurs touches à la fois | la dernière touche enfoncée joue toujours | une note oubliée, ou une note qui reste |
| Garder une note et bouger la molette de hauteur | la note monte et descend de deux demi-tons, sans à-coups | des craquements, une note qui ne revient pas |
| Son 3 ou 9, note tenue, molette de modulation | le timbre change | rien ne change |
| Passer les seize sons, avec les flèches ou les programmes du clavier | ils ont à peu près le même volume | un son trop fort, trop faible ou laid |
| Jouer avec les lettres du CPC, sans le clavier MIDI | les notes sortent aussi | une touche qui ne répond pas |
| Jouer deux minutes sans arrêt | tout continue | un blocage, un écran abîmé |
| RETURN : la démo de Noël, jusqu'au bout (trois minutes) | la musique et l'image restent nettes | un arrêt, un écran abîmé, un son sale, un tempo qui hésite |
| Jouer au clavier MIDI pendant la démo | la mélodie te laisse la place, le groupe continue | une note en retard, le groupe qui trébuche |
| ESC dans la démo | le synthé revient, comme avant | un écran ou un son différent |
| ESC dans le synthé | le CPC redémarre | il se bloque |

Une seule note joue à la fois : c'est voulu. Relâcher la dernière touche arrête le son, même si d'autres sont encore enfoncées.

## Ce que j'aimerais savoir

1. Le voyant MIDI se remplit-il ?
2. As-tu des notes manquées ? Avec quel son, et en jouant comment ?
3. Le retard est-il gênant ?
4. Quels sons gardes-tu, lesquels faut-il changer ?
5. La démo de Noël va-t-elle jusqu'au bout ? La basse et la batterie sont-elles au bon niveau par rapport à la mélodie ?

Une vidéo au téléphone, comme pour l'essai n° 1, permettrait de comparer avec la simulation.

## Si des notes manquent

Laisse le synthé tourner et branche aussi le Pro Micro au PC. Dans le moniteur série, tape `c`, joue vingt notes, puis tape `c` encore une fois et envoie-moi les deux réponses. Elles disent si les notes arrivent au Pro Micro et si le CPC les a prises.
