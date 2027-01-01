<!-- source: 6a158f7affca -->
# Entités {#entities}

Les noms suivent le réglage *Langue* de l'intégration (ou la langue du système de Home Assistant).

## Contrôleur de base {#base-controller}

![Page d'appareil et entités du contrôleur de base](images/ha-device-base.png)

| Entité | Affiche ou fait |
|---|---|
| sensor *Facteur solaire* | puissance PV ou éclairement en % de sa valeur par ciel dégagé apprise pour cette position du soleil ; attributs `source` (`learned`, `pv_peak`, `pv_peak_weather`, `lux_learned`, `lux_limit`, `weather`, `geometry`), `sun_source`, `weather`, `cloud_coverage` (%, issu de l'entité météo, pour la carte), `lux`, `sun_azimuth`, `sun_elevation`, `learned_days` (jours avec des données pour la position actuelle du soleil) et `learned_days_needed` (7 : à partir de là, `source` vaut `learned`) |
| sensor *Maximum prévu* | température maximale d'aujourd'hui issue des prévisions quotidiennes de l'entité météo ; attribut `date` |
| binary_sensor *Ensoleillé* | facteur solaire au-dessus du seuil (avec hystérésis) |
| binary_sensor *Jour chaud* | le maximum prévu d'aujourd'hui atteint la limite de jour chaud de base ; attributs `forecast_max`, `limit` |
| binary_sensor *Week-end ou jour férié* | aujourd'hui utilise les horaires de week-end ; attribut `holiday` (son nom) |
| binary_sensor *Tempête* | tempête (voir [Fonctionnement](how-it-works.md#storm)) ; attributs `source` (vent ou rafale), `value`, `since`, `until`, `wind`, `gust` (km/h) |
| binary_sensor *Gel* | gel : aucun déplacement automatique ; attribut `since` |
| binary_sensor *Hiver* | mode hiver actif ; attributs `mean_24h`, `mode` |
| binary_sensor *Absent* | activé tant que la maison est considérée comme absente : personne à la maison pendant la durée *Absent après*, ou vacances ; attribut `since` (moment où la maison est devenue absente ; vide si présent). Pas de classe d'appareil, car *Présence* signifierait le contraire |
| switch *Vacances* | activé : mode vacances. La maison est immédiatement considérée comme absente et les horaires du programme se décalent de façon aléatoire chaque jour. Seul vous ou une automatisation pouvez l'activer ; l'intégration ne le fait jamais. Conservé après un redémarrage |
| select *Mode hiver* | *Auto* (selon la moyenne sur 24 heures), *Activé*, *Désactivé* |
| switch *Grasse matinée (tous les volets roulants)* | active ou désactive la grasse matinée pour chaque volet roulant |
| switch *Commande automatique (tous les volets roulants)* | désactivé : aucun volet roulant ne bouge de lui-même, **même en cas de tempête** ; la commande manuelle fonctionne toujours. Réactivé : chaque volet roulant se déplace immédiatement vers sa position souhaitée. Les interrupteurs *Commande automatique* propres aux volets roulants conservent leur état |

## Chaque volet roulant {#each-shutter}

![Page d'appareil et entités d'un volet roulant](images/ha-device.png)

| Entité | Affiche ou fait |
|---|---|
| cover *Volet roulant* (pour un store vénitien : *Store vénitien*) | la position réelle (étalonnée) ; ouvrir, fermer, arrêter et définir la position agissent comme une action manuelle. *En cours d'ouverture*/*en cours de fermeture* pendant le déplacement. Attributs `module_position`, `direction`, `calibrated`, `slit`, `physical_cover` (l'identifiant d'entité du cover qu'il déplace). Un store vénitien a la classe d'appareil *blind* et affiche la position d'inclinaison lorsque son cover en indique une |
| number *Ouverture* | l'ouverture réelle en % ; la définir déplace le volet roulant à cette valeur (manuel, ignore la position maximale) |
| number *Position maximale* | la commande automatique n'ouvre jamais le volet roulant au-delà |
| number *Position minimale* | la commande automatique ne ferme jamais le volet roulant au-delà |
| number *Position de protection contre la chaleur* | position pendant la protection contre la chaleur |
| number *Position anti-éblouissement* | position pendant la protection anti-éblouissement |
| number *Éblouissement à partir de* | facteur solaire (%) à partir duquel le soleil est considéré comme vif pour la protection anti-éblouissement |
| switch *Commande automatique* | désactivé : l'intégration ne déplace pas ce volet roulant ; activé : il se déplace immédiatement vers la position souhaitée |
| switch *Protection contre la chaleur* | protection contre la chaleur pour ce volet roulant |
| switch *Protection anti-éblouissement* | protection anti-éblouissement pour ce volet roulant (désactivée par défaut) |
| switch *Grasse matinée* | reste fermé lors des prochaines phases de fente et de jour ; prend fin lors d'une action manuelle ou à l'heure *Grasse matinée jusqu'à*. S'il est activé aujourd'hui après cette heure, il s'applique pour demain matin. Conservé après un redémarrage |
| binary_sensor *Bloqué* (diagnostic) | activé lorsqu'un déplacement n'a pas abouti, même après un second essai ; attributs `target`, `position` (positions du module). Un problème de réparation signale la même chose ; les deux disparaissent au prochain déplacement qui aboutit (voir [Fonctionnement](how-it-works.md#did-the-move-arrive)) |
| select *Verrouillage* | *Aucun*, *Maintenir*, *Forcer l'ouverture* ou *Forcer la fermeture* : affiche le verrouillage du volet roulant et permet d'en définir un sans heure de fin ; attribut `until` (heure de fin d'un verrouillage défini avec une durée, vide sinon). Voir [Verrouillage](how-it-works.md#locks) et l'[action](actions.md) |
| button *Reprendre la commande automatique* | met fin à une pause manuelle ainsi qu'à un verrouillage, et déplace le volet roulant vers la position souhaitée |
| button *Le soleil a quitté la fenêtre* | enregistre l'endroit où le soleil quitte la fenêtre actuellement comme un point de son [horizon](how-it-works.md#sun-on-the-window) |
| sensor *Raison* | pourquoi le volet roulant se trouve là où il est : inactif, commande automatique désactivée, commande automatique en pause (tous les volets roulants), manuel, étalonnage en cours, soleil, programme, grasse matinée, tempête, gel, limite de chaleur, limite de froid, hiver, éblouissement, verrouillé, protection anti-enfermement, aération. Attributs `target_position`, `max_position`, `min_position`, `moves_since_end`, `reference_run` (une course de référence est en cours), `slat_step` (store vénitien : `pending`, `done` ou `none`), `language`, `decision` (ce que chaque règle a proposé, voir [Fonctionnement](how-it-works.md#rules-and-priorities)) |
| sensor *Prochaine action* | heure du prochain changement de phase ; attributs `phase`, `position`, `following` (les deux suivants), `overrides`, et avec un capteur de lumière `light_gate` (`off`, `waiting`, `passed`, `fallback`), `light_level` et `light_released` (la [lumière du jour](configuration.md#daylight-gate)) |
| sensor *Phase* | nuit, fente, jour ou crépuscule |
| sensor *État* | fermé, fente (espaces ouverts, lame sur l'appui), partiellement ouvert, ouvert ; attributs `opening`, `module_position` |
| sensor *Étalonnage* (diagnostic) | étalonné ou non ; les points, le modèle et la précision par sens |
| binary_sensor *Soleil sur la fenêtre* | le soleil est devant la fenêtre et n'est pas bloqué (géométrie uniquement) ; attributs `phase` et `glare_phase` (état de la protection contre la chaleur et anti-éblouissement : `open`, `pending`, `shading` ou `leaving`), `window_azimuth`, `window_tilt`, `incidence`, `shading_from_depth` (avec les champs de la pièce), `horizon` (la hauteur de soleil la plus basse dans la direction actuelle du soleil, avec un horizon) ; avec un capteur de lumière de façade également `sunny`, `sun_factor`, `lux`, `source` |
| binary_sensor *Pause manuelle* | la commande automatique est suspendue après une action manuelle ; attributs `since`, `until`, `source` |

Le tracé de décision (decision trace) comprend une ligne *contacts* tant qu'un contact ouvert ou basculé applique un plancher anti-enfermement ou d'aération, ainsi que pendant la minute de maintien après la fermeture.

**Réglages et entités.** *Position maximale*, *Position minimale*, *Position de protection contre la chaleur*, *Position anti-éblouissement*, *Éblouissement à partir de* et les interrupteurs *Protection contre la chaleur* et *Protection anti-éblouissement* démarrent avec la valeur issue de *Réglages* du volet roulant (*Commande automatique* commence activée). Après avoir modifié l'entité, sa valeur est conservée ; modifier le champ dans *Réglages* par la suite ne l'écrase pas. Exemple : *Position maximale* est à 100 % dans *Réglages* ; vous définissez le nombre à 80 % ; une modification ultérieure dans *Réglages* à 90 % laisse le nombre à 80 %. Définissez-le sur l'entité.
