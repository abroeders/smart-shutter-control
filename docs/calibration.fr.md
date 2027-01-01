<!-- source: 45b718bea4ad -->
# Étalonnage {#calibration}

## Pourquoi {#why}

La plupart des modules pour volets roulants ne connaissent que le temps de course entre les fins de course. À « 50 % », ils ont tourné pendant la moitié de ce temps, mais le volet roulant est alors **plus bas** qu'à mi-hauteur, pour trois raisons :

1. **Le rouleau s'épaissit.** Chaque rotation enroule une plus grande longueur de lame à mesure que le rouleau devient plus épais, de sorte que le volet roulant se déplace d'abord lentement, puis plus vite.
2. **Espaces entre les lames.** Depuis la position fermée, la première partie de la course ne fait qu'écarter les lames les unes des autres (la lumière passe à travers les fentes) avant que la lame finale ne se soulève de l'appui.
3. **Sens de déplacement.** Si le moteur est plus lent à la montée qu'à la descente, une même position du module correspond à une hauteur différente dans chaque sens.

Après l'étalonnage, l'entité cover et la carte de l'intégration indiquent la position **réelle** (la hauteur de l'ouverture sous la lame finale, en proportion de la fenêtre), et une cible de 50 % s'arrête à mi-chemin, quel que soit le sens d'arrivée. La pleine ouverture et la fermeture complète utilisent toujours les fins de course propres au module (ses microrupteurs) : l'intégration envoie la commande d'ouverture ou de fermeture du module (les flèches), et non la position 100 ou 0, de sorte que le module continue de tourner jusqu'à s'arrêter à sa fin de course, même si son estimation de temps de course a dérivé.

## Deux méthodes {#two-ways}

*Reconfigurer → Étalonner* au niveau du volet roulant propose :

