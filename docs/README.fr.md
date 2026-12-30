<!-- source: 0cd1c61346cb -->
# Documentation {#documentation}

Smart Shutter Control est une intégration Home Assistant qui déplace vos volets roulants en fonction du soleil, de la chaleur,
de la météo et du moment de la journée, et les laisse tranquilles lorsque vous les actionnez manuellement.

![Un tableau de bord avec la carte pour tous les volets roulants et deux volets roulants individuels](images/dashboard-light.png#gh-light-mode-only)
![Un tableau de bord avec la carte pour tous les volets roulants et deux volets roulants individuels](images/dashboard-dark.png#gh-dark-mode-only)

| ![La carte d'un store vénitien, lames ouvertes et fermées](images/card-blind-open.png) | ![La carte d'un store vénitien, lames ouvertes et fermées](images/card-blind-closed.png) |
|---|---|

*Un store vénitien dans la carte : lames ouvertes et lames fermées.*

| Page | Contenu |
|---|---|
| [Installation](installation.md) | HACS, le contrôleur de base, ajouter des volets roulants |
| [Configuration](configuration.md) | chaque réglage du contrôleur de base et d'un volet roulant, avec sa valeur par défaut et son effet |
| [Étalonnage](calibration.md) | faire en sorte que 50 % corresponde vraiment à la mi-hauteur de la fenêtre |
| [Entités](entities.md) | ce que chaque entité affiche ou fait |
| [Fonctionnement](how-it-works.md) | règles et priorités, géométrie du soleil, nuages, commande manuelle, tempête, gel, hiver |
| [La carte](card.md) | la carte Lovelace |
| [FAQ et dépannage](faq.md) | questions fréquentes et problèmes courants |
| [Architecture](architecture.md) | structure du code avec diagrammes UML, pour les développeurs |
| [Conceptions](design/) | la conception de chaque fonctionnalité, telle qu'approuvée avant sa réalisation |

## Soutenir le développement {#support-the-development}

Smart Shutter Control est gratuit et open source, et il est développé sur mon temps libre. Chaque version demande de nombreuses heures :
de nouvelles fonctionnalités, des correctifs pour les problèmes que vous signalez, des tests avec chaque nouvelle version de Home Assistant, et cette
documentation avec ses exemples et captures d'écran. En plus du temps passé, il y a de véritables coûts : des moteurs de volets roulants,
des capteurs et une installation de test pour essayer chaque modification avant qu'elle n'arrive chez vous, ainsi que les outils pour concevoir
et tester l'ensemble.

Si l'intégration garde votre maison au frais en été et au chaud en hiver, pensez à m'offrir un café.
Votre soutien me permet de continuer à la développer activement. Merci beaucoup !

<a href="https://www.buymeacoffee.com/abroeders"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy me a coffee" height="50"></a>
