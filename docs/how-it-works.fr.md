<!-- source: 913369877a87 -->
# Fonctionnement {#how-it-works}

Chaque minute, et chaque fois qu'une entrée change, l'intégration détermine pour chaque volet roulant où il doit se trouver,
et ne le déplace que lorsque cette position change.

## Règles et priorités {#rules-and-priorities}

Chaque règle peut proposer une position. La première proposition par ordre de priorité l'emporte ; des *plafonds* (*caps*) peuvent la réduire ; une proposition
*définitive* n'est pas modifiée par les règles inférieures.

| Priorité | Règle | Propose |
|---|---|---|
| 10 | tempête | complètement ouvert ou complètement fermé (définitif) |
| 11 | gel | ne pas bouger (définitif) |
| 12 | verrouillage | maintenir, complètement ouvert ou complètement fermé, selon la consigne d'une automatisation (définitif) |
| 15 | limites de température | fermé au-dessus de *Fermer au-dessus de* ou en dessous de *Fermer en dessous de* (définitif) |
| 20 | pause manuelle | laisse le volet roulant là où il a été placé (définitif) |
| 30 | grasse matinée | fermé pendant les phases de fente et de jour |
| 40 | protection contre la chaleur | au maximum la position de protection contre la chaleur (plafond / cap) |
| 41 | protection anti-éblouissement | au maximum la position anti-éblouissement (plafond / cap) |
| 50 | hiver | fermé toute la journée en cas de grand froid ; au crépuscule, ne jamais relever un volet fermé (plafond / cap) |
| 60 | programme | la position de la phase actuelle |

Lorsque l'interrupteur *Commande automatique (tous les volets roulants)* est désactivé, aucune règle n'est consultée (y compris la tempête) : la
*Raison* est *Commande automatique en pause* et rien ne bouge de soi-même.

Ensuite, la **position maximale** limite chaque consigne automatique (sauf la fermeture complète). Le capteur
*Raison* indique quelle règle a prévalu ; son attribut `decision` détaille ce que **chaque** règle a proposé, par ordre de priorité :
la position qu'elle a proposée (`target`, `cap` ou `final`), si celle-ci a prévalu (`applied`), ou la raison pour laquelle elle
n'a rien proposé (`why` avec `values`), par exemple :

```yaml
- {rule: heat, priority: 40, result: none, why: too_cold, values: {outdoor: 9.5, limit: 22}}
- {rule: glare, priority: 41, result: cap, position: 40, applied: true, why: bright,
   values: {factor: 100, limit: 55}}
```

Codes : `off`, `night`, `below_horizon`, `above_overhang`, `not_facing` (le soleil n'est pas devant la
fenêtre), `not_sunny`, `too_cold`, `waiting` / `leaving` (secondes avant la fin du délai), `bright` /
`not_bright` (facteur solaire par rapport à *Éblouissement à partir de*), `not_day`, `phase`, `calm`, `no_frost`, `within_limits`,
`no_pause`, `not_cold`, `locked` / `unlocked` (la règle de verrouillage), et pour les planchers liés aux portes/fenêtres (listés sous
`contacts`, avant toutes les règles) `opened`, `opened_hold`, `tilted`, `tilted_hold` et `contacts_closed`. La carte affiche cette liste sous **Pourquoi ?**. Cet attribut n'est pas enregistré dans
l'historique (il change à chaque évaluation).

![Une carte de volet roulant avec sa liste de décisions ouverte : la protection contre la chaleur plafonne les 100 % de la journée à 30 %](images/card-why.png)

**Ne bouge que lors des changements.** La consigne du programme est transmise au début d'une phase, lorsqu'un réglage change, ou lorsqu'une
règle de priorité plus élevée prend fin. Un volet roulant déplacé au milieu d'une phase reste à sa place jusqu'à la phase suivante.

### Quelle règle l'emporte (exemples) {#which-rule-wins-examples}

Les règles sont consultées de haut en bas ; la première disposant d'une consigne décide, les plafonds ne font que la réduire. `cover.living_room`
a une *Position maximale* de 100 %, une *Position de protection contre la chaleur* de 30 % et une *Position anti-éblouissement* de 40 %. Le soir à 22:00 correspond à la nuit
(cible 0 %), la phase de jour demande 100 %.

| Situation | Propositions | Résultat | *Raison* |
|---|---|---|---|
| Jour, ensoleillé et 30 °C, soleil sur la fenêtre | chaleur : plafond 30 %, programme : 100 % | 30 % | protection contre la chaleur |
| Même situation, avec soleil vif (éblouissement 40 %) | plafond chaleur 30 %, plafond éblouissement 40 % | 30 % : le plafond le plus bas | protection contre la chaleur |
| Même situation, avec tempête (mode *Extrémité la plus proche*) | tempête (définitif) : les autres demandent 30 %, en dessous de 50 → extrémité fermée | 0 % | tempête |
| Tempête, et les autres demandent 100 % (pas de soleil) | tempête : 100 est au moins 50 → extrémité ouverte | 100 % | tempête |
| Vous appuyez sur l'interrupteur mural à 10:00 au milieu d'une phase de chaleur | pause manuelle (définitif) | reste là où vous l'avez mis jusqu'à la phase suivante | manuel |
| 10:00, verrouillage *Forcer l'ouverture* défini par une automatisation, ensoleillé et chaud | verrouillage (définitif) | 100 % | verrouillé |
| Même verrouillage, et gel | gel (définitif, intervient en premier) | pas déplacé | gel |
| Fermer en dessous de 5 °C, extérieur à 3 °C, vous ouvrez le volet roulant à la main | limites de température (15) avant manuel (20) | refermé en quelques secondes | limite de froid |
| Jour, pas de soleil, 15 °C, grasse matinée active | grasse matinée 0 % | 0 % jusqu'à l'heure de fin de grasse matinée | grasse matinée |
| Jour, plafond chaleur 30 %, *Position maximale* 80 % | plafond chaleur 30 % ; le maximum ne limite que vers le haut | 30 % | protection contre la chaleur |
| Le jour demande 100 %, *Position maximale* 80 % | programme 100 % | 80 % | programme |
| Nuit, *Position minimale* 25 % | programme 0 % | 25 %, après fermeture complète d'abord | programme |
| *Fermer au-dessus de* atteint, *Chaleur : fermé signifie* = *Fente* | limite de température (définitif), fente | la fente | limite de chaleur |
| Porte ouverte, *Position anti-enfermement* 100 %, plafond chaleur 30 % | plancher après les règles | 100 % | protection anti-enfermement |
| Fenêtre basculée, *Position d'aération* 50 %, plafond chaleur 30 % | le plancher après les règles relève de 30 → 50 | 50 % | aération |

