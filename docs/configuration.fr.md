<!-- source: c257ec2625ee -->
# Configuration {#configuration}

Le **contrôleur de base** contient les réglages de tous les volets roulants. Chaque **volet roulant** a ses propres réglages et peut remplacer n'importe quel réglage du programme de base.

| Emplacement | Comment l'ouvrir |
|---|---|
| Sources | *Smart Shutter Control → ⋮ → Reconfigurer* |
| Réglages de base | *Smart Shutter Control → Configurer* (menu) |
| Un volet roulant | la ligne du volet roulant sur la page de l'intégration → *Reconfigurer* (menu) |

## Sources {#sources}

| Réglage | Par défaut | Effet |
|---|---|---|
| Température extérieure | requis | gel, protection contre la chaleur, limites de température, mode hiver |
| Météo | – | repli pour « y a-t-il du soleil ? » sans source d'ensoleillement, ou sans ses valeurs |
| Source d'ensoleillement | Puissance PV | *Puissance PV*, *Capteurs de lumière (lux)* ou *Aucune* : ce qui détermine si le soleil brille (voir [Fonctionnement](how-it-works.md#is-it-sunny)). Jamais les deux ; une seconde page affiche uniquement les champs de la source choisie |
| Capteur de vitesse du vent | – | détection de tempête |
| Capteur de rafales de vent | – | détection de tempête |

Les capteurs peuvent fournir leurs valeurs dans n'importe quelle unité prise en charge par Home Assistant : les températures (extérieure, de la pièce, prévisions météo) sont converties en °C et les vitesses de vent en km/h lors de la lecture, de sorte qu'un capteur en °F ou en mph fonctionne. Une valeur sans unité est interprétée comme étant en °C ou en km/h. Les réglages sont affichés et saisis dans votre système d'unités : en °C et km/h avec les unités métriques, en °F et mph avec les unités de mesure américaines (ils sont enregistrés en °C et km/h, donc basculer d'un système d'unités à l'autre les préserve). Les réglages de longueur sont également affichés dans votre système d'unités : en cm et m pour les unités métriques, en pouces et pieds pour les unités de mesure américaines (ils sont enregistrés en cm et m). Les valeurs par défaut ci-dessous sont données en °C et km/h.

Modifier la source d'ensoleillement avec *Reconfigurer* omet les champs de l'autre source : un contrôleur de base ne conserve jamais ensemble des capteurs PV et des capteurs de lumière. Choisissez la source, puis renseignez sa page.

Source d'ensoleillement *Puissance PV* :

!!! tip "Puissance crête PV : comptez les panneaux, pas l'onduleur"
    20 panneaux de 400 Wc représentent **8 kWc**, même si l'onduleur a une puissance nominale de 6 kW. Avec deux installations dont les capteurs s'additionnent (le toit d'une maison et celui d'un garage), renseignez les panneaux des deux. Une valeur trop faible sous-estime la puissance attendue, ce qui fait monter le facteur solaire à 100 % par temps voilé et déclenche la protection contre la chaleur ou l'éblouissement trop facilement tant que l'intégration apprend encore.

| Réglage | Par défaut | Effet |
|---|---|---|
| Capteurs de puissance PV | requis | un ou plusieurs, additionnés |
| Puissance crête PV (kWp) | – | la puissance crête totale **des panneaux** derrière les capteurs de puissance PV : la somme de leurs valeurs nominales en Wc, et non la puissance nominale de l'onduleur. Utilisée pour une courbe approximative par ciel dégagé tant que la référence apprise est récente (voir [Apprentissage](how-it-works.md#learning-the-first-weeks)) |
| Inclinaison des panneaux | 35° | degrés par rapport à l'horizontale (0 = à plat, 90 = vertical), pour cette courbe |
| Orientation des panneaux | 180° | direction vers laquelle les panneaux sont orientés (0 = nord, 90 = est, 180 = sud, 270 = ouest), pour cette courbe |

Source d'ensoleillement *Capteurs de lumière (lux)* :

| Réglage | Par défaut | Effet |
|---|---|---|
| Capteurs de lumière | requis | un ou plusieurs capteurs de luminosité ; la valeur la plus élevée compte. La page affiche la valeur maximale de chaque capteur au cours des 30 derniers jours, et avertit une fois si l'un d'eux reste en dessous de 10 000 lx (il sature probablement) |
| Ensoleillé à partir de (avant apprentissage) | 30 000 lx | ensoleillé à partir de ce niveau tant que la référence apprise est récente (hystérésis de 20 %) |

## Réglages de base (*Configurer*) {#base-settings-configure}

### Programme {#schedule}

