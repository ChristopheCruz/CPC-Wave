# La démo de Noël

Trois minutes de musique et d'images, jouées par le synthé lui-même : huit airs, les seize sons, et un père Noël au clavier.

![La fin de la démo : JOYEUX NOEL, MERRY CHRISTMAS, FELIZ NAVIDAD](img/noel.png)

## La lancer

- Depuis le BASIC : `RUN"NOEL`.
- Depuis le synthé : la touche **RETURN**.

| Touche | Effet |
|---|---|
| ESPACE | L'air suivant |
| ESC | Le synthé |

Après le dernier air, elle recommence au premier.

## Jouer avec le père Noël

Si le clavier MIDI est branché, joue pendant la démo. La mélodie se tait et te laisse la place : le moniteur affiche « A TOI ! », et la basse, la batterie et les accords continuent. Quand tu t'arrêtes, la mélodie revient quelques mesures plus tard.

Le son est celui de l'air en cours. Tu peux en choisir un autre avec les programmes 1 à 16 de ton clavier, jusqu'au prochain changement prévu par la démo.

## Les huit airs

| | Air | Origine | Style | Sons du synthé |
|---|---|---|---|---|
| 1 | Danse de la fée Dragée | Tchaïkovski, 1892 | conte de fées | Cloche, Voix |
| 2 | Vive le vent | J. Pierpont, 1857 | jeu vidéo | Pincé, Solo carré, Solo scie |
| 3 | Carol of the Bells | M. Leontovytch, 1916 | cloches, puis dubstep | Cloche, Wobble, Basse FM, Solo scie |
| 4 | Douce nuit | F. X. Gruber, 1818 | chorale | Voix, Chœur, Flûte, Cordes, Nappe |
| 5 | Mon beau sapin | traditionnel | bal musette | Orgue, Cordes |
| 6 | Deck the Halls | traditionnel gallois | rave | Acide, Basse sub |
| 7 | We Wish You a Merry Christmas | traditionnel anglais | grand final | Quinte, Accord, Solo scie |
| 8 | Joyeux Noël ! | | le salut | Accord, Voix, Cloche |

Toutes ces mélodies sont du domaine public. Les arrangements sont ceux de la démo.

| Dubstep | Chorale | Rave |
|---|---|---|
| ![Air 3, en rose et noir](img/noel-wobble.png) | ![Air 4, en or et bleu](img/noel-choeur.png) | ![Air 6, en turquoise](img/noel-rave.png) |

## Ce que montre l'écran

- **Le moniteur** dessine l'onde que le Z80 vient de calculer, pas une animation.
- **Le père Noël** lève les bras en rythme.
- **Les haut-parleurs et les lumières** réagissent aux frappes de la batterie. Sur les plus fortes, l'image saute ou penche.
- **La neige** passe devant le décor sans l'abîmer : chacun des 32 flocons remet en place ce qu'il cachait.
- **Le traîneau** traverse le ciel, et le texte s'écrit lettre par lettre.

Les éclairs du ciel sont limités : jamais plus de trois par seconde.

## Comment ça tient

**Trois voies, quatre voix.** La mélodie est calculée point par point, comme dans le synthé. La deuxième voie joue la basse. La troisième joue la batterie et, dès qu'elle se tait, des accords en arpèges très rapides.

**Le temps est compté, pas mesuré.** Les interruptions sont coupées. Mais chaque morceau de programme a une durée connue : le CPC additionne ces durées, et sait toujours où il en est dans la musique.

**Une note n'attend pas.** Le CPC ne commence une onde que s'il a le temps de la finir avant la note suivante. Sinon, il dessine. Le calcul d'une première onde prend quelques millisecondes ; la basse et la batterie sont retardées d'autant, pour tomber avec la mélodie.

**L'image se fait dans les trous.** Entre deux ondes, le CPC avance de petits travaux à tour de rôle : la neige, le texte, le traîneau, les couleurs.

**La place.** La démo occupe les 16 Ko que le synthé n'employait pas :

| Contenu | Octets |
|---|---|
| Le programme | 4 700 |
| La partition : près de 2 000 notes et frappes | 3 600 |
| L'image, compressée (16 Ko à l'écran) | 3 300 |
| L'écran du synthé, pour y revenir | 1 600 |
| Tables, lettres et textes | 3 200 |

## Ce qui est vérifié

En simulation, avec `tools/test_noel.py` et `tools/test_ensemble.py` :

- **Le son :** 15 625 points par seconde du début à la fin, sans un seul en retard.
- **Le rythme :** chaque note, chaque basse et chaque frappe des huit airs est comparée à la partition. Une note s'entend 12 à 17 ms après l'instant écrit, 25 au pire.
- **L'image :** une dizaine de fois par seconde, l'écran entier est comparé, octet par octet, à ce qu'il doit montrer.
- **Le clavier par-dessus :** avec le vrai programme du Pro Micro, une note s'entend 14 à 16 ms après la touche, 38 au pire.
- **Dans Caprice32, avec les ROM d'origine :** les 40 premières secondes donnent exactement les mêmes écritures dans la puce, à la microseconde près. RETURN, ESPACE et ESC y marchent aussi.

**Elle n'a pas encore tourné sur un vrai CPC :** c'est à faire avec l'[essai n° 2](essai.md).
