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
4. Le CPC vérifie le troisième octet. S'il est juste, **une dernière impulsion** accuse réception.

Sans cet accusé, le Pro Micro redonne le même message au prochain échange. Une erreur ne perd donc rien : elle retarde de quelques millisecondes.

Un échange dure 1,7 ms. Un silence de plus de 240 µs en commence un nouveau.

## Les messages

| Octets | Sens |
|---|---|
| `0nnnnnnn gttvvvvv c` | la note n ; g : touche enfoncée ou non ; v : force ; t change à chaque nouvelle note |
| `1kkkkkkk valeur c` | un réglage |

`c` est un contrôle CRC-8 (polynôme `#07`, départ `#5A`).

Les réglages : 0 molette de hauteur (128 au centre), 1 modulation, 2 programme, 3 volume, 4 coupure, 5 résonance, 6 attaque, 7 relâche, 8 version de la carte.

**Le Pro Micro ne donne que le dernier état.** Si trois notes arrivent pendant un échange, seule la dernière est dite : rien ne s'accumule, même en jouant très vite. Une note passe toujours avant un réglage, et avant son propre relâchement.

## La rencontre

Le Pro Micro sert aussi à MIDITEST, qui attend des messages en série. Il choisit donc :

- **Seize impulsions régulières** (40 à 160 µs d'écart) : CPC-SERUM est là. Il prend la ligne BUSY et s'annonce d'abord, par sa version.
- **Aucune impulsion pendant 0,6 s :** il revient au mode de MIDITEST.

De temps en temps, le CPC envoie deux échanges complets sans regarder la réponse. Il retrouve ainsi un Pro Micro qu'on vient de brancher, ou de débrancher puis rebrancher. Quand le Pro Micro s'annonce, le CPC oublie la note d'avant : elle ne peut pas rester coincée.

## Ce qui est vérifié

En simulation, avec le vrai programme (`promicro/promicro-v2.0.hex`) dans une puce ATmega32U4 simulée :

- 12 parties au hasard, jusqu'à une note toutes les 2,5 ms : aucun message faux, le dernier état est toujours le bon ;
- 30 % d'échanges coupés en route : tout est redonné ;
- toute la chaîne, des octets MIDI au premier point de la note : une douzaine de millisecondes ;
- MIDITEST v1.2 : aucune différence avec la version 1.1 du programme.