Un plancher issu d'un contact ne fait que **relever** : avec le volet roulant à 30 % et une position d'aération de 20 %, rien
ne bouge. Un plafond ne fait que baisser : un volet roulant déjà à 20 % n'est pas relevé à 30 % par la protection contre la chaleur.

```mermaid
flowchart LR
  I["entrées : heure, soleil, PV ou lux, températures, vent"] --> R["règles par priorité"]
  R --> L["position minimale et maximale"]
  L --> C["étalonnage : réelle → position du module"]
  C --> M["cover.set_cover_position, uniquement lorsque la consigne change ;<br/>pleine ouverture/fermeture par cover.open_cover / close_cover"]
```

## La journée d'un volet roulant {#the-day-of-a-shutter}

```mermaid
stateDiagram-v2
    [*] --> Nuit
    Nuit --> Fente: heure de fente (semaine ou week-end)
    Fente --> Jour: heure d'ouverture
    Nuit --> Jour: heure d'ouverture (sans phase de fente)
    Jour --> Crépuscule: coucher du soleil + minutes du crépuscule
    Crépuscule --> Nuit: coucher du soleil + minutes de fermeture, entre pas avant / pas après
    Jour --> Nuit: (sans phase de crépuscule)
```

Les jours de week-end et les jours fériés utilisent les horaires de week-end. Avec *Pas avant le lever du soleil*, le matin attend le soleil.
Le lever et le coucher du soleil sont calculés à partir de vos coordonnées dans Home Assistant.

### Seuil de lumière du jour {#daylight-gate}

Avec le [seuil de lumière du jour](configuration.md#daylight-gate), les transitions du matin, du crépuscule et de la nuit attendent le
niveau de luminosité d'un capteur extérieur. L'heure programmée est le moment le plus tôt ; le changement a lieu lorsque le niveau
s'est maintenu pendant la durée requise, et au plus tard à *Ouvrir au plus tard* ou *Fermer pas après*.

```mermaid
stateDiagram-v2
    [*] --> En_attente: heure programmée atteinte
    En_attente --> Déclenché: niveau maintenu pendant la durée requise
    En_attente --> Repli: heure limite atteinte
    Déclenché --> [*]: jour suivant
    Repli --> [*]: jour suivant
```

Une fois déclenché, un changement reste validé pour cette journée : le niveau de lumière n'est plus pris en compte. Sans capteur de lumière,
en cas de capteur illisible à l'heure limite, ou lorsque le seuil est désactivé, le programme se déroule comme d'habitude.

### Position de nuit et course de référence {#night-position-and-reference-run}

La phase de nuit va à la *Position de nuit* (0 % = fermé), à la fente avec *Fente de nuit*, ou à la *Position minimale* quand
celle-ci est plus haute. Au-dessus de 0 %, le volet roulant se ferme d'abord complètement (*d'abord fermé*), de sorte que le module corrige son estimation de
position chaque nuit.

Un module exécute les positions intermédiaires avec sa propre estimation du temps de course et ne la corrige qu'à une extrémité.
L'intégration compte les commandes de position depuis que le volet roulant a atteint une extrémité pour la dernière fois (y compris à la main, ou par les
boutons du module). Après *Course de référence après* mouvements (4 par défaut), le mouvement automatique suivant va d'abord à
une extrémité puis à sa position. L'extrémité est celle du trajet le plus court ; l'extrémité ouverte est écartée sous une
*Position maximale* de 100 % (quelque chose peut bloquer le volet roulant), l'extrémité fermée tant qu'un contact de porte ou de fenêtre basculée
le maintient en haut. Pas pendant le gel, une pause manuelle, un verrouillage `hold` ou l'étalonnage ; une tempête va de toute façon à une
extrémité. Le capteur *Motif* de la carte affiche `reference_run` tant qu'une course est en cours. Voir
[Volets roulants qui n'atteignent jamais une extrémité](calibration.md#shutters-that-never-reach-an-end).

## Soleil sur la fenêtre {#sun-on-the-window}

L'intégration calcule la position du soleil (algorithme de la NOAA, précision d'environ 0,1°) et l'angle d'incidence `i`
entre le soleil et la normale extérieure de la fenêtre :

```
cos i = sin α · cos β + cos α · sin β · cos(γ − A)
```

