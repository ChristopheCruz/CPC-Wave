# Essai n° 1 : le moteur sur un vrai CPC

Le 24 décembre 2026, sur un CPC 6128. Rien n'était à brancher : la disquette [serum-essai.dsk](serum-essai.dsk) joue six démos calculées d'avance.

**Résultat : les six sons jouent, et le vrai CPC sonne comme la simulation.**

![Le programme de l'essai n° 1](ecran.png)

## Ce que montre l'enregistrement

Une vidéo prise au téléphone, près du haut-parleur, comparée au son que calcule le simulateur :

| Mesure | Vrai CPC | Simulation |
|---|---|---|
| Sons reconnus | 6 sur 6 | |
| Tempo | le même | |
| Hauteur | 0,5 centième de demi-ton d'écart | |
| Ronronnement à 32 Hz, sur quatre notes tenues du son « Voix » | −29, −29, −11 et −37 dB | −30, −35, −15 et −34 dB |
| Saturation du haut-parleur | aucune | |

- **Le ronronnement n'est pas un défaut du CPC.** Il vient du calcul : le timbre changeait 32 fois par seconde, par petites marches. Le moteur actuel le change 35 à 110 fois par seconde, selon la note.
- **La touche S ne change pas le son.** Elle envoyait des impulsions sur le fil STROBE pendant que le CPC jouait. C'est ainsi que le synthé demande maintenant les notes au Pro Micro.

## Ce que cet essai ne prouvait pas

Rien n'écoutait au bout du fil STROBE : les impulsions partaient, mais personne n'a vérifié qu'elles arrivaient au Pro Micro. C'était l'objet de l'[essai n° 2](../essai.md#les-essais-précédents), réussi depuis.

Les sources de cette version sont dans l'historique du dépôt, à l'étiquette `essai-1`.
