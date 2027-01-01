<!-- source: d6cc6f77f60b -->
# Actions {#actions}

## `smart_shutter_control.set_lock` {#smart_shutter_controlset_lock}

Verrouille un ou plusieurs volets roulants : le contrôleur les maintient, ou les force complètement ouverts ou complètement fermés, pendant un moment
ou jusqu'à ce que vous mettiez fin au verrouillage. La priorité d'un verrouillage parmi les règles et la manière dont il prend fin sont détaillées dans
[Fonctionnement](how-it-works.md#locks).

![L'action set_lock dans les Outils de développement](images/ha-action-set-lock.png)

Le sélecteur *Verrouillage* sur la page d'appareil de chaque volet roulant (voir [Entités](entities.md#each-shutter)) définit les mêmes modes
sans durée.

| Champ | Requis | Signification |
|---|---|---|
| target | oui | un ou plusieurs appareils de volet roulant de l'intégration (les appareils des volets roulants, pas le contrôleur de base) |
| `mode` | oui | `none` met fin au verrouillage ; `hold` : le contrôleur ne déplace pas le volet roulant ; `force_open` : complètement ouvert (100 %, y compris au-dessus de la *Position maximale*) ; `force_closed` : complètement fermé (0 %, y compris en dessous de la *Position minimale*) |
| `duration` | non | durée du verrouillage. Sans elle, le verrouillage dure jusqu'à ce qu'on y mette fin |

Un nouveau verrouillage sur un volet roulant déjà verrouillé remplace le précédent. Un appareil qui n'est pas un volet roulant de l'intégration renvoie
une erreur, et aucun volet roulant n'est alors verrouillé. Le sélecteur *Verrouillage* de chaque volet roulant affiche le verrouillage et permet d'en définir un
sans durée (voir [Entités](entities.md#each-shutter)).

La valeur `duration` est une durée au format `"02:00:00"` (deux heures) ou `"00:30:00"` (une demi-heure). Exemple : un mode `hold` de
`"01:00:00"` défini à 13:00 maintient `cover.living_room` là où il se trouve jusqu'à 14:00 ; il se déplace ensuite selon ce que demandent les règles
à ce moment-là. La durée d'un verrouillage est conservée après un redémarrage.

### Alerte à la grêle : fermer pendant deux heures {#hail-warning-close-for-two-hours}

```yaml
automation:
  - alias: "Shutters closed on a hail warning"
    triggers:
      - trigger: state
        entity_id: binary_sensor.hail_warning
        to: "on"
    actions:
      - action: smart_shutter_control.set_lock
        target:
          device_id:
            - 0a1b2c3d4e5f60718293a4b5c6d7e8f9 # Volet roulant salon
            - 9f8e7d6c5b4a39281706f5e4d3c2b1a0 # Volet roulant chambre
        data:
          mode: force_closed
          duration: "02:00:00"
```

### Nettoyage des vitres : ouvrir jusqu'à ce que vous ayez terminé {#washing-windows-open-until-you-are-done}

```yaml
script:
  windows_open:
    alias: "Shutters open for washing windows"
    sequence:
      - action: smart_shutter_control.set_lock
        target:
          device_id: 0a1b2c3d4e5f60718293a4b5c6d7e8f9 # Volet roulant salon
        data:
          mode: force_open

  windows_done:
    alias: "Washing windows done"
    sequence:
      - action: smart_shutter_control.set_lock
        target:
          device_id: 0a1b2c3d4e5f60718293a4b5c6d7e8f9
        data:
          mode: none
```

Utilisez le sélecteur de cible dans l'éditeur d'automatisations pour choisir les appareils ; il ne propose que des volets roulants de cette
intégration. Les identifiants d'appareil ci-dessus sont fictifs. Le volet roulant de `cover.living_room` peut également être verrouillé à l'aide de
`select.select_option` sur son entité *Verrouillage*, avec `force_open` et, pour y mettre fin, `none`.
