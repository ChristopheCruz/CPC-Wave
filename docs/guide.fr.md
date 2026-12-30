# Mode d'emploi

[English](guide.md) · **Français** · [Español](guide.es.md)

CPC-Wave est un synthé pour l'Amstrad CPC 6128. Il se joue avec un clavier MIDI, ou avec les touches du CPC.

![Le synthé en plein jeu](img/jeu-fr.png)

## 1. Le matériel

- Un CPC 6128 : il faut les 128 Ko.
- Le montage de [CPC-MIDI](https://cpc-midi.slr-ai.com/fr/tutoriel.html) : un module MIDI et un Pro Micro, sur la prise imprimante.
- **Le fil STROBE est indispensable ici :** broche 1 de la prise imprimante, résistance de 470 Ω, broche 2 du Pro Micro. MIDITEST pouvait s'en passer.

Sans ce montage, le synthé marche quand même : les touches du CPC jouent les notes.

## 2. Mettre à jour le Pro Micro

**Les accords au clavier MIDI demandent la version 3.0.** Avec la 2.0, tout le reste marche, mais un son à accords ne joue qu'une note à la fois. MIDITEST marche avec les deux.

1. Relie le Pro Micro au PC en USB.
2. Décompresse [promicro-v3.0.zip](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/promicro-v3.0.zip) et ouvre `promicro.ino` dans l'IDE Arduino.
3. Dans **Outils**, choisis la carte **Arduino Leonardo** et son port.
4. Clique sur **Téléverser**.
5. Ouvre le moniteur série et tape `c`. La réponse doit commencer par `CPC-MIDI v3.0`.

Avec `arduino-cli`, prends plutôt [promicro-v3.0.hex](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/promicro-v3.0.hex), et remplace COM10 par ton port :

```
arduino-cli upload -b arduino:avr:leonardo -p COM10 -i promicro-v3.0.hex
```

Si l'IDE ne voit pas la carte, relie RST à GND deux fois de suite : elle attend un programme pendant 8 secondes.

<a id="gotek"></a>

## 3. Mettre la disquette sur un Gotek

La disquette existe en [français](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-fr.dsk), en [anglais](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-en.dsk) et en [espagnol](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-es.dsk).

Avec le firmware HxC, le Gotek retient **l'endroit** où se trouve chaque image sur la clé USB, pas son nom. Si tu remplaces une image par une autre du même nom, la lecture devient imprévisible : un programme peut marcher et un autre non ([explication, en anglais](https://github.com/keirf/flashfloppy/wiki/Image-Navigation-Modes)).

1. Copie la disquette sur la clé **sous un nouveau nom**, sans écraser l'ancienne.
2. Sur le CPC, ouvre le chargeur HxC : `RUN"HXC`.
3. Choisis une case avec Ctrl + flèche gauche ou droite.
4. Va sur la nouvelle image et appuie sur ESPACE.
5. Appuie sur ESC, puis sur Y à la question « Save ? ».

Si tu as quand même remplacé une image, refais les étapes 2 à 5 avant de t'en servir.

## 4. Lancer

1. Alimente le Pro Micro.
2. Tape `RUN"WAVE`. L'image ci-dessous apparaît, puis le synthé, au bout d'une vingtaine de secondes. Le numéro de la version est en haut à droite, et une barre avance sous l'image.
3. Regarde la deuxième ligne de l'écran : **MIDI:NON** devient **MIDI:OUI** dès que le Pro Micro répond.

![L'image de chargement](img/chargement-fr.png)

Si un fichier ne se lit pas, le chargeur essaie quatre fois, puis affiche son nom et l'erreur. Avec un Gotek, choisis alors l'image à nouveau ([partie 3](#gotek)).

Tant que le Pro Micro n'a rien reçu du clavier MIDI, il joue do mi sol toutes les 4 secondes. C'est normal, et pratique pour vérifier le montage.

## 5. Choisir un son

Le synthé a **112 sons prêts à l'emploi**, dans sept banques de seize. La huitième est pour les tiens.

| N° | Banque | Programmes MIDI |
|---|---|---|
| 1 | Essentiels | 1 à 16 |
| 2 | Basses | 17 à 32 |
| 3 | Solos | 33 à 48 |
| 4 | Nappes | 49 à 64 |
| 5 | Claviers | 65 à 80 |
| 6 | Voix et FX | 81 à 96 |
| 7 | Accords | 97 à 112 |
| 8 | Perso | 113 à 128 |

- **Sur le CPC :** ↑ et ↓ choisissent le son, ← et → la banque.
- **Sur le clavier MIDI :** les programmes 1 à 128.

La liste complète, avec l'effet de la molette sur chaque son : [les 112 sons](sounds.fr.md).

## 6. Jouer au clavier MIDI

| Geste | Effet |
|---|---|
| Une touche | La note. Plus tu frappes fort, plus le son est fort, et souvent brillant. |
| Une deuxième touche sans lâcher la première | La nouvelle note prend la place. Certains sons glissent de l'une à l'autre. |
| Molette de hauteur | Deux demi-tons vers le haut ou vers le bas. |
| Molette de modulation | Ouvre le filtre, change l'onde ou ajoute du vibrato, selon le son. |
| Pédale | Tient les notes. |

Relâcher la dernière touche arrête le son, même si d'autres sont encore enfoncées. Les accords font exception : chaque note y a sa propre voix.

Si ton clavier a des boutons, ils agissent aussi : volume (contrôleur 7), résonance (71), relâche (72), attaque (73), coupure du filtre (74). Tous les canaux MIDI sont écoutés.

## 7. Jouer des accords

![Trois voix, trois notes](img/accords-fr.png)

Les sons de la banque 7 jouent **jusqu'à trois notes à la fois**, une par voie de la puce. Une quatrième touche prend la place de la note la plus ancienne.

Ces sons sont plus simples que les autres : des carrés, sans tables d'ondes ni filtre. Ils ont leur enveloppe, un vibrato, un petit motif qui se répète, un saut de hauteur au départ et du bruit à l'attaque.

## 8. Jouer avec les touches du CPC

- **Rangée du bas du clavier :** les notes blanches, à partir d'un do. La rangée juste au-dessus fait les noires.
- **Rangée sous les chiffres :** l'octave suivante. Les chiffres font les noires.
- **SHIFT + ↑ ou ↓ :** une octave plus haut, une octave plus bas.
- **ESPACE :** coupe le son.
- **ESC :** quitte. Le synthé demande confirmation : ESC encore une fois pour redémarrer le CPC, une autre touche pour rester.

## 9. Régler un son

![La page du filtre](img/reglages-fr.png)

**f2 à f5** ouvrent les réglages du son qui joue : ses ondes, son filtre, son volume, son LFO. Ces touches sont sur le pavé numérique. Tu peux continuer à jouer : chaque changement s'entend et se voit tout de suite.

| Touche | Effet |
|---|---|
| ↑ ↓ | choisir un réglage |
| ← → | changer sa valeur ; plus vite si tu gardes la touche enfoncée |
| SHIFT + ← → | aller de dix en dix |
| f1 à f6, ou TAB | changer de page |
| DEL | revenir au son d'origine |
| ESC | revenir au jeu |

Pour un son à accords, f2 et f3 s'appellent MOTIF et BRUIT.

Une étoile après le nom rappelle que le son a changé. Il reste ainsi tant que tu n'en choisis pas un autre.

Chaque réglage est expliqué dans [les réglages d'un son](settings.fr.md).

<a id="save"></a>

## 10. Enregistrer un son

![La page du disque](img/enregistrer-fr.png)

1. Laisse la disquette du synthé dans le lecteur A. Elle ne doit pas être protégée en écriture.
2. Appuie sur **f6**. La page DISQ montre les seize places de la banque 8.
3. Choisis une place avec ↑ et ↓. Si un son s'y trouve déjà, il sera remplacé.
4. Pour changer le nom, appuie sur **COPY**, écris dix lettres au plus, puis appuie sur ENTER.
5. Appuie sur **ENTER** (ou RETURN) pour enregistrer.

Le son se coupe pendant trois à six secondes, le temps d'écrire. Le message « ENREGISTRE ! » confirme. Le son est maintenant dans la banque 8, et il sera là au prochain démarrage.

Les sons d'origine ne changent jamais. **DEL** annule tes réglages.

Pour emporter tes sons sur une nouvelle version du synthé, copie le fichier `USER.BNK` d'une disquette à l'autre.

## 11. L'écran

- **En haut :** les six pages, puis le son choisi, la liaison MIDI et la note qui joue.
- **ONDE A, ONDE B :** l'image lue par chaque oscillateur. Elle change quand le son parcourt ses ondes.
- **FILTRE :** ce qui passe, du grave à gauche à l'aigu à droite. La bosse est la résonance.
- **ENVELOPPE :** le volume pendant la vie d'une note. En jaune, ce qui se passe une fois la touche relâchée.
- **SORTIE :** l'onde envoyée à la puce.
- **VOIX 1, 2, 3 :** pour un son à accords, la note et le carré de chaque voix.
- **VOLUME et LFO**, sur les pages f4 et f5 : leur mouvement en direct.
- **Piano :** les notes qui jouent.

## 12. Si ça ne marche pas

| Ce que tu vois | À vérifier |
|---|---|
| « Fichier illisible ou abime » | Sur un Gotek HxC, choisis l'image à nouveau ([partie 3](#gotek)). |
| MIDI:NON reste affiché | Le Pro Micro est-il alimenté ? A-t-il la version 3.0 ? Le fil STROBE est-il bien relié ? |
| MIDI:OUI, mais aucune note | Le voyant RX du Pro Micro clignote-t-il quand tu joues ? Sinon, c'est le module MIDI ou son câble. |
| Un son à accords ne joue qu'une note | Le Pro Micro a encore la version 2.0 ([partie 2](#2-mettre-à-jour-le-pro-micro)). |
| « DISQUE PROTEGE » | Enlève la protection de la disquette, ou de l'image sur la clé USB. |
| « PAS DE DISQUE » | Le lecteur A est vide, ou aucune image n'est choisie sur le Gotek. |
| « SANS USER.BNK » | Ce n'est pas la disquette du synthé. |
| « ERREUR DISQUE » | L'écriture a échoué. Essaie encore, ou avec une copie de la disquette. |
| « Il faut un CPC de 128 Ko (6128). » | Le programme ne tourne pas sur un 464 ou un 664. |

Pour être sûr du fil STROBE : pendant que le synthé tourne, tape `c` plusieurs fois dans le moniteur série. Le nombre d'impulsions doit augmenter.
