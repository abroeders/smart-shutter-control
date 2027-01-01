<!-- source: 56ddeee7bd0c -->
# FAQ et dépannage {#faq-and-troubleshooting}

## Questions fréquentes {#faq}

**Remplace-t-il la commande propre à mes modules de volets roulants ?**
Non. Il déplace vos entités `cover` existantes. Les interrupteurs muraux et télécommandes continuent de fonctionner ; l'intégration le détecte et se met en pause (voir [commande manuelle](how-it-works.md#manual-operation)).

**Ai-je besoin de panneaux PV ?**
Non. Choisissez plutôt des capteurs de lumière (lux) comme source d'ensoleillement, ou aucune : l'intégration utilise alors l'entité météo, et sinon uniquement la géométrie (la protection contre la chaleur agit alors dès que le soleil brille sur la fenêtre et qu'il fait chaud).

**Quel capteur de lumière fonctionne bien ?**
Un capteur mesurant le soleil direct : 50 000–100 000 lx. De nombreux détecteurs de mouvement s'arrêtent à quelques milliers de lux ; la page des sources affiche la valeur maximale de chaque capteur au cours des 30 derniers jours et avertit lorsqu'il sature probablement.

**Dois-je étalonner ?**
Non, mais sans étalonnage, 50 % signifie la moitié du temps de course, ce qui se situe généralement bien en dessous de la mi-hauteur, et la fente utilise une position fixe du module (20 %).

**Un volet roulant peut-il avoir des horaires différents ?**
Oui : *Reconfigurer → Remplacements du programme*. Tout ce que vous laissez sur *Hériter* suit le programme de base.

**Comment empêcher l'intégration de déplacer un volet roulant ?**
Désactivez son interrupteur *Commande automatique*.

**Puis-je l'utiliser dans des automatisations ?**
Oui. Utilisez l'entité cover du volet roulant créée par l'intégration (ses déplacements comptent comme manuels), les interrupteurs *Commande automatique* et *Grasse matinée*, ainsi que le bouton *Reprendre la commande automatique*.

**Comment fermer tous les volets roulants lors d'une alerte à la grêle, ou les laisser tranquilles pendant que je lave les vitres ?**
Verrouillez-les depuis une automatisation avec l'action `smart_shutter_control.set_lock` : *Forcer la fermeture* pendant un moment, *Forcer l'ouverture*, ou *Maintenir* pour les laisser là où ils sont. La tempête et le gel restent prioritaires, et une porte ouverte relève toujours un volet roulant fermé. Voir [Actions](actions.md).