avec la hauteur du soleil `α`, l'azimut du soleil `γ`, l'orientation de la fenêtre `A` et l'inclinaison de la fenêtre `β`. Le soleil est **sur la
fenêtre** lorsqu'il est au-dessus de l'horizon, entre la hauteur minimale et maximale du soleil pour ce volet roulant, et
que `i` est inférieur au plus grand angle d'incidence (85°).

**Horizon.** Les bâtiments et les arbres masquent un soleil bas à des hauteurs différentes selon la direction. Appuyez sur le
bouton *Le soleil a quitté la fenêtre* (sur l'appareil du volet roulant, ou dans la carte lorsque la protection contre la chaleur ou l'éblouissement a abaissé le volet) au
moment où le soleil disparaît derrière un obstacle : la direction et la hauteur actuelles du soleil deviennent un point de
l'horizon de la fenêtre, et le soleil quitte immédiatement la fenêtre. Un point situé à moins de 3° de direction remplace un point
plus ancien. Entre les points, l'horizon est interpolé ; les points extrêmes restent valables 15° plus loin ; ailleurs, seule la
*Hauteur minimale du soleil* s'applique. La valeur la plus élevée des deux est retenue. Consultez et modifiez les points sous
*Reconfigurer → Horizon*.

## Y a-t-il du soleil ? {#is-it-sunny}

Le contrôleur de base utilise **une seule** source d'ensoleillement : la puissance PV ou des capteurs de lumière (lux), jamais les deux.

Toutes deux sont une mesure directe de l'ensoleillement, mais leur valeur par ciel dégagé dépend des panneaux ou de l'emplacement du
capteur. L'intégration **l'apprend** : le ciel est divisé en cellules selon la position du soleil (10° × 5°), et pour
chaque cellule, elle conserve la valeur journalière haute (95e percentile) des 30 derniers jours. Le **facteur solaire** est la
valeur actuelle en proportion de cette référence. Ensoleillé à partir de 60 %, fin d'ensoleillement en dessous de 45 %.

Tant qu'une cellule n'a pas 7 jours d'historique :

| Source d'ensoleillement | Alors |
|---|---|
| Puissance PV | une courbe approximative par ciel dégagé basée sur la puissance crête PV, si elle est renseignée |
| Capteurs de lumière | ensoleillé à partir d'une limite fixe (30 000 lx), non ensoleillé en dessous de 80 % de celle-ci |

La courbe approximative PV utilise l'angle d'incidence du soleil sur les panneaux (*Inclinaison des panneaux* et *Orientation des panneaux*), de sorte qu'un
soleil d'hiver bas sur des panneaux inclinés est censé produire bien plus que sur des panneaux à plat. Elle ne modélise que la lumière directe du
soleil ; lorsque le soleil est bas, la majeure partie de la puissance PV provient de la lumière diffuse, ainsi la courbe ne descend jamais en dessous de sa valeur pour des panneaux
à plat avec un soleil à **10°**. Tant que la référence est récente, l'état de l'entité météo intervient : en dessous de
10°, c'est lui qui décide (`sunny` ou `partlycloudy` : ensoleillé), et à partir de 10°, un ciel qui n'est pas ensoleillé (`cloudy`, `rainy`,
`fog`, …) oppose son veto à un soleil vif. Le facteur est toujours affiché ; `source` vaut alors `pv_peak_weather`. Une journée grise
ne compte donc pas comme un soleil vif. Les attributs `learned_days` et `learned_days_needed` du facteur solaire
indiquent à quel point la cellule actuelle est apprise.

Sans valeurs (ou sans source d'ensoleillement), l'intégration utilise l'état de l'entité météo, et sinon uniquement la géométrie.

### Apprentissage (les premières semaines) {#learning-the-first-weeks}

L'intégration **s'entraîne elle-même** sur votre installation : elle ne sait pas à l'avance quelle puissance PV ou luminosité
vos capteurs fournissent par ciel dégagé. Elle l'apprend à partir des valeurs observées, pour chaque cellule du ciel.

- Une cellule est jugée fiable après **7 jours** de données. Une cellule ne reçoit des données que lorsque le soleil s'y trouve, de sorte que les cellules de midi
  sont apprises en premier, celles du petit matin et de la fin de soirée plus tard, et les positions du soleil d'une
  autre saison seulement lors de cette saison : l'apprentissage se poursuit tout au long de l'année.
- Chaque cellule conserve les **30 derniers jours**, de sorte que la référence suit les saisons, l'encrassement ou le nettoyage des panneaux, un arbre
  qui a poussé ou a été abattu, ou des panneaux supplémentaires.
- Tant qu'une cellule n'est pas apprise, l'intégration utilise la courbe approximative issue de la *Puissance crête PV* (ou la limite fixe en lux)
  et, à partir de 10°, l'état de l'entité météo (voir ci-dessus). Le capteur *Facteur solaire* indique la source : l'attribut
  `source` vaut `pv_peak` ou `pv_peak_weather` (capteurs de lumière : `lux_limit`) pendant l'apprentissage, puis `learned` (capteurs de
  lumière : `lux_learned`) après ; `learned_days` et `learned_days_needed` indiquent la progression de la cellule actuelle.
- La température extérieure moyenne sur 24 heures du mode hiver commence dès l'installation : le premier jour, elle couvre les
  heures écoulées depuis celle-ci.

Ce qu'il convient de faire pendant l'apprentissage :

