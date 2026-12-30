<!-- source: a0b4bfb5f3ce -->
# Installation {#installation}

## Prérequis {#requirements}

- Home Assistant 2026.3 ou ultérieur.
- Des volets roulants sous forme d'entités `cover` qui peuvent être **réglées sur une position** (par exemple des modules de volet roulant Z-Wave, Zigbee ou Shelly). L'intégration ne communique pas elle-même avec le matériel ; elle déplace ces covers.
- Un capteur de température extérieure.
- Recommandé : un ou plusieurs capteurs de puissance PV ou capteurs de lumière extérieurs (lux), utilisés pour déterminer si le soleil brille réellement (d'un seul type, jamais les deux ; voir [Configuration](configuration.md)), un capteur de vitesse du vent ou de rafales (tempête), et un capteur de puissance sur chaque module de volet roulant (étalonnage et détection de commande manuelle). Facultativement, un capteur de lumière à une fenêtre, qui décide pour ce volet roulant seul s'il y a du soleil.

## Installer depuis le Marketplace (Home Assistant 2026.11 et ultérieur) {#install-from-the-marketplace-home-assistant-202611-and-later}

Smart Shutter Control est présent dans le propre catalogue du Marketplace.

1. *Paramètres → Marketplace*, recherchez **Smart Shutter Control**.
2. Ouvrez-le et sélectionnez **Installer**, vérifiez la version, **Installer**.
3. Redémarrez Home Assistant.

Le Marketplace nécessite un compte GitHub connecté (il en demande un la première fois).

## Installer avec HACS (Home Assistant 2026.3 à 2026.10) {#install-with-hacs-home-assistant-20263-to-202610}

1. HACS → recherchez **Smart Shutter Control** (catégorie *Intégration*), *Télécharger*.
2. Redémarrez Home Assistant.

Installation manuelle : copiez `custom_components/smart_shutter_control` dans votre dossier `config/custom_components/` et redémarrez.

## Ajouter le contrôleur de base {#add-the-base-controller}

*Paramètres → Appareils et services → Ajouter une intégration → Smart Shutter Control.*

![Smart Shutter Control dans la recherche d'Ajouter une intégration](images/ha-install-search.png)

1. **Nom**, par exemple *Maison*.

    ![Nommer le contrôleur de base](images/ha-install-name.png)

2. **Sources** (voir [Configuration](configuration.md#sources)) : température extérieure (requise), météo, capteurs de vitesse du vent et de rafales, et la source d'ensoleillement : *Puissance PV* (capteurs de puissance PV, puissance crête PV), *Capteurs de lumière (lux)* (capteurs de lumière, la limite « Ensoleillé à partir de ») ou *Aucune*. Une seconde page affiche uniquement les champs de la source d'ensoleillement choisie.

    ![Formulaire des sources du contrôleur de base](images/ha-install-sources.png)

Le contrôleur de base est un appareil à part entière. Il contient les réglages partagés par tous les volets roulants.

## Ajouter les volets roulants {#add-the-shutters}

Sur la page de l'intégration : **Ajouter un volet ou un store** (une fois par volet roulant).

![Formulaire Ajouter un volet ou un store](images/ha-install-shutter.png)

1. **Volet roulant** : l'entité cover existante ; elle doit prendre en charge le réglage d'une position. Chaque cover peut avoir un contrôleur.
2. **Orientation de la fenêtre** en degrés : 0 = nord, 90 = est, 180 = sud, 270 = ouest. Une application de boussole plaquée contre la vitre, tournée vers l'extérieur, la donne à quelques degrés près. Une fenêtre orientée sud-ouest est à 225°, une fenêtre légèrement à l'ouest du sud à 200° (plus d'exemples dans [Configuration](configuration.md#window-direction-tilt-and-sun-elevations)).
3. Les autres champs ont des valeurs par défaut adaptées ; voir [Configuration](configuration.md#a-shutter).

Chaque volet roulant devient un appareil rattaché au contrôleur de base avec ses propres entités, parmi lesquelles une nouvelle entité cover. Utilisez celle-ci dans les tableaux de bord et les automatisations : elle affiche et accepte des positions réelles (étalonnées), et ses commandes comptent immédiatement comme une action manuelle. Les déplacements via un interrupteur mural ou l'application propre au module sont également reconnus.

## Ensuite {#then}

- [Étalonnez](calibration.md) chaque volet roulant, pour que les positions soient des positions réelles.
- Vérifiez le [programme de base](configuration.md#schedule) (heures du matin et du soir).
- Ajoutez la [carte](card.md) à un tableau de bord.
- Désactivez toutes les automatisations qui déplaçaient déjà ces volets roulants, sous peine de conflits. Vous effectuez la transition volet par volet ? Désactivez l'interrupteur *Commande automatique* pour les volets roulants que vos automatisations continuent de gérer.
- Prévoyez une **période d'apprentissage** : pendant les premières semaines, l'intégration apprend la quantité de soleil que vos panneaux PV ou capteurs de lumière voient par ciel dégagé (voir [Apprentissage](how-it-works.md#learning-the-first-weeks)). D'ici là, elle fait une estimation à partir de la *Puissance crête PV* et de la météo ; saisissez donc correctement la puissance crête des panneaux.

## Mettre à jour et supprimer {#update-and-remove}

- Mise à jour : le Marketplace (ou HACS) affiche la nouvelle version sous *Paramètres → Mises à jour* ; installez-la et redémarrez. Après une mise à jour, rechargez le navigateur pour utiliser la nouvelle carte.
- Suppression : *Paramètres → Appareils et services → Smart Shutter Control → ⋮ → Supprimer*. Vos covers restent telles qu'elles sont.
