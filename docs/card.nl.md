<!-- source: 6161fc708e6a -->
# Lovelace-kaart {#lovelace-card}

De integratie levert een kaart mee en voegt deze toe aan elk dashboard: er hoeft geen resource te worden toegevoegd. Kies **Smart Shutter** in de kaartenkiezer, of voeg hem toe in YAML.

![Eén rolluik](images/card-light.png)

## Eén rolluik {#one-shutter}

```yaml
type: custom:smart-shutter-card
device_id: <het apparaat van het rolluik>
```

Om de kaart in YAML te gebruiken, kopieer je het *apparaat* van het rolluik uit het adres van de apparaatpagina of kies je het in de kaart-editor.

- **Tekening:** het rolluik op zijn werkelijke (gekalibreerde) stand. Sleep de blauwe greep op de onderlat omhoog of omlaag: een schaduwlat toont het doel, loslaten beweegt het rolluik daarnaartoe. Alleen de greep beweegt het rolluik, zodat scrollen over de tekening op een telefoon niets doet. Dit telt als een handbediening, waardoor de automaat pauzeert (zie *Handbediening*). Bij storm verspringt het doel naar helemaal open of helemaal dicht.
- **Toetsenbord:** selecteer de tekening (focus); ↑/↓ 5 %, Page Up/Down 25 %, Home open, End dicht, Enter om te bewegen, Escape om te annuleren.
- **Lamellen:** er schijnt licht tussen de lamellen zolang het rolluik niet helemaal dicht is, ook in de spleetstand (onderlat op de vensterbank, kieren open); pas helemaal dicht worden ze tegen elkaar gedrukt.

    ![De spleetstand](images/card-slit.png)

- **Het uitzicht door het raam:** een getekend landschap achter het rolluik met het werkelijke licht (nacht met sterren, schemering, dag), het weer (wolken, regen, sneeuw, mist, bliksem), de zon en de maan (met de schijngestalte) op hun positie zoals gezien door dit raam, de bladeren van het seizoen, en bomen die meebewegen met de wind (harder bij storm). Helemaal dicht zie je niets; anders is het uitzicht zichtbaar door de kieren en onder de onderlat. Bij verminderde beweging (reduced motion) staat alles stil.
    - **Per raam:** elke raamrichting heeft een eigen landschap, de lucht is lichter en warmer aan de kant van de zon, en een stippellijn toont de baan van de zon van vandaag van oost naar west, voor zover dit raam die ziet (een noorderaam ziet er 's winters geen).
    - **Wolken die passen bij het licht:** de hoeveelheid bewolking volgt de bedekkingsgraad. Overdag telt het gemeten licht (pv-vermogen of lichtsensoren, of de eigen gevel-lichtsensor van het raam) drie keer zo zwaar mee als de weerentiteit, die voor een groot gebied geldt. Een zichtbare zon die niet fel is, heeft een grijze wolk voor zich; wanneer de zon even doorbreekt, schuift de wolk opzij.

| Zomerdag | Herfststorm | Volle maan | Sneeuw |
|---|---|---|---|
| ![Zomer](images/card-view-summer.png) | ![Storm](images/card-view-storm.png) | ![Nacht](images/card-view-night.png) | ![Sneeuw](images/card-view-snow.png) |

- **Maximale stand:** een oranje markering links op het raam wanneer deze onder de 100 % ligt.
- **Minimale stand:** een oranje markering links op het raam wanneer deze boven 0 % ligt.

    ![De minimale stand](images/card-minimum.png)

- **Knoppen:** Open, Stop, Dicht.
- **Status:** stand, waarom het rolluik staat waar het staat (zon, schema, uitslapen, handmatig tot …, storm, vorst, winter, deur open, raam gekanteld), en de volgende twee acties uit het schema. **Waarom?** klapt uit wat elke regel voorstelde, waarbij de doorslaggevende regel vetgedrukt is: *Verblinding: hooguit 40 % (zonfactor 100 % ≥ 55 %)*, *Hittewering: niet warm (9,5 °C < 22 °C)* (temperaturen in je eigen eenhedenstelsel, bijv. *49.1 °F < 71.6 °F*), *Raam- en deurcontacten: minstens 100 % (open)*.
- **Schakelaars en knoppen:** *Automatisch* en *Uitslapen*; *Hervatten* tijdens een handmatige pauze; *Zon is weg van het raam* zolang de zon het rolluik heeft laten zakken door hitte- of verblindingsbescherming (legt een punt vast van de horizon van het raam).

Bij een breedte onder 360 px verhuist de status naar onder de tekening.

![Slepen](images/card-drag.png) ![Smal, in het Nederlands](images/card-narrow.png)

## Jaloezieën {#venetian-blinds}

Een jaloezie (experimenteel) wordt getekend met losse lamellen, open of dicht: vanuit de kantelstand als de
cover er een heeft, anders open na de korte beweging die ze opent. De card toont de lamellen; ze bedient ze niet.

| Lamellen open | Lamellen dicht |
|---|---|
| ![Open lamellen](images/card-blind-open.png) | ![Dichte lamellen](images/card-blind-closed.png) |

## Alle rolluiken {#all-shutters}

Kies de **basiscontroller** als apparaat: een tegel per rolluik met een kleine tekening, de stand en reden, en open/stop/dicht. Tikken op een tegel opent het dialoogvenster van het rolluik. *Uitslapen (alle)* en de storm- en vorstwaarschuwingen staan bovenaan.

```yaml
type: custom:smart-shutter-card
device_id: <het apparaat van de basiscontroller>
```

![Alle rolluiken](images/card-overview.png)

## Taal {#language}

| Optie | Betekenis |
|---|---|
| kaart `language: en`, `nl`, `de`, `fr`, `es`, `pt`, `it`, `zh-Hans`, `ko`, `ja` of `th` | deze kaart in die taal |
| geen | *Configureren → Taal* van de integratie; bij *Systeemtaal* de taal van je profiel |

```yaml
type: custom:smart-shutter-card
device_id: <het apparaat van het rolluik>
language: nl
```

Een regiovariant gebruikt de dichtstbijzijnde set (`pt-BR` → Portugees, `zh-Hant` → Vereenvoudigd Chinees, `de-CH` → Duits); elke andere taal toont Engels.

De taalinstelling van de integratie bepaalt ook de namen van de entiteiten. Instelschermen en toestandswaarden in de standaardkaarten van Home Assistant volgen altijd de taal van je profiel.

## Donker thema {#dark-theme}

![Donker](images/card-dark.png)
