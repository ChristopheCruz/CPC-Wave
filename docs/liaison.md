# La liaison entre le Pro Micro et le CPC

## Le problème

Pendant qu'il joue, le CPC envoie un point à la puce sonore toutes les 64 µs. Il ne peut pas écouter en même temps une ligne série qui parle quand elle veut, comme le faisait MIDITEST.

**La solution : c'est le CPC qui demande.** Il baisse STROBE, le Pro Micro répond sur BUSY, un bit à la fois. Cette demande ne coûte aucun temps de calcul : le CPC écrit à l'adresse `#E6xx` au lieu de `#F6xx`, et la même instruction sert à la fois pour la puce et pour la prise imprimante.

| Fil | Prise imprimante | Pro Micro |
|---|---|---|
| STROBE, du CPC vers le Pro Micro | broche 1 | broche 2 |
| BUSY, du Pro Micro vers le CPC | broche 11 | TXO |

## Un échange

1. **Au repos**, BUSY est haut. S'il descend, c'est qu'une note attend : le CPC abandonne son calcul et vient la chercher.
2. **Première impulsion** sur STROBE. Le Pro Micro répond bas s'il a un message, haut sinon.
3. **Vingt-quatre impulsions**, une toutes les 64 µs : autant de bits, lus 40 µs après chaque impulsion.
4. Le CPC vérifie le troisième octet. S'il est juste, **une impulsion de plus** accuse réception.
5. **Une dernière impulsion, seulement si le CPC joue un son à accords.** Elle vient aussi après un échange où il n'y avait rien à dire.

Sans l'accusé, le Pro Micro redonne le même message au prochain échange. Une erreur ne perd donc rien : elle retarde de quelques millisecondes.

Un échange dure 1,7 ms. Un silence de plus de 240 µs en commence un nouveau.

## Les messages

| Octets | Sens |
|---|---|
| `0nnnnnnn gttvvvvv c` | la note n ; g : touche enfoncée ou non ; v : force ; t : compteur |
| `1kkkkkkk valeur c` | un réglage |

`c` est un contrôle CRC-8 (polynôme `#07`, départ `#5A`).

Les réglages : 0 molette de hauteur (128 au centre), 1 modulation, 2 programme, 3 volume, 4 coupure, 5 résonance, 6 attaque, 7 relâche, 8 version de la carte.

## Deux sortes de sons, deux façons de dire les notes

**Pour un son riche, une seule voix : le Pro Micro ne donne que le dernier état.** Si trois notes arrivent pendant un échange, seule la dernière est dite : rien ne s'accumule, même en jouant très vite. Une note passe toujours avant un réglage, et avant son propre relâchement.

Une note est nouvelle si son compteur **ou sa hauteur** a changé. Le compteur avance d'un cran à chaque note **dite**. Dans la version 2, il avançait à chaque note jouée : comme il n'a que deux bits, quatre notes arrivées entre deux messages le ramenaient à sa valeur de départ, et la dernière pouvait être ignorée.

**Pour un son à accords, chaque touche compte : elles sont dites une par une, dans l'ordre**, enfoncées et relâchées. Le CPC en prend jusqu'à six d'affilée avant de recalculer, pour que les notes d'un accord partent ensemble. La pédale est gérée par le Pro Micro : il garde les relâchements et les donne quand elle se lève.

**C'est le CPC qui annonce le genre du son**, par la dernière impulsion de l'échange. Après un changement de programme, le Pro Micro attend un échange à vide, le temps d'apprendre le genre du nouveau son. Les notes jouées entre-temps attendent leur tour, puis partent de la bonne façon.

## La rencontre

Le Pro Micro sert aussi à MIDITEST, qui attend des messages en série. Il choisit donc :

- **Seize impulsions régulières** (40 à 160 µs d'écart) : le synthé est là. Le Pro Micro prend la ligne BUSY et s'annonce d'abord, par sa version.
- **Aucune impulsion pendant 0,6 s :** il revient au mode de MIDITEST.

De temps en temps, le CPC envoie deux échanges complets sans regarder la réponse. Il retrouve ainsi un Pro Micro qu'on vient de brancher, ou de débrancher puis rebrancher. Quand le Pro Micro s'annonce, le CPC oublie les notes d'avant : elles ne peuvent pas rester coincées.

La version annoncée est la 3. Avec un Pro Micro resté à la version 2, le synthé marche, mais un son à accords ne joue qu'une voix.

## Ce qui est vérifié

En simulation, avec le vrai programme (`promicro/promicro-v3.0.hex`) dans une puce ATmega32U4 simulée :

- **Son riche :** douze parties au hasard, jusqu'à une note toutes les 2,5 ms. Aucun message faux, le dernier état est toujours le bon.
- **Accords :** toutes les touches sont dites, dans l'ordre, pédale comprise, même après une demi-seconde sans réponse du CPC.
- **30 % d'échanges coupés en route :** tout est redonné.
- **Toute la chaîne**, des octets MIDI au premier point de la note : 11 à 14 ms pour un son riche, 3 à 5 ms pour un accord (valeurs médianes, selon la vitesse du jeu).
- **Les 128 programmes** suivis aussitôt d'un accord : rien de perdu.
- **MIDITEST :** les mêmes notes et les mêmes programmes, dans le même ordre, qu'avec la version 1.1 du programme.

La version 2 a été essayée sur un vrai CPC ([essai n° 2](essai.md#les-essais-précédents)). La version 3 attend l'[essai n° 3](essai.md).