- **Assistant :** déplace le volet roulant et demande des mesures (ci-dessous).
- **Modifier le tableau :** modifiez vous-même les points mesurés (voir [Modifier le tableau](#edit-the-table)).

![Menu Étalonner avec Assistant et Modifier le tableau](images/ha-cal-menu.png)

## L'assistant {#the-assistant}

Pour un [store vénitien](configuration.md#venetian-blinds), l'assistant saute l'étape 3 : il n'y a ni point de décollage
ni fente, et le tableau n'a pas de champs de fente.

*Reconfigurer → Étalonner → Assistant* au niveau du volet roulant. Munissez-vous d'un mètre ruban. La commande automatique de ce volet roulant est mise en pause pendant l'exécution de l'assistant. Il ne fonctionne pas en cas de tempête.

![L'assistant demande la hauteur de la fenêtre au démarrage](images/ha-cal-start.png)

1. **Hauteur de la fenêtre** en cm, ou en pouces avec les unités de mesure américaines (ou laissez vide et indiquez les ouvertures en % de la fenêtre). Les ouvertures sont ensuite mesurées dans la même unité, au quart de pouce près pour les pouces.
2. Le volet roulant se **ferme**.
3. **Point de décollage :** le volet roulant monte par pas de 2 % et demande *La lame finale a-t-elle quitté l'appui ?* jusqu'à ce que vous répondiez oui. Le pas juste avant correspond à la **fente** : tous les interstices sont ouverts, la lame finale toujours sur l'appui.

    ![Confirmation que la lame finale s'est soulevée](images/ha-cal-lift.png)

4. **Quatre points à la montée**, répartis sur la course au-dessus du point de décollage. À chaque point : mesurez l'ouverture sous la lame finale.

    ![Mesure d'une ouverture à un point d'étalonnage](images/ha-cal-measure.png)

5. Le volet roulant **s'ouvre complètement**, puis effectue les mêmes points **à la descente**.
6. **Résultat :** la position du module pour 50 % dans chaque sens, et la qualité d'ajustement du modèle. Une différence de plus d'environ 5 % entre les sens indique que le moteur est plus rapide dans un sens.

Avec un **capteur de puissance du moteur**, l'assistant détecte l'arrêt du moteur ; sans capteur, il mesure d'abord le **temps de course** (ouverture complète, puis fermeture complète) et attend le temps prévu pour chaque déplacement. Pendant cette attente, il interroge également le module sur sa position toutes les 5 secondes, afin de détecter l'arrivée d'un module qui ne remonterait pas sa position de lui-même, et l'assistant poursuit dès que la position est reçue.

### Exemple pratique {#worked-example}

La fenêtre de `cover.living_room` mesure 150 cm de haut. L'assistant ferme le volet roulant et le soulève par pas de 2 %. À 34 %, la lame finale a quitté l'appui, le point de décollage est donc 34 % et la **fente** est le pas précédent : 32 %. Les quatre points à la montée sont répartis sur la course au-dessus du point de décollage (66 %), à 15, 40, 65 et 90 % de celle-ci : positions du module 44, 60, 77 et 93. À chacune d'elles, vous mesurez l'ouverture sous la lame, par exemple 18 cm à 44 %, que vous saisissez sous la forme 18 (cm), soit environ 12 % de la fenêtre. À la descente, les mêmes positions sont mesurées à nouveau. Le résultat peut indiquer par exemple : *50 % est atteint à la position de module 66 à la montée et 71 à la descente*. Une consigne de 50 % envoie alors 66 quand le volet vient du bas et 71 quand il vient du haut.

**Interpréter le résultat.** Une différence d'environ 2 % ou moins entre les sens : vitesse équivalente. Plus de 5 % : le moteur est plus lent dans un sens, et le modèle le prend en compte ; vérifiez l'ajustement affiché pour chaque sens. L'ajustement est satisfaisant lorsqu'il reste dans les 3 % de la fenêtre.

**Ajouter un point d'étalonnage** déplace le volet roulant depuis la fermeture (↑) ou depuis l'ouverture (↓) jusqu'à une position du module que vous choisissez, puis demande l'ouverture. Utilisez cette option pour perfectionner une courbe sans tout mesurer à nouveau.

## Modifier le tableau {#edit-the-table}

*Reconfigurer → Étalonner → Modifier le tableau* affiche les points enregistrés sous forme d'une liste de lignes, prêtes à être modifiées, complétées ou supprimées. Utilisez-le pour corriger une valeur, saisir des mesures effectuées auparavant, ou appliquer le même étalonnage à une fenêtre identique.

![Points d'étalonnage dans le tableau](images/ha-cal-table.png)

| Position du module (%) | À la montée : ouverture (%) | À la descente : ouverture (%) |
|---|---|---|
| 34 | 9 | 1 |
| 53 | 30 | 22 |
| 73 | 60 | 53 |
| 92 | 90 | 86 |

- **Position du module :** la position signalée par le module (elle suit le temps de course).
- **À la montée / à la descente :** l'ouverture sous la lame finale en % de la fenêtre, mesurée lorsque le volet roulant venait du bas (montée) ou du haut (descente). Une cellule peut rester vide.
- **Fente à la montée / fente à la descente :** la position du module avec les espaces entre les lames ouverts et la lame finale encore sur l'appui (facultatif).

Les valeurs sont vérifiées lors de la validation (*Valider*) :

| Message | Signification |
|---|---|
| position du module hors limites / deux fois | une position du module doit être comprise entre 1 et 99 et n'apparaître qu'une fois |
| ouverture hors limites | une ouverture doit être comprise entre 0 et 100 (%) |
| trop peu de points | au moins deux points dans un sens sont nécessaires |
| l'ouverture diminue | dans un sens, l'ouverture ne peut pas diminuer lorsque la position du module augmente |

Au moins deux points dans un sens sont nécessaires ; un sens qui en compte moins utilise l'autre. Dans un même sens, l'ouverture ne peut pas diminuer lorsque la position du module augmente. Après *Valider*, vous voyez le résultat (la position du module pour 50 % et l'ajustement par sens) ; un nouveau clic sur *Valider* l'enregistre.

## Volets roulants qui n'atteignent jamais une extrémité {#shutters-that-never-reach-an-end}

Le module ne corrige son estimation de position qu'à une fin de course, et l'étalonnage associe des positions réelles
à des positions du module : une erreur d'estimation déplace le volet roulant du même écart. Un volet roulant qui
visite chaque jour une extrémité (fermé la nuit, ouvert le jour) reste précis. Une *Position minimale* et une
*Position maximale* ensemble peuvent supprimer les deux visites, par exemple 25 % et 80 %. La vitesse de dérive
dépend du module ; elle n'est pas mesurée ici.

L'intégration compte donc par volet roulant les mouvements sans extrémité (`moves_since_end` dans les attributs du
capteur *Raison*). Après *Course de référence après* mouvements (4 par défaut, 0 = jamais), le mouvement suivant va
d'abord à une extrémité, puis à sa position :

| Réglages | Ce qui se passe |
|---|---|
| minimum 0 %, maximum 100 % | rien : la nuit ferme complètement chaque jour, le compteur repart chaque jour |
| minimum 25 %, maximum 100 % | nuit : fermé d'abord, matin : complètement ouvert ; les deux extrémités chaque jour. Un jour avec beaucoup de mouvements de protection contre la chaleur, le cinquième mouvement passe d'abord par l'extrémité la plus proche |
| minimum 25 %, maximum 80 % | chaque nuit 80 → 0 → 25 % (fermé d'abord), donc le compteur repart chaque jour ; l'extrémité ouverte n'est jamais utilisée |
| minimum 25 %, maximum 80 %, contact de porte ouvert | l'extrémité fermée n'est pas autorisée et l'extrémité ouverte est exclue : pas de détour tant que la porte n'est pas fermée |

Un cover sans prise en charge d'ouverture et de fermeture fait le même détour avec `set_cover_position` 0 ou 100 ; cela
ne peut pas prouver que la fin de course a été atteinte. Un cover qui indique déjà l'extrémité à visiter n'y est pas
renvoyé.

## Le modèle {#the-model}

Pour chaque sens, l'ouverture réelle `o` découle de la position du module `m` sous la forme d'une fonction quadratique bornée, `o = a·m + b·m² − c`, ajustée sur vos points (le rouleau s'épaissit de façon linéaire à chaque tour ; `c` représente la zone des fentes). Lorsque cette fonction ne correspond pas à moins de 3 % de la fenêtre, une courbe monotone lisse passant par les points est utilisée à la place. Le capteur *Étalonnage* indique le modèle et l'ajustement par sens.

Pour envoyer une position réelle, l'intégration inverse la courbe correspondant au sens dans lequel le volet roulant va se déplacer, et choisit la position entière du module la plus proche. Elle mémorise cette commande : tant que le module reste sur cette position (à 1 près), le volet roulant affiche la position réelle qui a été envoyée, y compris après un redémarrage. Lorsque le volet roulant est déplacé ailleurs, la position réelle suit la courbe de la direction de ce déplacement ; un mouvement de moins de 3 points de module ne modifie pas le sens.