- Renseignez la *Puissance crête PV* des panneaux (voir [Configuration](configuration.md#sources)), l'*Inclinaison des panneaux*
  et l'*Orientation des panneaux*, ainsi qu'une entité météo : plus la courbe approximative est fidèle, meilleurs seront les débuts.
- Ne modifiez pas *Ensoleillé à partir de* ou *Éblouissement à partir de* d'après les observations de la première semaine : réévaluez ces réglages une fois que `source` affiche
  `learned` pour les périodes utiles de la journée.
- Rien n'est perdu lors d'une mise à jour ou d'un redémarrage : les valeurs apprises sont enregistrées. Supprimer le contrôleur de base
  réinitialise l'apprentissage.

Exemple : installée le 1er mars, `cover.living_room` fait face au sud. Les cellules autour de midi atteignent leurs 7 jours vers
le 8 mars. Une cellule matinale traversée par le soleil pendant une demi-heure par jour de beau temps dispose également de 7 jours de données
à cette date. L'intégration compte les jours avec des données, et non les jours ensoleillés : les journées grises n'abaissent pratiquement pas la référence, car
il s'agit de la valeur haute (95e percentile) des jours. Une cellule apprise lors d'une semaine sans ciel dégagé démarre trop
bas et se corrige dès les prochains jours ensoleillés. Au printemps, le soleil monte plus haut chaque semaine : en mai, le
soleil de midi occupe des cellules jamais atteintes en mars, qui s'apprennent alors en mai.

**Capteurs de lumière :** le capteur le plus élevé du contrôleur de base compte. Un volet roulant peut disposer de son propre
**capteur de lumière de façade** ; ce capteur décide alors pour ce volet, avec sa propre référence apprise. De nombreux
détecteurs de mouvement ne mesurent que jusqu'à quelques milliers de lux et ne peuvent distinguer le soleil d'un nuage lumineux : la page des sources
indique la valeur maximale de chaque capteur au cours des 30 derniers jours.

### Facteur solaire et seuil d'éblouissement : exemples {#sun-factor-and-glare-threshold-examples}

**Référence apprise (PV).** `sensor.pv_power` a atteint 4 000 W lors des journées les plus claires autour de cette position du soleil
(la référence). Alors :

| `sensor.pv_power` | Facteur solaire | Ensoleillé ? |
|---|---|---|
| 1 600 W | 40 % | non |
| 2 400 W | 60 % | oui, à partir d'ici |
| 2 000 W | 50 % | toujours oui (l'état ensoleillé est maintenu jusqu'à 45 %) |
| 1 700 W | 42 % | non, en dessous de 45 % (1 800 W) |
| 2 800 W | 70 % | oui ; avec *Éblouissement à partir de* 70 %, la protection anti-éblouissement démarre |
| 2 200 W | 55 % | toujours éblouissement (elle persiste jusqu'à 15 points sous *Éblouissement à partir de*) |
| 2 000 W | 50 % | fin de l'éblouissement |

**Référence récente, puissance crête PV.** Avec 5 kWc, des panneaux inclinés à 35° orientés au sud et le soleil à une hauteur de 55° plein
sud, le soleil frappe perpendiculairement les panneaux : la courbe approximative prévoit 0,8 × 5 000 W = 4 000 W. Ensoleillé à partir de
2 400 W. Un ciel gris indiqué par l'entité météo oppose toujours son veto à partir de 10° de hauteur.

**Référence récente, capteur de lumière.** Une limite fixe de 30 000 lx correspond à une référence de 50 000 lx. 35 000 lx correspond à
70 %, ce qui atteint tout juste *Éblouissement à partir de* 70 % ; ensoleillé à partir de 30 000 lx, non ensoleillé en dessous de 24 000 lx.

Augmentez *Éblouissement à partir de* (80 %) si le volet roulant s'abaisse pour une luminosité qui ne vous dérange pas ; diminuez-le (50 %) pour réagir
plus tôt.

## Protection contre la chaleur {#heat-protection}

Lorsque le soleil éclaire la fenêtre, qu'il fait ensoleillé et qu'il fait chaud (température extérieure ou de la pièce égale ou supérieure à la
limite), le volet roulant descend à sa position de protection contre la chaleur au bout de 5 minutes. Il remonte 20 minutes après
la fin de l'une de ces conditions, ou immédiatement dès que le soleil ne donne plus sur la fenêtre. Le passage de nuages passagers ne provoque pas d'allers-retours.

La protection contre la chaleur s'active également lorsque ni la température extérieure ni celle de la pièce ne sont disponibles (la situation est alors considérée comme chaude).
Après un redémarrage, un volet roulant dont les conditions sont déjà réunies se place immédiatement en position de protection contre la chaleur, sans attendre les 5 minutes.
La pause manuelle, la grasse matinée et le verrouillage sont conservés après un redémarrage.

**Jour chaud.** Avec une entité météo, l'intégration relève le maximum prévu aujourd'hui dans ses prévisions quotidiennes au démarrage
(ainsi que dès que l'entité météo devient disponible) et toutes les 30 minutes. Lorsqu'il atteint *Jour chaud à partir de (prévision)* (28 °C ; un volet roulant peut utiliser sa propre valeur),
la protection contre la chaleur n'attend plus la température extérieure ou de la pièce : lors d'une telle journée, le volet descend dès
que le soleil donne sur la fenêtre et qu'il fait ensoleillé, après le même délai de 5 minutes, même par une matinée fraîche. Laisser ce champ vide
dans les options de base désactive cette fonction ; sans entité météo ou prévisions quotidiennes, rien ne change.

**Position d'ombrage suivant le soleil.** Avec *Bas de la fenêtre au-dessus du sol*, *Hauteur de la fenêtre* (ou
celle de l'étalonnage) et *Soleil dans la pièce* renseignés, la protection contre la chaleur et l'éblouissement n'abaisse le volet roulant que dans la mesure nécessaire
pour contenir le soleil direct dans cette profondeur au sol. Pour une fenêtre verticale, avec la hauteur du soleil `e` et `γ`
l'angle horizontal du soleil par rapport à la normale de la fenêtre, l'angle de profil est `tan φ = tan e / cos γ` ; la lumière passant par
le haut d'une ouverture `o` au-dessus du bord inférieur du verre `s` pénètre de `(s + o) / tan φ` dans la pièce, d'où

```
o = depth · tan φ − s          position = 100 · o / window height
```

La position est arrondie à l'inférieur à 10 %, jamais plus bas que la *Position de protection contre la chaleur* / *Position anti-éblouissement* fixe, et
ne change au plus qu'une fois toutes les 15 minutes. Un soleil d'été haut laisse ainsi la majeure partie de la fenêtre ouverte ; un soleil bas la ferme
jusqu'à la position fixe. Une fenêtre inclinée conserve la position fixe. *Soleil sur la fenêtre* indique la position calculée
sous l'attribut `shading_from_depth`.

## Protection anti-éblouissement {#glare-protection}

La protection contre la chaleur exige des températures élevées ; un soleil d'hiver bas peut éblouir lors d'une journée froide. La **protection anti-éblouissement** (interrupteur par
volet roulant, désactivé par défaut) abaisse le volet roulant à sa **position anti-éblouissement** au bout de 5 minutes lorsque :

- le soleil donne sur **cette fenêtre** (mêmes orientation, inclinaison de fenêtre, plus grand angle d'incidence et hauteurs
  de soleil que pour la protection contre la chaleur), de sorte qu'une fenêtre au nord ne réagit jamais à un soleil au sud ;
- le soleil est **vif** : le facteur solaire (puissance PV ou lumière en proportion de sa valeur par ciel dégagé, ou facteur propre
  au capteur de lumière de façade) est égal ou supérieur à *Éblouissement à partir de* (70 %). Sans facteur solaire, *Ensoleillé* décide ;
- il s'agit de la phase de **jour** du programme (ni fente, ni crépuscule, ni nuit).

Elle ne prend pas en compte la température et s'applique aussi en hiver. Une fois descendu, le volet reste en place jusqu'à ce que le facteur solaire descende 15
points en dessous d'*Éblouissement à partir de* ; il remonte 20 minutes après la fin d'une condition, ou immédiatement dès que le soleil quitte
la fenêtre ou que la phase de jour prend fin. Si la protection contre la chaleur est également active, la position la plus basse l'emporte.

## Commande manuelle {#manual-operation}

Tout changement de position non commandé par l'intégration est considéré comme **manuel** : un interrupteur mural, une télécommande, l'application du module, ou
les entités volet roulant et *Ouverture* de l'intégration elle-même. Avec un capteur de puissance du moteur, un déplacement manuel est détecté en l'espace d'une
seconde. Cela s'applique également pendant que l'intégration déplace elle-même le volet roulant : appuyer sur l'interrupteur dans le sens opposé
à un déplacement automatique, ou l'arrêter à mi-course (avec un capteur de puissance), compte comme une commande manuelle, et l'intégration
ne renvoie pas sa position. Dès lors :

| Après une action manuelle | Effet |
|---|---|
| pause jusqu'à la phase suivante (par défaut) | la commande automatique laisse le volet roulant tranquille jusqu'au prochain changement de phase |
| pause pendant un moment | … pendant la durée de *Pause après une action manuelle* (120 min) |
| ignorer | aucune pause |

La commande automatique **reprend** :
- lorsque la pause se termine (le volet roulant se déplace alors vers la position souhaitée) ;
- avec le bouton *Reprendre la commande automatique*, ou en activant l'interrupteur *Commande automatique* : le volet roulant bouge immédiatement ;
- lorsque vous déplacez manuellement le volet roulant à la position que la commande automatique souhaitait de toute façon.

Une action manuelle met également fin à la grasse matinée. La tempête reste active pendant une pause, tout comme les limites de température (qui interviennent
avant la pause).

**Exemples** pour `cover.living_room`, avec le réglage par défaut *pause jusqu'à la phase suivante*. La phase de jour commence à
07:00, le crépuscule à 20:00 :

| Heure | Ce qui se passe | Résultat |
|---|---|---|
| 09:00 | vous fermez le volet roulant à l'interrupteur mural | en pause ; la protection contre la chaleur et le programme le laissent tranquille |
| 15:00 | toujours en pause, le soleil est sur la fenêtre et il fait 30 °C | reste fermé ; pas de déplacement pour la chaleur |
| 20:00 | la phase du crépuscule commence | fin de la pause ; le volet roulant se déplace vers la position du crépuscule |

Avec *pause pendant un moment* (120 min), la même action sur l'interrupteur à 09:00 redonne le contrôle à 11:00 : le volet roulant se
déplace alors vers la position souhaitée. Avec *ignorer*, il n'y a aucune pause : l'évaluation suivante (en quelques secondes) renvoie
la position demandée, de sorte que le volet roulant revient presque immédiatement en arrière. Utilisez cette option si vous souhaitez que l'interrupteur mural ne serve
qu'à un ajustement temporaire sans contourner la commande automatique.

Si à 09:00 la position souhaitée est 100 % et que vous ouvrez manuellement le volet roulant à 100 %, la pause prend fin immédiatement
(vous avez exécuté ce que la commande automatique souhaitait).

## Verrouillages {#locks}

Une automatisation peut verrouiller un volet roulant à l'aide de l'[action](actions.md) `smart_shutter_control.set_lock`, ou vous pouvez
définir le sélecteur *Verrouillage* du volet roulant. Le verrouillage est une règle à part entière et, tant qu'il est actif, il prime sur
toutes les règles situées en dessous de lui. Les modes :

| Mode | Le volet roulant |
|---|---|
| *Maintenir* | n'est pas déplacé par l'intégration ; il reste là où il est |
| *Forcer l'ouverture* | s'ouvre complètement (100 %), y compris au-dessus de la *Position maximale* : un ordre explicite, comme une action manuelle |
| *Forcer la fermeture* | se ferme complètement (0 %) |
| *Aucun* | n'est pas verrouillé |

**Ordre de priorité.** La tempête intervient d'abord, puis le gel, puis le verrouillage : en cas de tempête, le volet roulant se place en position de tempête
et en cas de gel, il n'est pas déplacé, quoi qu'indique le verrouillage ; le verrouillage s'applique à nouveau une fois ces événements terminés. Les limites de température,
la pause manuelle, la grasse matinée, la protection contre la chaleur et l'éblouissement, l'hiver et le programme ne sont pas appliqués tant que le
verrouillage est actif.

**Planchers pour portes et fenêtres.** Les planchers de protection anti-enfermement et d'aération s'appliquent après les règles (voir ci-dessous) : un volet roulant en
mode *Forcer la fermeture* est tout de même relevé à sa position anti-enfermement ou d'aération tant que la porte est ouverte ou la fenêtre
basculée, puis se referme ensuite. La *Raison* affiche alors *Protection anti-enfermement* ou *Aération*.

**Fin d'un verrouillage.**

- Sa durée s'est écoulée (un verrouillage défini sans durée persiste jusqu'à ce qu'on y mette fin).
- L'action exécutée avec le mode *Aucun*, ou le sélecteur réglé sur *Aucun*.
- Toute action manuelle sur ce volet roulant (interrupteur mural, télécommande, application, ou les entités volet roulant ou ouverture propres à l'intégration) : le verrouillage prend fin et le [fonctionnement manuel](#manual-operation) habituel s'applique.
- Le bouton *Reprendre la commande automatique*, qui met également fin à une pause manuelle.

Lorsqu'un verrouillage prend fin, le volet roulant se déplace vers la position requise par la commande automatique. Un nouveau verrouillage remplace celui en
cours, avec son mode et son heure de fin. Si l'interrupteur *Commande automatique* du volet roulant est désactivé, ou si *Commande automatique
(tous les volets roulants)* est désactivé, rien ne bouge ; le verrouillage est conservé et s'appliquera de nouveau dès que la commande automatique sera réactivée, sauf s'il
a expiré. Un verrouillage et son heure de fin sont préservés lors d'un redémarrage. Pendant que l'assistant d'étalonnage s'exécute, le verrouillage reste en attente.

Le capteur *Raison* affiche *Verrouillé*, et la trace de décision indique le mode appliqué.

**Exemples.** `cover.living_room` dispose d'un programme quotidien et de la protection contre la chaleur :

| L'automatisation définit | À 14:00, ensoleillé et 30 °C | Résultat |
|---|---|---|
| `hold`, 120 minutes, à 13:00 | la protection contre la chaleur demande 30 % | le volet roulant reste où il est jusqu'à 15:00 ; ensuite il se déplace à 30 % |
| `force_open`, sans durée | devrait descendre | 100 % jusqu'à ce que le verrouillage soit réglé sur `none` |
| `force_closed` pendant 60 minutes (film) | – | 0 % jusqu'à la fin de l'heure ; puis ce que demandent les règles |
| `hold`, puis vous appuyez sur l'interrupteur mural | – | le verrouillage prend fin ; la pause manuelle habituelle suit |
| `hold` alors que le vent dépasse la limite | la tempête décide | le volet roulant prend la position de tempête ; le maintien s'applique à nouveau après la tempête |

## Protection anti-enfermement et aération {#lockout-and-ventilation}

Un contact ouvert relève immédiatement le volet roulant à sa position anti-enfermement et l'y maintient tant que la porte ou la
fenêtre est ouverte. Une pause manuelle en cours prend fin, mais un déplacement manuel effectué pendant l'ouverture est respecté. En cas de tempête, le
plancher anti-enfermement impose la pleine ouverture, et peut aller au-delà de la position maximale. En cas d'ouverture et d'oscillo-battant simultanés, le
plancher anti-enfermement est utilisé.

Un contact basculé maintient le volet roulant à la position d'aération, ou à la fente lorsque *Position d'aération*
est vide. L'aération relève du confort : la position maximale et la tempête continuent de s'appliquer.

Rien ne bouge en cas de gel (le volet roulant peut être pris par le gel), pendant l'étalonnage, avec l'interrupteur *Commande automatique*
du volet roulant désactivé ou avec l'ensemble de l'intégration en pause. Un contact indisponible (`unavailable`) conserve son dernier état.

Lorsqu'un contact se ferme, le plancher se prolonge pendant une minute afin qu'un bref aller-retour ne fasse pas bouger le volet.
Après ce délai, le volet roulant se déplace vers la position demandée par les règles. La *Raison* affiche *Protection anti-enfermement* ou
*Aération* tant que le contact relève ou maintient le volet.

**Exemples.** `cover.living_room` est configuré avec une *Position anti-enfermement* de 100 %, une *Position d'aération* de 30 %, une *Position maximale* de 80 %,
et le programme l'a fermé (0 %) pour la nuit. `binary_sensor.terrace_door` est le contact ouvert,
`binary_sensor.kitchen_window` le contact basculé :

| Moment | Résultat |
|---|---|
| 22:00 la porte-fenêtre s'ouvre | le volet roulant passe à 100 % (au-dessus du maximum : sécurité avant tout) |
| 22:05 la porte se ferme | reste à 100 % pendant 60 s, puis passe à 0 % |
| 22:10 la porte est fermée et la fenêtre est basculée (le volet propre à la fenêtre de la cuisine fonctionne de même) | le volet roulant passe à 30 % et s'y maintient |
| 22:15 à la fois ouverte et basculée | 100 % : ouvert l'emporte |
| en cas de tempête avec la porte-fenêtre ouverte | 100 % : le plancher anti-enfermement signifie complètement ouvert |
| gel, porte ouverte | pas déplacé : le volet roulant peut être pris par le gel |
| *Position d'aération* vide | le volet roulant passe à la fente, le plus petit entrebâillement au-dessus de la fermeture |

## Le mouvement a-t-il abouti ? {#did-the-move-arrive}

Après chaque consigne de position envoyée par l'intégration (automatique, ou via ses propres entités), celle-ci vérifie que le
volet roulant y est bien parvenu : avec un capteur de puissance du moteur dès que le moteur s'est arrêté (au plus tôt après 10 s, de sorte qu'une
commande n'ayant jamais démarré le moteur soit également repérée), sans capteur après 1,5 × le temps de course + 30 s
(180 s si le temps de course n'est pas connu). L'intégration interroge le module sur sa position et accepte une marge de ±2 %. Si le
volet roulant n'y est pas, la même commande est envoyée **une seconde fois**. Si elle n'aboutit pas non plus, le capteur binaire
*Bloqué* s'active et un problème de réparation apparaît sous *Paramètres → Réparations* ; tous deux disparaissent dès le prochain mouvement
qui aboutit. Un déplacement manuel intermédiaire (interrupteur mural, télécommande) annule la vérification. **Arrêter** sur l'entité cover propre à l'intégration l'annule aussi : un déplacement que vous avez arrêté n'est pas renvoyé. La commande automatique continue normalement :
le blocage n'empêche pas la décision suivante.

## Tempête {#storm}

La tempête est active tant que la vitesse du vent ou les rafales atteignent ou dépassent leur limite, et jusqu'à 15 minutes après la dernière valeur
au-dessus de celle-ci. Pendant une tempête, un volet roulant en commande automatique est **uniquement complètement ouvert ou complètement fermé**, jamais dans une position
intermédiaire (les lames entrouvertes prennent le vent) :

- *Extrémité la plus proche* (par défaut) : l'extrémité la plus proche de ce que souhaitent les autres règles actuellement. Un volet roulant verrouillé ouvert pendant la journée se ferme
  lorsque la soirée commence.
- *Complètement ouvert* ou *Complètement fermé* : toujours cette extrémité.
- Un volet roulant dont la position maximale est inférieure à 100 % se ferme.

Un déplacement manuel vers une position intermédiaire est ramené à une extrémité en quelques secondes ; glisser sur la carte s'aimante
sur une extrémité.

Un store vénitien ignore *Position de tempête* et la position maximale : il remonte toujours complètement.

| Situation | Volet roulant | Store vénitien |
|---|---|---|
| tempête, *Extrémité la plus proche*, maximum 100 % | extrémité la plus proche | 100 % |
| tempête, maximum 80 % | 0 % | 100 % |
| tempête, *Complètement fermé* | 0 % | 100 % |

### Calme plus long dans l'obscurité {#longer-calm-in-the-dark}

Un volet ou un store qui redescend la nuit est bruyant : la levée de la tempête peut donc être plus stricte tant
que le soleil est sous l'horizon. Les seuils d'obscurité ne déclenchent jamais une tempête, ils maintiennent
seulement une tempête en cours. Exemple avec *Tempête : vitesse du vent à partir de* 22 km/h, *La tempête prend fin après* 10 min,
*Dans l'obscurité : la tempête se termine après* 70 min et *Dans l'obscurité : calme sous (vent)* 14 km/h :

| Heure | Vent | Résultat |
|---|---|---|
| 23:00 | 25 km/h | tempête, complètement ouvert |
| 23:10 | 18 km/h | sous le seuil de tempête mais pas calme : l'attente recommence |
| 23:30 | 8 km/h | calme, la dernière agitation date de 23:10 |
| 00:20 | 8 km/h | 70 minutes après 23:10 : la tempête est finie, la position de nuit s'applique à nouveau |

De jour, ces mêmes 18 km/h ne retardent rien : la tempête se termine 10 minutes après la dernière valeur de
22 km/h ou plus. L'attribut `until` du capteur de tempête indique la fin prévue.

## Stores vénitiens : les lamelles {#venetian-blinds-the-slats}

(Expérimental.) Chaque situation a sa propre ouverture des lamelles : après la protection solaire, un matin sombre (le seuil
de lumière du jour attend), la journée, le crépuscule et la nuit (voir [Stores vénitiens](configuration.md#venetian-blinds)). Une fois
que le store est là où il doit être et que la situation demande une ouverture différente de celle des lamelles, la commande
la règle : avec la position d'inclinaison ou avec une brève montée. Une tempête, le gel, un verrouillage, les contacts de fenêtre et une
pause manuelle ne donnent aucun pas de lamelles. Après une brève montée, le store se trouve quelques pour cent plus haut que sa cible ; la
commande s'en souvient et ne le renvoie pas vers le bas, ce qui fermerait les lamelles. Les signalements pendant le mouvement
ne sont pas pris pour une commande manuelle ; un mouvement vers le bas pendant le pas, si.

## Gel {#frost}

À la limite de gel ou en dessous, les volets roulants ne se déplacent pas automatiquement : ils peuvent être pris par le gel sur leur cadre. Le gel
prend fin 60 minutes après que la température est repassée au-dessus de la limite. La tempête reste active pendant le gel.

## Hiver {#winter}

Le mode hiver est actif tant que la température extérieure moyenne pondérée dans le temps des dernières 24 heures est inférieure à 12 °C (ou
lorsque le sélecteur *Mode hiver* est sur *Activé*). En hiver :

- à ou en dessous de −5 °C, un volet roulant reste **fermé toute la journée** pour servir d'isolation (une action manuelle le remplace) ;
- le soir, un volet roulant ouvert passe à la position du crépuscule puis se ferme comme d'habitude, mais un volet déjà fermé
  **reste fermé** ;
- avec du soleil sur la fenêtre pendant la journée, le programme l'ouvre pour bénéficier gratuitement de la chaleur solaire (la protection contre la chaleur n'agit pas
  par temps froid).

## Absence et vacances {#away-and-holiday}

La maison est considérée comme **absente** lorsque l'entité de présence (une zone, personne, device tracker, groupe ou capteur binaire,
définie sous *Absence et vacances*) a indiqué sans interruption pendant la durée de *Absent après* (15 minutes) que personne n'est à la maison, ou
lorsque l'interrupteur *Vacances* est activé. Le retour à la maison compte immédiatement. Un état `unknown` ou `unavailable` compte comme
présent, afin que rien ne change si un capteur tombe en panne. Après un redémarrage alors que personne n'est à la maison, le logement est de nouveau considéré comme absent
après le délai *Absent après* suivant le démarrage. Sans entité de présence, la maison n'est jamais absente, sauf pendant les vacances.
Le capteur binaire *Absent* l'indique.

Pendant l'absence :

- La **protection contre la chaleur** démarre à des températures plus basses : les deux limites sont abaissées de *Absent : protection contre la chaleur plus basse de* (3 °C),
  pour chaque volet roulant, y compris celui disposant de ses propres limites. La position d'ombrage, le soleil, le contrôle d'ensoleillement et
  la limite de prévision de jour chaud restent inchangés. Exemple : avec les valeurs par défaut, un volet roulant s'ombrage à une température extérieure
  de 22 °C ou une température de la pièce de 24 °C ; en cas d'absence, il s'ombrage à **19 °C ou 21 °C**.
- La **protection anti-éblouissement** n'agit pas. Un volet roulant abaissé pour cause d'éblouissement remonte selon le délai habituel d'ouverture.
- Tout le reste (programme, hiver, tempête, gel, verrouillages, commande manuelle, portes et fenêtres) reste inchangé. Par
  temps frais, il n'y a pas d'ombrage superflu : les apports solaires d'hiver sont préservés.

Lorsque quelqu'un rentre à la maison, les limites habituelles s'appliquent de nouveau lors de l'évaluation suivante. La protection contre la chaleur prend alors fin selon
son délai habituel d'ouverture, évitant ainsi que le volet ne remonte brusquement dès l'ouverture de la porte.

### Vacances : une maison habitée {#holiday-a-lived-in-house}

Pendant les vacances, chaque horaire du programme se décale un peu, de sorte que les volets roulants ne s'ouvrent et ne se ferment pas exactement à la même
minute chaque jour. Le matin (fente et ouverture) se décale d'un nombre aléatoire de minutes, le soir (crépuscule et
fermeture) d'un autre, chacun compris entre −*Vacances : décalage horaire jusqu'à* et +*Vacances : décalage horaire jusqu'à* (30 minutes par
défaut). L'ordre fente → ouverture et crépuscule → fermeture est conservé.

- Les décalages diffèrent par jour et par volet roulant, mais pas à chaque redémarrage : ils sont issus d'un nombre aléatoire généré une seule fois et
  enregistré, de la date et du volet roulant, de sorte qu'un redémarrage ou un rechargement produit les mêmes horaires pour la même journée.
- Le décalage s'applique **après** les limites habituelles, si bien qu'en vacances un volet roulant peut s'ouvrir jusqu'à 30 minutes avant le lever du soleil
  ou se fermer jusqu'à 30 minutes après l'heure de fermeture la plus tardive.
- Les horaires en semaine et le week-end suivent le calendrier comme d'habitude. La *Grasse matinée* reste inchangée.

Exemple : un volet roulant qui s'ouvre à 07:30 s'ouvrira à 07:12 un jour de vacances (décalage du matin de −18) et à 07:51 un
autre jour (+21). Le soir se décale indépendamment : avec une fermeture à 20:00 et un décalage du soir de +21, il se ferme
à 20:21. La trace de décision du programme affiche les décalages du jour sous `shift_morning` et `shift_evening`
(en minutes). L'absence et les vacances n'ajoutent pas de nouvelle raison : un volet roulant en protection contre la chaleur affiche toujours *Soleil*.

L'intégration n'active jamais *Vacances* d'elle-même ; utilisez une automatisation (un calendrier, une absence prolongée) si vous
le souhaitez.