Le programme de base : chaque volet roulant le suit, sauf s'il remplace un réglage (voir
[Remplacements du programme](#schedule-overrides)).

![Base controller Schedule options](images/ha-config-schedule.png)

| Réglage | Par défaut | Effet |
|---|---|---|
| Fente en semaine | 08:00 | début de la phase de fente les jours ouvrés |
| Ouverture en semaine | 08:30 | début de la phase de jour les jours ouvrés |
| Fente le week-end et les jours fériés | 10:00 | identique les jours de week-end et les jours fériés |
| Ouverture le week-end et les jours fériés | 10:30 | identique les jours de week-end et les jours fériés |
| Phase de fente | activé | désactivé : pas de phase de fente, passage direct de la nuit au jour |
| Pas avant le lever du soleil | désactivé | activé : la fente et l'ouverture attendent le lever du soleil (+ minutes après le lever du soleil) si celui-ci est plus tard |
| Minutes après le lever du soleil | 0 | uniquement avec *Pas avant le lever du soleil* ; −120 à 120 |
| Phase du crépuscule | activé | désactivé : pas de phase de crépuscule, passage direct du jour à la nuit |
| Crépuscule : minutes après le coucher du soleil | 0 | début de la phase du crépuscule ; −120 à 120. Un crépuscule qui débuterait à ou après l'heure de fermeture est ignoré |
| Position du crépuscule | 35 % | position pendant le crépuscule |
| Fermeture : minutes après le coucher du soleil | 15 | début de la nuit ; −120 à 180 |
| Fermer pas avant | – | la nuit ne commence jamais plus tôt que cette heure |
| Fermer pas après | – | la nuit ne commence jamais plus tard que cette heure. Utilisé également à la place du coucher du soleil là où le soleil ne se couche pas (jour ou nuit polaire) ; sans réglage : 21:00 |
| Position ouverte | 100 % | position pendant la journée (jamais au-dessus de la position maximale du volet roulant) |
| Position de nuit | 0 % | position pendant la phase de nuit ; 0 = fermé. Si elle est supérieure à 0 % (ou si la *Position minimale* l'est), le volet roulant se ferme d'abord complètement puis va à cette position (voir [exemples](#minimum-position-night-position-and-the-slit-in-the-heat)) |
| Fente de nuit | désactivé | activé : la nuit va à la fente au lieu de la *Position de nuit* |
| Fente (position du module, non étalonné) | 20 % | la fente pour les volets roulants qui ne sont pas étalonnés ; un volet roulant étalonné utilise son point de décollage mesuré (voir [Étalonnage](calibration.md#the-assistant)) |
| Grasse matinée jusqu'à | 12:00 | la grasse matinée prend fin au plus tard à cette heure. Une grasse matinée activée aujourd'hui après cette heure s'applique pour demain matin |
| Après une action manuelle | Pause jusqu'à la phase suivante | *Pause jusqu'à la phase suivante*, *Pause pendant un moment* ou *Ignorer* (voir [commande manuelle](how-it-works.md#manual-operation)) |
| Pause après une action manuelle | 120 min | uniquement pour *Pause pendant un moment* |
| Position de tempête | Extrémité la plus proche | *Extrémité la plus proche*, toujours *Complètement ouvert* ou toujours *Complètement fermé* pendant une tempête |
| Mode hiver | activé | désactivé : le mode hiver ne s'applique pas |
| Hiver : fermé toute la journée à ou en dessous de | −5 °C | en hiver, le volet roulant reste fermé toute la journée à ou en dessous de cette température extérieure ; vide : désactivé |

**Exemples** (valeurs par défaut : fente 08:00, ouverture 08:30, crépuscule 0 min et fermeture 15 min après le coucher du soleil) :

| Situation | Résultat |
|---|---|
| Jour de semaine en été, coucher du soleil à 21:40 | nuit jusqu'à 08:00, fente 08:00, jour 08:30, crépuscule 21:40 (35 %), nuit 21:55 |
| *Fermer pas après* 21:30, même soirée | l'heure de fermeture 21:55 devient 21:30, ce qui se situe avant l'heure du crépuscule 21:40 : pas de phase de crépuscule, le jour passe directement à la nuit à 21:30 |
| Jour de semaine en hiver, coucher du soleil à 16:30, *Fermer pas avant* 18:00 | jour jusqu'au crépuscule à 16:30 (35 %), nuit à 18:00 au lieu de 16:45 |
| *Pas avant le lever du soleil* activé, lever du soleil à 08:10, 0 minute | fente à 08:10 (au lieu de 08:00), jour à 08:30 |
| Même chose, lever du soleil à 08:40 | la fente commencerait à 08:40, en même temps que le jour : la fente est sautée, la nuit passe directement au jour à 08:40 |
| Dimanche | horaires du week-end : fente 10:00, jour 10:30 |

### Seuil de lumière du jour {#daylight-gate}

Ouvrez le matin et fermez le soir selon la luminosité extérieure, et pas seulement selon l'horloge. Le seuil
ne fait que **retarder** un changement du [programme](#schedule) ; il ne l'avance jamais. Il nécessite un capteur
de lumière extérieur (lux). Il comporte deux pages :

![Daylight sensor page](images/ha-config-daylight-sensor.png)

![Daylight levels page](images/ha-config-daylight.png)

1. **Capteur de lumière** : un capteur de luminosité extérieur. Vide : les capteurs de lumière de la source d'ensoleillement sont utilisés
   (la valeur la plus élevée compte). Sans aucun capteur de lumière, la seconde page n'est pas proposée et le programme
   fonctionne comme auparavant.
2. **Lumière du jour** (uniquement avec un capteur de lumière) :

| Réglage | Par défaut | Effet |
|---|---|---|
| Utiliser la lumière du jour | désactivé | désactivé : le programme utilise uniquement l'horloge et le soleil |
| Ouvrir à partir de | 400 lx | matin : le volet roulant s'ouvre lorsque la lumière atteint au moins ce niveau, **pas avant** l'heure d'ouverture du programme |
| Position crépuscule à ou sous | – | la position du crépuscule commence lorsque la luminosité descend à ce niveau au lieu du coucher du soleil ; vide : coucher du soleil comme auparavant |
| Fermer à ou sous | 200 lx | soir : le volet roulant se ferme lorsque la luminosité descend à ce niveau, **pas avant** *Fermer pas avant* |
| Le niveau doit durer | 10 min | le niveau doit se maintenir pendant cette durée, afin qu'un nuage passager ne déplace pas le volet roulant |
| Ouvrir au plus tard | – | le volet roulant s'ouvre à cette heure même s'il fait encore sombre ; vide : trois heures après l'heure d'ouverture |

*Fermer pas après* constitue l'heure de fermeture limite ; vide : deux heures après l'heure de fermeture programmée. Si le
niveau n'est pas atteint d'ici là, le volet roulant se déplace quand même.

Chaque changement est déclenché **une fois par jour** : une fois le volet roulant ouvert, un nuage sombre à midi ne le
referme pas, et un redémarrage ne répète pas l'attente. La protection contre la chaleur et contre l'éblouissement continuent
de s'appliquer par-dessus le programme.

**Exemple** (*Ouvrir à partir de* 400 lx, maintenir 10 min, heure d'ouverture 07:00, *Ouvrir au plus tard* 09:30) :

| Situation | Résultat |
|---|---|
| 07:00, 150 lx | le volet roulant reste fermé |
| 07:38 le niveau atteint 400 lx | 07:48 : le niveau s'est maintenu 10 minutes, le volet roulant s'ouvre |
| Une journée d'hiver très sombre, jamais au-dessus de 400 lx | le volet roulant s'ouvre à 09:30 |
| Soirée, *Fermer à ou sous* 200 lx, *Fermer pas avant* 17:30, nuit noire à 16:50 | le volet roulant se ferme à 17:30 |

Le capteur *Prochaine action* indique le seuil dans l'attribut `light_gate` (`off`, `waiting`, `passed` ou
`fallback`), le niveau de luminosité dans `light_level` et les heures de déclenchement dans `light_released`.

### Jours fériés {#holidays}

Les jours de week-end et les jours fériés, les programmes utilisent leurs horaires de week-end. La page comprend deux étapes.

![Base controller Holidays options, step 1](images/ha-config-holidays.png)

| Réglage | Par défaut | Effet |
|---|---|---|
| Calendrier des jours fériés | – | une entité calendrier, par exemple de l'intégration *Holiday* de Home Assistant |
| Jours de week-end | samedi, dimanche | jours qui utilisent toujours les horaires de week-end |
| Jours fériés du calendrier à ignorer | – | cases à cocher avec les jours fériés du calendrier ; ceux qui sont cochés comptent chaque année comme des jours normaux |
| Jours fériés supplémentaires | – | un par ligne : `2026-12-24` (une fois) ou `12-31` (chaque année), facultativement suivi d'un nom |
| Pas un jour férié | – | dates du calendrier qui comptent comme des jours normaux, même format |

Le calendrier est lu au démarrage de Home Assistant, dès que le calendrier devient disponible, et chaque nuit.

Exemple : *Jours fériés supplémentaires* avec les deux lignes ci-dessous fait du 24 décembre 2026 un jour de repos ponctuel, et du 31 décembre
(chaque année) également. *Pas un jour férié* avec `05-05` fait du 5 mai un jour ouvré normal, même si le calendrier l'indique.

```
2026-12-24 Christmas Eve
12-31 New Year's Eve
```

Une ligne qui ne peut pas être lue bloque la page avec une erreur mentionnant les numéros de ligne.

### Soleil {#sun}

![Base controller Sun options](images/ha-config-sun.png)

| Réglage | Par défaut | Effet |
|---|---|---|
| Ensoleillé à partir de | 60 % | puissance PV ou lumière (lux) en proportion de sa valeur par ciel dégagé au-dessus de laquelle la météo est considérée comme ensoleillée (−15 % d'hystérésis). Avec des capteurs de lumière, la limite fixe *Ensoleillé à partir de (avant apprentissage)* en lux s'applique jusqu'à ce que la valeur par ciel dégagé soit apprise |
| Plus grand angle d'incidence | 85° | un soleil selon un angle plus grand par rapport à la fenêtre est considéré comme ne l'éclairant pas |
| Protection contre la chaleur à partir de (extérieur) | 22 °C | la protection contre la chaleur n'agit qu'à ou au-dessus de cette température extérieure, ou… |
| Protection contre la chaleur à partir de (pièce) | 24 °C | … à ou au-dessus de cette température de la pièce (volets roulants équipés d'un capteur de pièce) |
| Jour chaud à partir de (prévision) | 28 °C | maximum prévu à partir duquel la protection contre la chaleur n'attend plus la température extérieure ou de la pièce ; vide : désactivé |
| Fermer après | 5 min | durée de présence du soleil sur la fenêtre avant que le volet roulant ne descende |
| Ouvrir après | 20 min | durée d'absence du soleil avant qu'il ne remonte |

### Tempête et gel {#storm-and-frost}

![Base controller Storm and frost options](images/ha-config-storm.png)

| Réglage | Par défaut | Effet |
|---|---|---|
| Tempête : vitesse du vent à partir de | 50 km/h | tempête à ou au-dessus de cette vitesse de vent ; vide : non utilisé. La page affiche la valeur maximale des 30 derniers jours |
| Tempête : rafales à partir de | 60 km/h | identique pour les rafales |
| La tempête prend fin après | 15 min | après la dernière valeur au-dessus d'une limite |
| Dans l'obscurité : la tempête se termine après | – | temps calme tant que le soleil est sous l'horizon ; vide : comme ci-dessus |
| Dans l'obscurité : calme sous (vent) | – | dans l'obscurité, la tempête ne se termine pas tant que le vent atteint cette valeur ; vide : le seuil de tempête |
| Dans l'obscurité : calme sous (rafales) | – | de même pour les rafales |
| Gel à ou en dessous de | 0 °C | en cas de gel, les volets roulants ne bougent pas automatiquement |
| Le gel prend fin après | 60 min | après que la température est remontée au-dessus de la limite |
| Fermer au-dessus de | – | température extérieure au-dessus de laquelle les volets roulants se ferment, jusqu'à ce qu'elle baisse à nouveau de 1 °C ; vide : désactivé |
| Fermer en dessous de | – | température extérieure en dessous de laquelle les volets roulants se ferment, jusqu'à ce qu'elle remonte de 1 °C ; vide : désactivé |

*Fermer au-dessus de* et *Fermer en dessous de* prévalent sur une pause manuelle : un volet roulant ouvert manuellement est refermé tant que la
limite s'applique (voir [quelle règle l'emporte](how-it-works.md#which-rule-wins-examples)).

### Hiver {#winter}

![Base controller Winter options](images/ha-config-winter.png)

| Réglage | Par défaut | Effet |
|---|---|---|
| Hiver en dessous de (moyenne sur 24 heures) | 12 °C | le mode hiver est actif tant que la moyenne pondérée dans le temps de la température extérieure des dernières 24 heures est inférieure à cette valeur (1 °C d'hystérésis), avec la sélection *Mode hiver* sur *Auto* |

### Absence et vacances {#away-and-holiday}

Lorsque personne n'est à la maison, la chaleur peut être bloquée plus tôt et l'éblouissement n'a plus d'importance ; pendant les vacances, les horaires
du programme se décalent également un peu chaque jour afin que la maison paraisse habitée. Voir [Absence et vacances](how-it-works.md#away-and-holiday).

![Base controller Away and holiday options](images/ha-config-away.png)

| Réglage | Par défaut | Effet |
|---|---|---|
| Entité de présence | aucune | une `zone.home` (compte le nombre de personnes dans la zone), une `person` ou un `device_tracker`, un `group` ou un `binary_sensor` (activé : quelqu'un est à la maison). Vide : la maison n'est jamais absente, sauf si l'interrupteur *Vacances* est activé |
| Absent après | 15 min | durée pendant laquelle personne ne doit être à la maison avant qu'elle soit considérée comme absente ; le retour compte immédiatement |
| Absent : protection contre la chaleur plus basse de | 3 °C | les deux limites de chaleur (extérieure et pièce) sont abaissées d'autant pendant l'absence |
| Vacances : décalage horaire jusqu'à | 30 min | le plus grand décalage aléatoire des horaires du programme pendant les vacances ; 0 : pas de décalage |

### Langue {#language}

![Base controller Language options](images/ha-config-language.png)

Les écrans de réglages, noms d'entités, valeurs d'état et réparations sont proposés dans les mêmes onze langues ; Home Assistant
les affiche dans la langue de votre profil. Une variante régionale utilise l'ensemble le plus proche : le portugais brésilien (`pt-BR`)
affiche le portugais, le chinois traditionnel (`zh-Hant`) affiche le chinois simplifié, le suisse allemand affiche l'allemand. Toute autre
langue s'affiche en anglais.

| Réglage | Par défaut | Effet |
|---|---|---|
| Langue | Langue du système | la langue de la carte et des noms d'entités : celle du système ou l'une des onze langues (English, Nederlands, Deutsch, Français, Español, Português, Italiano, 简体中文 (chinois simplifié), 한국어 (coréen), 日本語 (japonais) et ไทย (thaï)). Les écrans de réglages et les valeurs d'état dans les cartes propres à Home Assistant suivent toujours la langue de votre profil |

## Un volet roulant {#a-shutter}

*Reconfigurer* ouvre un menu : **Réglages**, **Remplacements du programme**, **Rétablir le programme de base**,
**Étalonner** (l'assistant, ou un tableau des points mesurés ; voir [Étalonnage](calibration.md)),
**Lumière du jour (surcharges)**, **Ajouter un point d'étalonnage**, **Horizon** et **Contacts de fenêtre et de porte**.

### Réglages {#settings}

Ajouter un volet roulant et *Réglages* comportent deux pages. La première demande de quelle entité cover il s'agit et son **type** ; la seconde
affiche les réglages qui correspondent à ce type.

![A shutter's Settings](images/ha-config-shutter.png)

| Réglage | Par défaut | Effet |
|---|---|---|
| Type | Volet roulant | *Volet roulant* ou *Store vénitien* (expérimental, voir [Stores vénitiens](#venetian-blinds)) |
| Volet roulant | requis | l'entité cover qui actionne le volet roulant ; elle doit prendre en charge une position |
| Nom | nom du volet roulant | le nom de l'appareil du volet roulant |
| Orientation de la fenêtre | requis | degrés, 0 = nord, 90 = est, 180 = sud, 270 = ouest : la direction vers laquelle le verre est orienté (voir [exemples](#window-direction-tilt-and-sun-elevations)) |
| Inclinaison de la fenêtre | 90° | degrés par rapport à l'horizontale : 90 = vertical, 0 = à plat ; moins pour une fenêtre de toit |
| Hauteur minimale du soleil | 0° | en dessous de cette valeur, le soleil est masqué (bâtiments, arbres) ; un [horizon](#horizon) peut la relever par direction. Doit être inférieure à la hauteur maximale |
| Hauteur maximale du soleil | 90° | au-dessus de cette valeur, le soleil est masqué (un débord de toit, un balcon) |
| Capteur de température de la pièce | – | pour *Protection contre la chaleur à partir de (pièce)* |
| Capteur de puissance du moteur | trouvé sur l'appareil du volet roulant | indique quand le moteur tourne : utilisé par l'étalonnage et pour reconnaître immédiatement les manœuvres manuelles |
| Temps de course | – | secondes de la pleine ouverture à la fermeture complète ; mesuré par l'étalonnage lorsqu'il n'y a pas de capteur de puissance du moteur |
| Position maximale | 100 % | la commande automatique n'ouvre jamais le volet roulant davantage ; manuellement, c'est possible. En dessous de 100 %, le volet roulant se ferme en cas de tempête (voir [exemples](#maximum-position)) |
| Position minimale | 0 % | la commande automatique ne ferme jamais le volet roulant davantage ; manuellement, c'est possible. Au plus la *Position maximale* (voir [exemples](#minimum-position-night-position-and-the-slit-in-the-heat)) |
| Course de référence après | 4 mouvements | après ce nombre de mouvements sans atteindre une extrémité, le mouvement suivant va d'abord à une extrémité, afin que l'estimation de position du module ne dérive pas ; 0 = jamais (voir [Volets roulants qui n'atteignent jamais une extrémité](calibration.md#shutters-that-never-reach-an-end)) |
| Protection contre la chaleur | activé | abaisse le volet roulant lorsque le soleil brille sur la fenêtre et qu'il fait chaud |
| Position de protection contre la chaleur | 30 % | position pendant la protection contre la chaleur ; avec les trois champs de pièce ci-dessous, la plus basse qu'elle utilise |
| Chaleur : fermé signifie | Fermé | *Fermé* ou *Fente* : où *Fermer au-dessus de* et une *Position de protection contre la chaleur* de 0 % envoient le volet roulant |
| Bas de la fenêtre au-dessus du sol | – | cm (pouces avec les unités de mesure américaines) ; avec *Hauteur de la fenêtre* et *Soleil dans la pièce* : la [position d'ombrage suit le soleil](how-it-works.md#heat-protection) |
| Hauteur de la fenêtre | celle de l'étalonnage | cm (pouces avec les unités de mesure américaines) ; la hauteur du verre |
| Soleil dans la pièce | – | m (pieds avec les unités de mesure américaines) ; distance jusqu'à laquelle le soleil direct peut pénétrer sur le sol |
| Protection contre la chaleur à partir de (extérieur) | valeur de base | surcharge pour ce volet roulant |
| Protection contre la chaleur à partir de (pièce) | valeur de base | surcharge pour ce volet roulant |
| Jour chaud à partir de (prévision) | valeur de base | remplacement de la limite de prévision de base ; vide : valeur de base |
| Protection anti-éblouissement | désactivé | abaisse le volet roulant lorsqu'un soleil vif brille sur la fenêtre, quelle que soit la température (voir [Protection anti-éblouissement](how-it-works.md#glare-protection)) |
| Position anti-éblouissement | 40 % | position pendant la protection anti-éblouissement ; avec les champs de pièce, la plus basse qu'elle utilise |
| Éblouissement à partir de | 70 % | facteur solaire à partir duquel le soleil est considéré comme vif |
| Capteur de lumière de façade | – | uniquement avec la source d'ensoleillement *Capteurs de lumière* : un capteur de lumière à cette fenêtre qui détermine pour ce volet roulant s'il fait beau |

Le formulaire refuse une entité cover qui ne peut pas être réglée sur une position, une entité qui dispose déjà d'un contrôleur de volet roulant,
une *Hauteur minimale du soleil* qui ne serait pas inférieure à la *Hauteur maximale du soleil*, et une *Position minimale* supérieure à la
*Position maximale*.

**Réglages qui sont aussi des entités.** *Position maximale*, *Position minimale*, *Protection contre la chaleur*, *Position de
protection contre la chaleur*, *Protection anti-éblouissement*, *Position anti-éblouissement* et *Éblouissement à partir de* sont également des entités du volet roulant
(voir [Entités](entities.md#each-shutter)). La valeur dans *Réglages* constitue la valeur initiale de l'entité. Dès que vous modifiez
l'entité (tableau de bord, automatisation), la valeur de l'entité est conservée et le formulaire ne la modifie plus : modifiez-la
désormais par l'intermédiaire de l'entité.

### Stores vénitiens {#venetian-blinds}

**Expérimental.** La prise en charge des stores vénitiens est nouvelle et n'a été essayée que sur peu de stores. Elle sera
intégrée davantage ; les [retours](https://github.com/abroeders/smart-shutter-control/issues) sont bienvenus.

![La seconde page d'un store vénitien](images/ha-config-blind.png)

| Réglage | Par défaut | Effet |
|---|---|---|
| Lamelles | activé | ouvrir les lamelles selon le réglage de chaque situation |
| Commande des lamelles | ce que sait faire le cover | *Position d'inclinaison* (le cover règle lui-même ses lamelles ; la valeur par défaut quand il le peut) ou *Brève montée* (ouverture et arrêt requis) |
| Ouverture après protection solaire | 50 % | avec *Position d'inclinaison* : après la protection contre la chaleur ou l'éblouissement et *Fermer au-dessus de* |
| Durée de la montée après protection solaire | 2,5 s | avec *Brève montée* : pareil, sous forme de durée de montée du store, 1–10 s |

Un store vénitien n'a ni *Chaleur : fermé signifie*, ni fente, ni *Position de tempête* : en cas de tempête, il remonte toujours complètement.

Avec *Lamelles* activé, une page supplémentaire demande l'ouverture dans les autres situations, en % de position d'inclinaison ou en secondes
(0–10) de la brève montée, selon le choix fait dans *Commande des lamelles*. 0 signifie fermé : pas de pas de lamelles.

![La page des ouvertures des lamelles](images/ha-config-blind-slats.png)

| Réglage | Par défaut | Quand |
|---|---|---|
| Matin sombre | 0 | de l'heure du matin jusqu'à ce que la [lumière du jour](#daylight-gate) atteigne *Ouvrir à partir de* (ou l'heure d'ouverture la plus tardive) |
| Ouvert | 0 | pendant la journée |
| Crépuscule | 0 | pendant la phase de crépuscule |
| Nuit | 0 | la nuit, la fermeture de nuit en hiver et *Fermer en dessous de* |

*Matin sombre* nécessite la lumière du jour et un capteur de lumière ; sans eux, il ne fait rien. La commande manuelle, un
verrouillage, une tempête, le gel et les contacts de fenêtre ne donnent jamais de pas de lamelles.

*Exemple avec une brève montée :* position de protection contre la chaleur 30 %, *Durée de la montée après protection solaire* 2,5 s. Le soleil
arrive sur la fenêtre : le store descend à 30 %, remonte pendant 2,5 s et s'arrête, vers 33 %. Les lamelles sont
ouvertes. Cela ne compte pas comme une commande manuelle, et le store n'est pas renvoyé à 30 %. Si les lamelles ne s'ouvrent pas
assez, allongez la durée ; si le store monte trop haut, raccourcissez-la.

*Exemple d'un matin sombre :* heure du matin 07:00, *Ouvrir à partir de* 400 lx, *Matin sombre* 1,5 s. À 07:00
il fait encore nuit : le store reste baissé et remonte pendant 1,5 s, si bien que les lamelles sont un peu ouvertes. À 07:45, le
niveau est atteint et le store remonte comme d'habitude.

Avec une brève montée :

- une fois que le store est **monté**, le mouvement lui-même a ouvert les lamelles : aucun pas ne suit ;
- quand une situation veut une ouverture **plus grande** à la même position, le store remonte de la différence ;
- quand elle en veut une **plus petite**, la position est renvoyée, ce qui ferme les lamelles, puis le pas
  suit.

Les valeurs par défaut sont un point de départ : essayez-les sur votre store. Un étalonnage mesure toute la course
(il n'y a ni point de décollage ni fente à trouver).

### Contacts de fenêtre et de porte {#window-and-door-contacts}

Tous les champs sont facultatifs. Les contacts évitent de fermer le volet roulant devant une porte ouverte ou laissent une ouverture pour une fenêtre basculée.

![A shutter's Window and door contacts](images/ha-config-contacts.png)

| Réglage | Par défaut | Effet |
|---|---|---|
| Contact ouvert | – | capteur binaire ; activé signifie que la porte ou la fenêtre est ouverte |
| Contact basculé | – | capteur binaire ; activé signifie que la fenêtre est en oscillo-battant |
| Position anti-enfermement | 100 % | tant qu'elle est ouverte, la commande automatique maintient le volet roulant au moins à cette hauteur |
| Position d'aération | la fente | tant qu'elle est basculée, la commande automatique maintient le volet roulant au moins à cette hauteur (%) |

Pour un store vénitien, réglez vous-même la *Position d'aération* : laissée vide, elle utilise la position de fente, qu'un store
n'a pas.

Le comportement de ces positions, accompagné d'une chronologie, est décrit dans [Protection anti-enfermement et aération](how-it-works.md#lockout-and-ventilation).

### Horizon {#horizon}

![A shutter's Horizon table](images/ha-config-horizon.png)

Un tableau avec une ligne par point : *Direction du soleil (°)* (0 à 360) et *Hauteur minimale (°)* (0 à 60). Le bouton
*Le soleil a quitté la fenêtre* ajoute des points ; vous pouvez ici les corriger, en ajouter ou en supprimer. Une direction ne peut apparaître
qu'une seule fois. Laissez le tableau vide pour ne pas définir d'horizon. Voir [Soleil sur la fenêtre](how-it-works.md#sun-on-the-window) et
l'[exemple](#horizon-profile).

### Remplacements du programme {#schedule-overrides}

Les mêmes champs que pour le [programme de base](#schedule). Chaque champ est vide ou défini sur *Hériter* par défaut : le volet roulant
suit alors le programme de base, dont la valeur est indiquée sous le champ. Saisissez une valeur pour remplacer ce réglage
spécifique. *Rétablir le programme de base* efface tous les remplacements du volet roulant.

Le capteur *Prochaine action* possède un attribut `overrides` listant les remplacements appliqués à ce volet roulant.

### Surcharges de lumière du jour {#daylight-overrides}

![A shutter's daylight overrides](images/ha-config-shutter-daylight.png)

Le [seuil de lumière du jour](#daylight-gate) par volet roulant, sur deux pages. **Capteur de lumière** : un capteur propre à ce
volet roulant (par exemple à sa propre fenêtre) ; vide correspond au capteur de base. Sans aucun capteur de lumière nulle part, la
seconde page n'est pas proposée. **Lumière du jour (surcharges)** : *Utiliser la lumière du jour* (hériter, activé ou désactivé) et chaque niveau de
la page de base. Vide ou *Hériter* suit les réglages de base, dont la valeur est indiquée sous le champ.

## Exemples {#examples}

Exemples pratiques pour les réglages les plus délicats à ajuster. Les volets roulants sont fictifs :
`cover.living_room`, `cover.bedroom`.

### Orientation, inclinaison de la fenêtre et hauteurs du soleil {#window-direction-tilt-and-sun-elevations}

L'**orientation de la fenêtre** est la direction vers laquelle le verre est tourné : regardez par la fenêtre, le cap de la boussole
droit devant vous correspond à cette direction. Posez une application boussole à plat contre la vitre, bord supérieur pointant vers l'extérieur.

| La fenêtre de `cover.living_room` fait face au | Orientation de la fenêtre |
|---|---|
| nord-est | 45° |
| sud | 180° |
| un peu à l'ouest du sud (20°) | 200° |
| sud-ouest | 225° |

Le soleil est considéré comme **sur la fenêtre** lorsque son angle d'incidence est inférieur au *Plus grand angle d'incidence*
(85°). Pour une fenêtre orientée au sud (180°) avec un vitrage vertical :

| Azimut du soleil | Hauteur du soleil | Angle d'incidence | Sur la fenêtre ? |
|---|---|---|---|
| 150° | 30° | 41° | oui |
| 255° | 20° | 76° | oui |
| 265° | 20° | 85,3° | non, juste après la limite |
| 270° (plein ouest) | 10° | 90° | non : le soleil se trouve dans le plan du vitrage |

Une **fenêtre de toit** sur une pente sud avec une inclinaison de 40° a une *Orientation de la fenêtre* de 180° et une *Inclinaison de la fenêtre* de 40°. Le
soleil à un azimut de 180° et une hauteur de 50° brille alors perpendiculairement au vitrage (0°). (Une fenêtre avec une inclinaison autre que 90°
utilise les positions fixes de protection contre la chaleur et anti-éblouissement : la géométrie de la pièce ci-dessous ne fonctionne que pour un vitrage vertical.)

La **Hauteur minimale du soleil** et la **Hauteur maximale du soleil** bloquent le soleil en fonction de sa hauteur :

- Le toit de la maison voisine s'élève à 12° au-dessus de l'horizon vu depuis la fenêtre : réglez la *Hauteur minimale du soleil*
  sur 12. Un soleil en dessous de 12° n'éclaire pas la fenêtre, donc la protection contre la chaleur ne démarre pas pour celui-ci.
- Le balcon au-dessus de la fenêtre empêche le soleil d'atteindre le vitrage dès qu'il dépasse 55° de hauteur : réglez la *Hauteur maximale du soleil*
  sur 55.

Pour un obstacle haut dans une direction et bas dans une autre, utilisez le [profil d'horizon](#horizon-profile).

### Position maximale {#maximum-position}

`cover.bedroom` a une *Position maximale* de 80 %, car une plante sur l'appui arrête le volet roulant
lors de sa pleine ouverture. Dans ce cas :

| Ce qui demande une position | Résultat |
|---|---|
| le programme, *Position ouverte* 100 % | 80 % |
| la protection contre la chaleur, *Position de protection contre la chaleur* 30 % | 30 % (le maximum ne limite que vers le haut) |
| le programme ferme le volet roulant (nuit, 0 %) | 0 % : la fermeture n'est jamais limitée |
| vous faites glisser la carte ou appuyez sur ouvrir sur le volet | 100 % : manuellement, il peut aller plus loin |
| l'action `set_lock` avec `force_open` | 100 % : un ordre explicite |
| un contact de porte ouvert avec *Position anti-enfermement* 100 % | 100 % : la sécurité passe en premier |
| un contact de fenêtre basculée avec *Position d'aération* 90 % | 80 % : le confort reste limité par le maximum |
| tempête | 0 % : en dessous de 100 %, le volet roulant se ferme en cas de tempête car il n'y a pas d'extrémité ouverte sûre |

### Position minimale, position de nuit et fente par forte chaleur {#minimum-position-night-position-and-the-slit-in-the-heat}

Trois façons d'empêcher un volet roulant de se fermer complètement. Home Assistant n'affiche un cover comme *fermé* qu'à 0 %,
donc un volet roulant avec un minimum n'est jamais *fermé* (voir la [FAQ](faq.md#why-does-the-shutter-never-show-closed)).

**Position minimale.** `cover.bedroom` a une *Position minimale* de 25 % : un interstice reste ouvert pour un peu de lumière et
pour le chat sur l'appui.

| Ce qui demande une position | Résultat |
|---|---|
| le programme, nuit (0 %) | 25 % |
| *Fermer au-dessus de* atteint, ou protection contre la chaleur avec 0 % | 25 % |
| la fente du matin | 25 % : le minimum est l'interstice réel, à la place de la fente du module |
| protection contre la chaleur, *Position de protection contre la chaleur* 30 % | 30 % : le minimum ne limite que vers le bas |
| un contact de porte avec *Position anti-enfermement* 100 % | 100 % : la sécurité passe en premier |
| vous faites glisser la carte ou appuyez sur fermer sur le cover | 0 % : à la main, il peut aller plus loin |
| l'action `set_lock` avec `force_closed` | 0 % : un ordre explicite |
| tempête | 0 % ou 100 % : en cas de tempête, seules les extrémités sont sûres, le minimum ne s'applique pas |
| gel | pas de mouvement |

Avec une *Position maximale* de 20 % et une *Position minimale* de 25 %, le maximum l'emporte (20 %). Le formulaire refuse
cette combinaison ; abaisser le maximum sous le minimum via son entité est accepté et donne le même résultat.

**Position de nuit.** Le programme va la nuit à une position au lieu de fermer : *Position de nuit* 25 % (ou
*Fente de nuit* activé, qui va à la fente ; le pourcentage est alors ignoré). La protection contre la chaleur
de jour peut encore fermer complètement le volet roulant. Le mode hiver (*fermé toute la journée*) et *Fermer en dessous de*
restent fermés. Avec une *Position minimale*, la nuit va à la plus haute des deux.

| Réglages | Nuit | Protection contre la chaleur de jour |
|---|---|---|
| par défaut | fermé | comme réglé |
| *Position de nuit* 25 % | d'abord fermé, puis 25 % | comme réglé, peut fermer complètement |
| *Fente de nuit* activé | d'abord fermé, puis la fente | comme réglé |
| *Position minimale* 25 % | d'abord fermé, puis 25 % | pas en dessous de 25 % non plus |

*D'abord fermé :* quand la phase de nuit amène un volet roulant à une position supérieure à 0 %, il se ferme d'abord
complètement, attend que le cover soit arrivé, puis va à sa position. Le module corrige ainsi son estimation de position à l'extrémité
fermée chaque nuit, de sorte que la position de nuit ne peut pas faire dériver l'étalonnage. Cela n'ajoute que la distance
de la position à l'extrémité et retour. Le volet roulant va directement à sa position quand un contact de porte ou de fenêtre
le maintient en haut (anti-enfermement, aération), quand il y est déjà, et pendant le gel, une pause manuelle ou un verrouillage.

**Fente par forte chaleur.** *Chaleur : fermé signifie* = *Fente* envoie *Fermer au-dessus de* et une *Position de protection contre la chaleur* de
0 % à la fente (lame finale sur l'appui, lames écartées) au lieu de complètement fermé. Une *Position de protection contre la chaleur* supérieure à 0 %,
la limite de froid, le mode hiver, la nuit et la protection anti-éblouissement ne changent pas. Avec une *Position minimale* supérieure à
0, la fente devient le minimum.

### Profondeur d'ombrage et géométrie de la pièce {#shading-depth-and-room-geometry}

La protection contre la chaleur et contre l'éblouissement se règlent normalement sur une position fixe (*Position de protection contre la chaleur*, *Position anti-éblouissement*).
Avec trois mesures de la pièce, elles ne s'abaissent que dans la mesure nécessaire. Le salon : le vitrage commence à 90 cm
au-dessus du sol (*Bas de la fenêtre au-dessus du sol* 90), mesure 150 cm de haut (*Hauteur de la fenêtre* 150), et le soleil direct peut
pénétrer de 2 m dans la pièce (*Soleil dans la pièce* 2), par exemple jusqu'au canapé. La *Position de protection contre la chaleur* est
de 30 %. Pour une fenêtre orientée au sud et le soleil exactement en face :

| Hauteur du soleil | Position maintenant le soleil dans les 2 m | Utilisée (arrondie à la dizaine inférieure en %, au moins 30 %) |
|---|---|---|
| 25° | 2 % | 30 % |
| 30° | 17 % | 30 % |
| 40° | 52 % | 50 % |
| 45° | 73 % | 70 % |
| 50° | 99 % | 90 % |
| 55° | 100 % | 100 % (le volet roulant reste ouvert) |

Un soleil arrivant de biais parcourt une trajectoire plus longue jusqu'au sol : à une hauteur de 40° avec le soleil à 45° sur
le côté, la position est de 98 %, utilisée 90 %. La position change au maximum une fois toutes les 15 minutes. La formule se trouve dans
[Fonctionnement](how-it-works.md#heat-protection).

### Profil d'horizon {#horizon-profile}

Les bâtiments et les arbres masquent un soleil bas à différentes hauteurs selon la direction. Par une soirée dégagée, lorsque le soleil
disparaît derrière un obstacle alors que la protection contre la chaleur ou l'éblouissement maintient le volet roulant baissé, appuyez sur le bouton *Le soleil
a quitté la fenêtre*. La direction du soleil et sa hauteur (plus 0,1°) forment un point. Supposons que vous enregistriez deux
points sur deux soirées : direction 200° à une hauteur de 25,0° (un grand arbre) et direction 230° à 12,0° (un
toit plus bas). La *Hauteur minimale du soleil* est de 0° :

| Direction du soleil | Horizon utilisé | Pourquoi |
|---|---|---|
| 184° | aucun (0°) | plus de 15° avant le premier point |
| 185° | 25,0° | le premier point s'applique jusqu'à 15° avant lui-même |
| 200° | 25,0° | le point lui-même |
| 215° | 18,5° | à mi-chemin entre les deux points : 25 − (25 − 12) × 15 / 30 |
| 230° à 245° | 12,0° | le dernier point s'applique jusqu'à 15° au-delà |
| 246° | aucun (0°) | plus de 15° après le dernier point |

La valeur la plus élevée entre l'horizon et la *Hauteur minimale du soleil* s'applique : avec une *Hauteur minimale du soleil* de 15°, le soleil dans
la direction 235° doit être au-dessus de 15°, et non 12°. Un nouveau point à moins de 3° de direction d'un point existant remplace
ce dernier. *Reconfigurer → Horizon* affiche le tableau pour le corriger.
