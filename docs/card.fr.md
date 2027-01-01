<!-- source: 6161fc708e6a -->
# Carte Lovelace {#lovelace-card}

L'intégration fournit une carte et l'ajoute à chaque tableau de bord : aucune ressource à ajouter. Choisissez **Smart Shutter** dans le sélecteur de cartes, ou ajoutez-la en YAML.

![Un volet roulant](images/card-light.png)

## Un volet roulant {#one-shutter}

```yaml
type: custom:smart-shutter-card
device_id: <l'appareil du volet roulant>
```

Pour utiliser la carte en YAML, copiez l'*appareil* du volet roulant depuis l'adresse de la page de l'appareil ou choisissez-le dans l'éditeur de carte.

- **Illustration :** le volet roulant à sa position réelle (étalonnée). Faites glisser la poignée bleue sur la lame finale vers le haut ou vers le bas : une lame ombrée indique la cible, relâcher déplace le volet roulant jusqu'à celle-ci. Seule la poignée déplace le volet roulant, de sorte que faire défiler sur l'illustration avec un téléphone ne fait rien. Cela compte comme une action manuelle, donc la commande automatique se met en pause (voir *Commande manuelle*). En cas de tempête, la cible s'aligne automatiquement sur complètement ouvert ou complètement fermé.
- **Clavier :** sélectionnez l'illustration (focus) ; ↑/↓ 5 %, Page précédente/suivante 25 %, Début (Home) ouvert, Fin (End) fermé, Entrée pour déplacer, Échap pour annuler.
- **Lames :** de la lumière apparaît entre les lames dès que le volet roulant n'est pas complètement fermé, y compris en position d'entrebâillement (lame finale sur l'appui, fentes ouvertes) ; ce n'est qu'en position complètement fermée qu'elles sont pressées les unes contre les autres.

    ![La position d'entrebâillement](images/card-slit.png)

- **La vue à travers la fenêtre :** un paysage dessiné derrière le volet roulant avec la lumière réelle (nuit étoilée, crépuscule, jour), la météo (nuages, pluie, neige, brouillard, éclairs), le soleil et la lune (avec sa phase) à leur place tels que vus à travers cette fenêtre, les feuilles selon la saison et des arbres qui oscillent avec le vent (plus fort en cas de tempête). Complètement fermé, vous ne voyez rien ; sinon, la vue apparaît à travers les fentes et sous la lame finale. Avec les animations réduites (reduced motion), tout reste immobile.
    - **Par fenêtre :** chaque orientation de fenêtre possède son propre paysage, le ciel est plus clair et plus chaud du côté du soleil, et un arc en pointillés montre la trajectoire du jour du soleil d'est en ouest, pour autant que cette fenêtre le voie (une fenêtre au nord n'en voit aucun en hiver).
    - **Des nuages assortis à la lumière :** la quantité de nuages suit la couverture nuageuse. En journée, la lumière mesurée (puissance PV ou capteurs de lumière, ou le capteur de lumière de façade propre à la fenêtre) compte trois fois plus que l'entité météo, qui fournit des prévisions pour une zone étendue. Un soleil visible qui n'est pas vif a un nuage gris devant lui ; lorsque le soleil perce pendant un moment, le nuage glisse sur le côté.

| Journée d'été | Tempête d'automne | Pleine lune | Neige |
|---|---|---|---|
| ![Été](images/card-view-summer.png) | ![Tempête](images/card-view-storm.png) | ![Nuit](images/card-view-night.png) | ![Neige](images/card-view-snow.png) |

- **Position maximale :** un repère orange à gauche de la fenêtre lorsqu'elle est inférieure à 100 %.
- **Position minimale :** un repère orange à gauche de la fenêtre lorsqu'elle est supérieure à 0 %.

    ![La position minimale](images/card-minimum.png)

- **Boutons :** Ouvrir, Stop, Fermer.
- **État :** position, pourquoi le volet roulant se trouve là où il est (soleil, programme, grasse matinée, manuel jusqu'à …, tempête, gel, hiver, porte ouverte, fenêtre basculée), et les deux prochaines actions du programme. **Pourquoi ?** détaille ce que chaque règle a proposé, avec celle qui a tranché en gras : *Protection anti-éblouissement : au plus 40 % (facteur solaire 100 % ≥ 55 %)*, *Protection contre la chaleur : pas chaud (9,5 °C < 22 °C)* (températures selon votre système d'unités, par ex. *49.1 °F < 71.6 °F*), *Contacts de fenêtre et de porte : au moins 100 % (ouvert)*.
- **Interrupteurs et boutons :** *Automatique* et *Grasse matinée* ; *Reprendre* pendant une pause manuelle ; *Le soleil a quitté la fenêtre* tant que le soleil a abaissé le volet roulant, par protection contre la chaleur ou anti-éblouissement (enregistre un point de l'horizon de la fenêtre).

En dessous de 360 px de largeur, l'état se déplace sous l'illustration.

![Glissement](images/card-drag.png) ![Étroit, en néerlandais](images/card-narrow.png)

## Stores vénitiens {#venetian-blinds}

Un store vénitien (expérimental) est dessiné avec des lamelles séparées, ouvertes ou fermées : d'après la position
d'inclinaison lorsque le cover en a une, sinon ouvertes après la brève montée qui les ouvre. La carte montre les
lamelles ; elle ne les commande pas.

| Lamelles ouvertes | Lamelles fermées |
|---|---|
| ![Lamelles ouvertes](images/card-blind-open.png) | ![Lamelles fermées](images/card-blind-closed.png) |

## Tous les volets roulants {#all-shutters}

Choisissez le **contrôleur de base** comme appareil : une tuile par volet roulant avec une petite illustration, sa position et sa raison, ainsi que ouvrir/stop/fermer. Toucher une tuile ouvre la boîte de dialogue du volet roulant. *Grasse matinée (tous)* et les avertissements de tempête et de gel se trouvent en haut.

```yaml
type: custom:smart-shutter-card
device_id: <l'appareil du contrôleur de base>
```

![Tous les volets roulants](images/card-overview.png)

## Langue {#language}

| Option | Signification |
|---|---|
| carte `language: en`, `nl`, `de`, `fr`, `es`, `pt`, `it`, `zh-Hans`, `ko`, `ja` ou `th` | cette carte dans cette langue |
| aucune | *Configurer → Langue* de l'intégration ; avec *Langue du système*, la langue de votre profil |

```yaml
type: custom:smart-shutter-card
device_id: <l'appareil du volet roulant>
language: nl
```

Une variante régionale utilise le jeu le plus proche (`pt-BR` → portugais, `zh-Hant` → chinois simplifié, `de-CH` → allemand) ; toute autre langue s'affiche en anglais.

Le réglage de langue de l'intégration nomme également ses entités. Les écrans de réglages et les valeurs d'état dans les cartes propres à Home Assistant suivent toujours la langue de votre profil.

## Thème sombre {#dark-theme}

![Sombre](images/card-dark.png)
