<!-- source: a0b4bfb5f3ce -->
# Installatie {#installation}

## Vereisten {#requirements}

- Home Assistant 2026.3 of nieuwer.
- Rolluiken als `cover`-entiteiten die op een **stand ingesteld kunnen worden** (bijvoorbeeld Z-Wave-, Zigbee- of Shelly-rolluikmodules). De integratie praat niet zelf met de hardware; hij beweegt deze covers.
- Een buitentemperatuursensor.
- Aanbevolen: een of meer pv-vermogensensoren of lichtsensoren buiten (lux), gebruikt om te bepalen of de zon echt schijnt (één van beide, niet allebei; zie [Instellingen](configuration.md)), een windsnelheids- of windstootsensor (storm), en een vermogensensor op elke rolluikmodule (voor kalibratie en detectie van handbediening). Optioneel een lichtsensor bij een raam, die voor alleen dat rolluik bepaalt of het zonnig is.

## Installeren via de Marketplace (Home Assistant 2026.11 en nieuwer) {#install-from-the-marketplace-home-assistant-202611-and-later}

Smart Shutter Control staat in de eigen catalogus van de Marketplace.

1. *Instellingen → Marketplace*, zoek naar **Smart Shutter Control**.
2. Open de integratie en kies **Installeren**, controleer de versie, **Installeren**.
3. Herstart Home Assistant.

De Marketplace vereist een gekoppeld GitHub-account (hier wordt de eerste keer om gevraagd).

## Installeren met HACS (Home Assistant 2026.3 tot 2026.10) {#install-with-hacs-home-assistant-20263-to-202610}

1. HACS → zoek naar **Smart Shutter Control** (categorie *Integratie*), *Downloaden*.
2. Herstart Home Assistant.

Handmatige installatie: kopieer `custom_components/smart_shutter_control` naar je map `config/custom_components/` en herstart.

## De basiscontroller toevoegen {#add-the-base-controller}

*Instellingen → Apparaten en diensten → Integratie toevoegen → Smart Shutter Control.*

![Smart Shutter Control in het zoekvenster van Integratie toevoegen](images/ha-install-search.png)

1. **Naam**, bijvoorbeeld *Huis*.

    ![De basiscontroller een naam geven](images/ha-install-name.png)

2. **Bronnen** (zie [Instellingen](configuration.md#sources)): buitentemperatuur (verplicht), weer, windsnelheids- en windstootsensor, en de zonbron: *PV-vermogen* (pv-vermogensensoren, piekvermogen pv), *Lichtsensoren (lux)* (lichtsensoren, de grens 'zonnig vanaf') of *Geen*. Een tweede pagina toont alleen de velden van de gekozen zonbron.

    ![Formulier Bronnen van de basiscontroller](images/ha-install-sources.png)

De basiscontroller is een eigen apparaat. Deze bevat de instellingen die door alle rolluiken worden gedeeld.

## De rolluiken toevoegen {#add-the-shutters}

Op de pagina van de integratie: **Rolluik of jaloezie toevoegen** (eenmaal per rolluik).

![Formulier Rolluik of jaloezie toevoegen](images/ha-install-shutter.png)

1. **Rolluik**: de bestaande cover-entiteit; deze moet het instellen van een stand ondersteunen. Elke cover kan één controller hebben.
2. **Raamrichting** in graden: 0 = noord, 90 = oost, 180 = zuid, 270 = west. Een kompas-app die je tegen het glas houdt, naar buiten gericht, geeft dit tot op enkele graden nauwkeurig. Een raam op het zuidwesten heeft 225°, eentje net ten westen van zuid 200° (meer voorbeelden in [Instellingen](configuration.md#window-direction-tilt-and-sun-elevations)).
3. De overige velden hebben verstandige standaardwaarden; zie [Instellingen](configuration.md#a-shutter).

Elk rolluik wordt een apparaat onder de basiscontroller met eigen entiteiten, waaronder een nieuwe cover-entiteit. Gebruik die in dashboards en automatiseringen: deze toont en accepteert werkelijke (gekalibreerde) standen, en opdrachten eraan tellen direct als handbediening. Bewegingen via een wandschakelaar of de eigen app van de module worden ook herkend.

## Vervolgens {#then}

- [Kalibreer](calibration.md) elk rolluik, zodat standen werkelijke standen zijn.
- Controleer het [standaardschema](configuration.md#schedule) (ochtend- en avondtijden).
- Voeg de [kaart](card.md) toe aan een dashboard.
- Schakel automatiseringen uit die deze rolluiken al bewogen, anders werken ze elkaar tegen. Schakel je rolluik voor rolluik over? Zet de schakelaar *Automatisch* uit voor de rolluiken die je automatiseringen nog aansturen.
- Houd rekening met een **leerperiode**: in de eerste weken leert de integratie hoeveel zon je pv-panelen of lichtsensoren zien bij een heldere hemel (zie [Leren](how-it-works.md#learning-the-first-weeks)). Tot die tijd maakt de integratie een schatting op basis van het *Piekvermogen pv* en het weer; vul het piekvermogen van de panelen dus juist in.

## Updaten en verwijderen {#update-and-remove}

- Updaten: de Marketplace (of HACS) toont de nieuwe versie onder *Instellingen → Updates*; installeer deze en herstart. Laad na een update de browser opnieuw zodat de nieuwe kaart wordt gebruikt.
- Verwijderen: *Instellingen → Apparaten en diensten → Smart Shutter Control → ⋮ → Verwijderen*. Je covers blijven ongewijzigd.