**Comment déterminer l'orientation de ma fenêtre ?**
Plaquez une application de boussole à plat contre la vitre avec son bord supérieur pointant vers l'extérieur : la mesure donne la direction. Le sud est à 180°, l'ouest à 270°. Une fenêtre orientée à 20° à l'ouest du sud est à 200°. Avec une mauvaise valeur, le soleil brille sur la fenêtre au mauvais moment de la journée : vérifiez le capteur binaire *Soleil sur la fenêtre* à midi (sud) ou le soir (ouest). Plus d'informations dans [Configuration](configuration.md#window-direction-tilt-and-sun-elevations).

**Quelle est la différence entre *Position maximale* et *Position ouverte* ?**
*Position ouverte* est ce que le programme demande pendant la phase de jour. *Position maximale* plafonne toute cible automatique (sauf la fermeture). Avec une *Position ouverte* de 100 % et une *Position maximale* de 80 %, le volet roulant s'ouvre à 80 % ; avec une *Position ouverte* de 60 % et un maximum de 80 %, à 60 %. Voir [Position maximale](configuration.md#maximum-position).

**Deux règles se contredisent. Laquelle l'emporte ?**
Celle avec le numéro de priorité le plus faible, sauf que la protection contre la chaleur et anti-éblouissement ne font qu'abaisser le volet et que la position la plus basse l'emporte. La tempête, le gel, le verrouillage, les limites de température et la pause manuelle sont prioritaires. Voir [Quelle règle l'emporte](how-it-works.md#which-rule-wins-examples).

**J'ai modifié une valeur dans les Réglages du volet roulant, mais rien ne change.**
La position maximale, les positions de protection contre la chaleur et anti-éblouissement, *Éblouissement à partir de* et les interrupteurs *Protection contre la chaleur* et *Protection anti-éblouissement* sont également des entités. Une fois que vous avez modifié l'entité, sa valeur est conservée. Modifiez-la sur l'entité (voir [Entités](entities.md#each-shutter)).

**Grasse matinée : que fait-elle ?**
L'interrupteur *Grasse matinée* maintient le volet roulant fermé lors des prochaines phases de fente et de jour, jusqu'à l'heure *Grasse matinée jusqu'à* (par exemple 09:00) ou jusqu'à une action manuelle. S'il est activé aujourd'hui après 09:00, il s'applique pour demain matin.

**Pourquoi le volet roulant ne s'ouvre-t-il pas complètement ?**
Vérifiez la *Position maximale* et la *Position ouverte* du programme. La commande automatique ne dépasse jamais la position maximale ; à la main, c'est possible.

<a id="why-does-the-shutter-never-show-closed"></a>
**Pourquoi le volet roulant n'apparaît-il jamais *fermé* ?**
Avec une *Position minimale* (ou une *Position de nuit* supérieure à 0 %, ou *Fente de nuit*), le volet roulant s'arrête avant 0 %, et
Home Assistant n'affiche un cover comme *fermé* qu'à 0 %. Une automatisation qui attend *fermé* ne se déclenche jamais ; utilisez plutôt la
position, par exemple *la position actuelle est au plus 25*.

**Pourquoi le volet roulant descend-il d'abord complètement, puis remonte-t-il un peu ?**
C'est *d'abord fermé* : quand la phase de nuit amène un volet roulant à une position supérieure à 0 %, il se ferme d'abord complètement pour que le
module corrige son estimation de position, puis va à la position. Après *Course de référence après* mouvements sans atteindre une extrémité,
il en va de même pour tout mouvement. Mettez *Course de référence après* à 0 pour désactiver le comptage (la nuit continue de fermer
d'abord). Voir [Volets roulants qui n'atteignent jamais une extrémité](calibration.md#shutters-that-never-reach-an-end).

**Mes volets roulants sont descendus pour éblouissement par un matin gris. Pourquoi ?**
Au cours des premières semaines, l'intégration n'a pas encore appris la puissance PV par ciel dégagé pour chaque position du soleil (attribut `learned_days` du facteur solaire inférieur à `learned_days_needed`) et utilise une courbe approximative à partir de la puissance crête PV. Définissez l'*Inclinaison des panneaux* et l'*Orientation des panneaux* (reconfigurez le contrôleur de base) afin que cette courbe corresponde ; tant qu'elle est récente, une entité météo signalant un ciel nuageux empêche également de considérer le soleil comme vif. Sans entité météo, ajoutez-en une ou augmentez *Éblouissement à partir de* pour les premières semaines.

**J'ai arrêté ou inversé le volet roulant pendant qu'il bougeait, et il est reparti en arrière. Pourquoi ?**
Depuis le #108, une inversion pendant un déplacement automatique est reconnue comme une action manuelle. L'arrêt à mi-course n'est reconnu qu'avec un capteur de puissance du moteur ; sans lui, l'intégration ne peut distinguer un arrêt d'un module lent et renvoie sa position une nouvelle fois. Actionnez à nouveau l'interrupteur, ou utilisez ensuite le bouton *Reprendre la commande automatique*.

**Pourquoi mon volet roulant s'est-il ouvert 20 minutes trop tôt ?**
Probablement le mode vacances : avec l'interrupteur *Vacances* activé (voir le capteur binaire *Absent* et le tracé de décision du programme, `shift_morning` et `shift_evening`), chaque heure du programme se décale jusqu'à la valeur de *Vacances : décalage horaire jusqu'à* minutes (30 par défaut), différente chaque jour, pour que la maison paraisse habitée. Désactivez *Vacances*, ou réglez le décalage à 0, pour obtenir des horaires exacts. Voir [Absence et vacances](how-it-works.md#away-and-holiday).

**L'intégration apprend-elle ? Combien de temps cela prend-il ?**
Oui. Elle apprend la valeur par ciel dégagé de votre puissance PV ou de vos capteurs de lumière par position du soleil : environ une semaine pour les positions par lesquelles le soleil passe quotidiennement en ce moment, et les positions d'une autre saison au cours de cette saison-là. D'ici là, elle fait une estimation. Voir [Apprentissage](how-it-works.md#learning-the-first-weeks).

**Quelle puissance crête PV dois-je saisir : les panneaux ou l'onduleur ?**
Les panneaux : la somme de leurs puissances nominales en Wc (20 × 400 Wc = 8 kWc), même si l'onduleur a une puissance nominale inférieure, et pour tous les systèmes dont vous avez ajouté les capteurs PV. Une valeur trop faible fait que le facteur solaire atteint trop facilement 100 % au cours des premières semaines. Modifiez-la sous *Reconfigurer* du contrôleur de base.

**Il fait beau et le soleil est sur la fenêtre, mais le volet roulant ne descend pas. Pourquoi ?**
La protection contre la chaleur a également besoin de chaleur : une température extérieure à partir de 22 °C ou une température de pièce à partir de 24 °C (ou une prévision de jour chaud ; tant que personne n'est à la maison, les deux limites sont inférieures de 3 °C). Lors d'une journée ensoleillée mais fraîche, le volet reste délibérément ouvert. Pour le soleil rasant et éblouissant de l'automne et de l'hiver, activez la *Protection anti-éblouissement*. La liste de décision (*Pourquoi ?* sur la carte) affiche `too_cold` avec les valeurs.

**Les jours fériés de mon calendrier contiennent des événements comme la fête des mères.**
Un calendrier issu d'un agenda en ligne répertorie souvent des célébrations en plus des jours fériés légaux. *Configurer → Jours fériés*, deuxième étape : décochez les jours qui sont pour vous des jours ouvrés.

**Mon capteur de lumière semble s'arrêter à quelques milliers de lux.**
De nombreux détecteurs de mouvement ne mesurent la lumière que jusqu'à quelques milliers de lux : ils saturent sous n'importe quelle lumière du jour. Lorsque vous choisissez des capteurs de lumière, le formulaire affiche la valeur maximale de chaque capteur au cours des 30 derniers jours et avertit si l'un d'eux reste sous 10 000 lx. Utilisez un capteur extérieur atteignant 50 000 lx ou plus, ou choisissez la puissance PV.

**Quel capteur de vent dois-je utiliser ?**
Un anémomètre abrité donne des mesures trop faibles. La page tempête affiche les valeurs les plus élevées des 30 derniers jours ; définissez les limites d'après celles-ci. Une valeur de rafale provenant d'un service météo est souvent plus représentative.

**Les volets roulants s'ouvrent ou se ferment plus tard que ne l'indique le programme. Pourquoi ?**
Lorsque la [lumière du jour](configuration.md#daylight-gate) est activée, un changement attend le niveau de luminosité. Le sensor *Prochaine action* affiche `light_gate` : `waiting` signifie que le niveau n'est pas encore atteint. Le volet se déplace dans tous les cas à *Ouvrir au plus tard* ou *Fermer au plus tard*.

**Puis-je utiliser la lumière du jour sans capteur de lumière ?**
Non. Les pages de lumière du jour ne proposent leurs réglages qu'avec un capteur de lumière, soit celui du contrôleur de base, soit celui du volet roulant. Sans capteur, le programme fonctionne selon l'horloge et le soleil.

### Le store remonte un peu après la protection solaire {#the-blind-goes-up-a-little-after-sun-protection}

C'est la *Brève montée* qui ouvre les lamelles d'un store vénitien. Désactivez *Lamelles* si vous voulez qu'elles restent
fermées, mettez à 0 la durée de cette situation, ou choisissez-en une plus courte. Voir
[Stores vénitiens](configuration.md#venetian-blinds).

### Les lamelles ne s'ouvrent pas un matin sombre {#the-slats-do-not-open-on-a-dark-morning}

*Matin sombre* nécessite la lumière du jour avec un capteur de lumière, une valeur supérieure à 0 et le store à la position de
la nuit. Après une action manuelle, la commande automatique se met d'abord en pause. Une brève montée ne donne aucun pas une fois que le store
est monté.

### Puis-je recevoir une notification en cas de tempête ? {#can-i-get-a-notification-in-a-storm}

L'intégration n'envoie pas de messages elle-même. Utilisez le capteur de tempête du contrôleur de base dans une
automatisation (votre entité et votre action de notification peuvent porter d'autres noms) :

```yaml
triggers:
  - trigger: state
    entity_id: binary_sensor.smart_shutter_control_storm
    from: "off"
    to: "on"
    id: storm
  - trigger: state
    entity_id: binary_sensor.smart_shutter_control_storm
    from: "on"
    to: "off"
    id: calm
actions:
  - action: notify.mobile_app_my_phone
    data:
      message: "{{ 'Tempête : les volets et stores remontent' if trigger.id == 'storm' else 'La tempête est finie' }}"
```

## Dépannage {#troubleshooting}

| Problème | À vérifier |
|---|---|
| Le volet roulant ne se déplace pas | sensor *Raison* : désactivé (interrupteur *Commande automatique*), manuel (bouton *Reprendre la commande automatique*), gel, ou le volet roulant est déjà à sa cible |
| Il repart en arrière après que je l'ai déplacé | *Après une action manuelle* est réglé sur *Ignorer*, ou une tempête est active, ou une limite de température (*Fermer au-dessus de* / *Fermer en dessous de*) s'applique : elles ont priorité sur la pause manuelle |
| Il monte et descend au passage des nuages | augmentez *Ouvrir après*, ou diminuez *Ensoleillé à partir de* |
| Le soleil bas d'hiver brille dans la pièce | activez la *Protection anti-éblouissement* pour ce volet roulant ; définissez la *Position anti-éblouissement* et *Éblouissement à partir de* |
| La protection contre la chaleur ne se déclenche jamais | capteur binaire *Soleil sur la fenêtre* (orientation de la fenêtre, hauteurs du soleil) ; sensor *Facteur solaire* ; limites de chaleur |
| Les jours fériés sont manquants | *Configurer → Jours fériés* : choisissez le calendrier, puis la seconde étape liste ses jours. Un calendrier dont le chargement est tardif est relu dès qu'il devient disponible |
| L'étalonnage s'arrête prématurément ou attend longtemps | configurez ou vérifiez le *Capteur de puissance du moteur* (il doit mesurer environ 0 W au repos), ou mesurez le *Temps de course* |
| Le volet reste en *ouverture* ou en *fermeture* | le *Capteur de puissance du moteur* est resté bloqué au-dessus de 5 W (le rapport de 0 W s'est perdu). Il n'est plus pris en compte quand il n'a rien signalé pendant temps de course × 1,5 + 30 s (180 s sans temps de course), au plus tard une minute après. Exemple : temps de course 40 s, soit 90 s après le dernier rapport |
| La carte n'est pas dans le sélecteur de cartes | rechargez le navigateur (après une mise à jour, l'ancienne carte peut être conservée en cache) |
| Le formulaire de réglage refuse une valeur | le message indique laquelle : une direction doit être comprise entre 0 et 360°, la hauteur minimale du soleil sous la hauteur maximale, une position d'étalonnage entre 1 et 99 sans doublon, une ligne de jour férié sous la forme `2026-12-24 nom` ou `12-31 nom` |
| Les noms d'entités sont dans la mauvaise langue | *Configurer → Langue* ; les noms que vous avez personnalisés vous-même sont conservés |

**Journaux :** ajoutez à `configuration.yaml` et redémarrez :

```yaml
logger:
  logs:
    custom_components.smart_shutter_control: debug
```

**Diagnostics :** *Paramètres → Appareils et services → Smart Shutter Control → ⋮ → Télécharger les données de diagnostic* génère un unique fichier JSON pour le contrôleur de base et chaque volet roulant : les réglages, les valeurs d'ensoleillement et de météo, et pour chaque volet roulant sa position, sa phase, sa raison, la décision de chaque règle, la prochaine action et la dernière commande. Les coordonnées, le nom du lieu et les entités de personnes et de device trackers sont remplacés par `**REDACTED**`. Les noms des volets roulants et les autres identifiants d'entités restent dans le fichier, donc ouvrez-le et vérifiez-le avant de le joindre à un ticket. Le sensor *Étalonnage* (attributs) et l'historique de *Raison* montrent également ce que l'intégration a décidé et pourquoi.
