<!-- source: c257ec2625ee -->
# Instellingen {#configuration}

De **basiscontroller** bevat de instellingen voor alle rolluiken. Elk **rolluik** heeft zijn eigen instellingen en kan elke instelling van het standaardschema overschrijven.

| Waar | Hoe te openen |
|---|---|
| Bronnen | *Smart Shutter Control → ⋮ → Opnieuw configureren* |
| Basisinstellingen | *Smart Shutter Control → Configureren* (menu) |
| Een rolluik | de regel van het rolluik op de integratiepagina → *Opnieuw configureren* (menu) |

## Bronnen {#sources}

| Instelling | Standaard | Werking |
|---|---|---|
| Buitentemperatuur | verplicht | vorst, hittewering, temperatuurgrenzen, winterstand |
| Weer | – | terugvaloptie voor "is het zonnig?" zonder zonbron, of zonder waarden daarvan |
| Zonbron | PV-vermogen | *PV-vermogen*, *Lichtsensoren (lux)* of *Geen*: wat bepaalt of de zon schijnt (zie [Hoe het werkt](how-it-works.md#is-it-sunny)). Nooit allebei; een tweede pagina toont alleen de velden van de gekozen bron |
| Windsnelheidsensor | – | stormdetectie |
| Windstootsensor | – | stormdetectie |

Sensoren mogen rapporteren in elke eenheid die Home Assistant kent: temperaturen (buiten, kamer, de weersverwachting) worden bij het inlezen omgerekend naar °C en windsnelheden naar km/h, zodat een sensor in °F of mph werkt. Een waarde zonder eenheid telt als °C of km/h. De instellingen worden getoond en ingevoerd in je eenhedenstelsel: in °C en km/h bij metrische eenheden, in °F en mph bij Amerikaanse eenheden (ze worden opgeslagen in °C en km/h, dus overschakelen tussen eenhedenstelsels behoudt ze). Lengte-instellingen worden ook getoond in je eenhedenstelsel: in cm en m bij metrische eenheden, in inches en feet bij Amerikaanse eenheden (ze worden opgeslagen in cm en m). De standaardwaarden hieronder zijn gegeven in °C en km/h.

Het wijzigen van de zonbron via *Opnieuw configureren* laat de velden van de andere bron weg: een basiscontroller bewaart nooit PV-sensoren en lichtsensoren samen. Kies de bron en vul daarna de bijbehorende pagina in.

Zonbron *PV-vermogen*:

!!! tip "Piekvermogen pv: tel de panelen, niet de omvormer"
    20 panelen van 400 Wp zijn **8 kWp**, ook wanneer de omvormer een vermogen van 6 kW heeft. Voer bij twee systemen waarvan de sensoren worden opgeteld (een huisdak en een garagedak) de panelen van beide in. Een te lage waarde maakt het verwachte vermogen te laag, waardoor de zonfactor op een wazige dag 100 % bereikt en hittewering of verblindingsbescherming te snel start zolang de integratie nog leert.

| Instelling | Standaard | Werking |
|---|---|---|
| Pv-vermogensensoren | verplicht | één of meer, bij elkaar opgeteld |
| Piekvermogen pv (kWp) | – | het totale piekvermogen van **de panelen** achter de PV-vermogenssensoren: de som van hun Wp-waarden, niet het vermogen van de omvormer. Gebruikt voor een ruwe heldere-hemelkromme zolang de geleerde referentie nog vers is (zie [Leren](how-it-works.md#learning-the-first-weeks)) |
| Helling panelen | 35° | graden ten opzichte van horizontaal (0 = plat, 90 = verticaal), voor die kromme |
| Richting panelen | 180° | waar de panelen naartoe kijken (0 = noord, 90 = oost, 180 = zuid, 270 = west), voor die kromme |

Zonbron *Lichtsensoren (lux)*:

| Instelling | Standaard | Werking |
|---|---|---|
| Lichtsensoren | verplicht | één of meer verlichtingssterktesensoren; de hoogste waarde telt. De pagina toont de hoogste waarde van elke sensor in de afgelopen 30 dagen en waarschuwt eenmalig wanneer een sensor onder 10.000 lx blijft (deze loopt waarschijnlijk vol) |
| Zonnig vanaf (tot geleerd) | 30.000 lx | zonnig vanaf deze waarde zolang de geleerde referentie nog vers is (20 % hysterese) |

## Basisinstellingen (*Configureren*) {#base-settings-configure}

### Schema {#schedule}

Het standaardschema: elk rolluik volgt dit, tenzij het een instelling overrulet (zie
[Schema-overrides](#schedule-overrides)).

![Base controller Schedule options](images/ha-config-schedule.png)

| Instelling | Standaard | Werking |
|---|---|---|
| Spleetstand doordeweeks | 08:00 | start van de spleetfase op werkdagen |
| Open doordeweeks | 08:30 | start van de dagfase op werkdagen |
| Spleetstand weekend en feestdagen | 10:00 | hetzelfde in het weekend en op feestdagen |
| Open weekend en feestdagen | 10:30 | hetzelfde in het weekend en op feestdagen |
| Spleetstand | aan | uit: geen spleetfase, direct van nacht naar dag |
| Niet vóór zonsopkomst | uit | aan: spleetstand en open wachten op zonsopkomst (+ minuten na zonsopkomst) wanneer dat later is |
| Minuten na zonsopkomst | 0 | alleen bij *Niet vóór zonsopkomst*; −120 tot 120 |
| Schemerstand | aan | uit: geen schemerfase, direct van dag naar nacht |
| Schemer: minuten na zonsondergang | 0 | start van de schemerfase; −120 tot 120. Een schemering die zou starten op of na de sluittijd wordt overgeslagen |
| Schemerstand (positie) | 35 % | stand tijdens de schemering |
| Dicht: minuten na zonsondergang | 15 | start van de nacht; −120 tot 180 |
| Dicht niet vóór | – | de nacht begint nooit eerder dan dit tijdstip |
| Dicht niet na | – | de nacht begint nooit later dan dit tijdstip. Wordt ook gebruikt in plaats van zonsondergang waar de zon niet ondergaat (pooldag of poolnacht); zonder deze instelling 21:00 |
| Open-stand | 100 % | stand overdag (nooit hoger dan de maximale stand van het rolluik) |
| Nachtstand | 0 % | stand tijdens de nachtfase; 0 = dicht. Is die boven 0 % (of de *Minimale stand*), dan sluit het rolluik eerst helemaal en gaat daarna naar die stand (zie [voorbeelden](#minimum-position-night-position-and-the-slit-in-the-heat)) |
| Nacht-spleet | uit | aan: de nacht gaat naar de spleetstand in plaats van de *Nachtstand* |
| Spleetstand (module-stand, niet gekalibreerd) | 20 % | de spleetstand voor rolluiken die niet gekalibreerd zijn; een gekalibreerd rolluik gebruikt zijn gemeten punt van loskomen (zie [Kalibreren](calibration.md#the-assistant)) |
| Uitslapen tot | 12:00 | uitslapen eindigt uiterlijk op dit tijdstip. Uitslapen dat vandaag na dit tijdstip wordt ingeschakeld, geldt voor morgenochtend |
| Na handbediening | pauze tot de volgende fase | *pauze tot de volgende fase*, *een tijd lang pauze* of *negeren* (zie [handbediening](how-it-works.md#manual-operation)) |
| Pauze na handbediening | 120 min | alleen bij *een tijd lang pauze* |
| Stand bij storm | dichtstbijzijnde eind | *dichtstbijzijnde eind*, altijd *helemaal open* of altijd *helemaal dicht* tijdens storm |
| Winterstand | aan | uit: winterstand is niet van toepassing |
| Winter: de hele dag dicht bij of onder | −5 °C | in de winter blijft het rolluik de hele dag dicht bij of onder deze buitentemperatuur; leeg: uit |

**Voorbeelden** (standaardwaarden: spleet 08:00, open 08:30, schemer 0 min en dicht 15 min na zonsondergang):

| Situatie | Resultaat |
|---|---|
| Zomerse werkdag, zonsondergang 21:40 | nacht tot 08:00, spleet 08:00, dag 08:30, schemer 21:40 (35 %), nacht 21:55 |
| *Dicht niet na* 21:30, dezelfde avond | de sluittijd 21:55 wordt 21:30, wat vóór het schemertijdstip 21:40 ligt: geen schemerfase, dag gaat om 21:30 direct over in nacht |
| Winterse werkdag, zonsondergang 16:30, *Dicht niet vóór* 18:00 | dag tot schemer om 16:30 (35 %), nacht om 18:00 in plaats van 16:45 |
| *Niet vóór zonsopkomst* aan, zonsopkomst 08:10, 0 minuten | spleet 08:10 (niet 08:00), dag 08:30 |
| Hetzelfde, zonsopkomst 08:40 | de spleetstand zou starten om 08:40, tegelijk met de dag: de spleetstand wordt overgeslagen, nacht gaat om 08:40 direct over in dag |
| Zondag | de weekendtijden: spleet 10:00, dag 10:30 |

### Daglichtgrens {#daylight-gate}

Open 's ochtends en sluit 's avonds op basis van hoe licht het buiten is, niet alleen op de klok. De grens
**vertraagt** een verandering van het [schema](#schedule) alleen; hij vervroegt deze nooit. Er is een lichtsensor
buiten (lux) voor nodig. Dit heeft twee pagina's:

![Daylight sensor page](images/ha-config-daylight-sensor.png)

![Daylight levels page](images/ha-config-daylight.png)

1. **Lichtsensor**: één verlichtingssterktesensor buiten. Leeg: de lichtsensoren van de zonbron worden gebruikt
   (de hoogste waarde telt). Zonder enige lichtsensor wordt de tweede pagina niet aangeboden en werkt het schema
   zoals voorheen.
2. **Daglicht** (alleen met een lichtsensor):

| Instelling | Standaard | Werking |
|---|---|---|
| Daglicht gebruiken | uit | uit: het schema gebruikt alleen de klok en de zon |
| Open vanaf | 400 lx | ochtend: het rolluik opent als het licht minstens zo hoog is, **niet vóór** de open-tijd van het schema |
| Schemerstand bij of onder | – | de schemerstand begint wanneer het licht tot dit niveau zakt in plaats van bij zonsondergang; leeg: zonsondergang zoals voorheen |
| Dicht bij of onder | 200 lx | avond: het rolluik sluit als het licht tot dit niveau zakt, **niet vóór** *Dicht niet vóór* |
| Niveau moet aanhouden | 10 min | het niveau moet zo lang aanhouden, zodat een passerende wolk het rolluik niet beweegt |
| Open niet na | – | het rolluik opent op dit tijdstip, zelfs als het nog donker is; leeg: drie uur na de open-tijd |

*Dicht niet na* is het laatste sluittijdstip; leeg: twee uur na de geplande sluittijd. Is het niveau tegen
die tijd niet bereikt, dan beweegt het rolluik alsnog.

Elke verandering wordt **één keer per dag** vrijgegeven: nadat het rolluik is geopend, sluit een donkere wolk om
12:00 uur het niet opnieuw, en een herstart herhaalt het wachten niet. Hittewering en verblindingsbescherming
blijven bovenop het schema werken.

**Voorbeeld** (*Open vanaf* 400 lx, 10 min aanhouden, open-tijd 07:00, *Open niet na* 09:30):

| Situatie | Resultaat |
|---|---|
| 07:00, 150 lx | het rolluik blijft dicht |
| 07:38 het niveau bereikt 400 lx | 07:48: het niveau hield 10 minuten aan, het rolluik opent |
| Een zeer donkere winterdag, nooit boven 400 lx | het rolluik opent om 09:30 |
| Avond, *Dicht bij of onder* 200 lx, *Dicht niet vóór* 17:30, donker om 16:50 | het rolluik sluit om 17:30 |

De sensor *Volgende actie* toont de daglichtgrens in het attribuut `light_gate` (`off`, `waiting`, `passed` of
`fallback`), het lichtniveau in `light_level` en de vrijgavetijden in `light_released`.

### Feestdagen {#holidays}

Op weekenddagen en feestdagen gebruiken de schema's hun weekendtijden. De pagina heeft twee stappen.

![Base controller Holidays options, step 1](images/ha-config-holidays.png)

| Instelling | Standaard | Werking |
|---|---|---|
| Agenda met officiële feestdagen | – | een agenda-entiteit, bijvoorbeeld van Home Assistants *Holiday*-integratie |
| Weekenddagen | zaterdag, zondag | dagen die altijd de weekendtijden gebruiken |
| Feestdagen uit de agenda negeren | – | selectievakjes met de feestdagen uit de agenda; aangevinkte dagen tellen elk jaar als gewone werkdag |
| Extra feestdagen | – | één per regel: `2026-12-24` (eenmalig) of `12-31` (elk jaar), eventueel gevolgd door een naam |
| Geen feestdag | – | datums uit de agenda die als gewone werkdag tellen, zelfde notatie |

De agenda wordt uitgelezen wanneer Home Assistant is gestart, wanneer de agenda beschikbaar komt, en elke nacht.

Voorbeeld: *Extra feestdagen* met de twee onderstaande regels maakt 24 december 2026 een eenmalige vrije dag, en 31 december
(elk jaar) eveneens. *Geen feestdag* met `05-05` maakt 5 mei een gewone werkdag, ook wanneer de agenda deze vermeldt.

```
2026-12-24 Christmas Eve
12-31 New Year's Eve
```

Een regel die niet kan worden gelezen, stopt de pagina met een foutmelding waarin de regelnummers worden genoemd.

### Zon {#sun}

![Base controller Sun options](images/ha-config-sun.png)

| Instelling | Standaard | Werking |
|---|---|---|
| Zonnig vanaf | 60 % | PV-vermogen of licht (lux) als deel van de waarde bij heldere lucht waarboven het als zonnig telt (−15 % hysterese). Met lichtsensoren geldt de vaste grens *Zonnig vanaf (tot geleerd)* in lux totdat de waarde bij heldere lucht is geleerd |
| Grootste invalshoek | 85° | zon onder een grotere hoek met het raam telt als niet schijnend op het raam |
| Hittewering vanaf (buiten) | 22 °C | hittewering treedt alleen in werking bij of boven deze buitentemperatuur, of … |
| Hittewering vanaf (kamer) | 24 °C | … bij of boven deze kamertemperatuur (rolluiken met een kamersensor) |
| Hete dag vanaf (verwachting) | 28 °C | verwachte maximumtemperatuur waarbij of waarboven de hittewering niet meer wacht op de buiten- of kamertemperatuur; leeg: uit |
| Sluiten na | 5 min | zolang zon op het raam voordat het rolluik zakt |
| Openen na | 20 min | zolang geen zon voordat het weer omhooggaat |

### Storm en vorst {#storm-and-frost}

![Base controller Storm and frost options](images/ha-config-storm.png)

| Instelling | Standaard | Werking |
|---|---|---|
| Storm: windsnelheid vanaf | 50 km/h | storm bij of boven deze windsnelheid; leeg: niet gebruikt. De pagina toont de hoogste waarde van de afgelopen 30 dagen |
| Storm: windstoten vanaf | 60 km/h | hetzelfde voor windstoten |
| Storm voorbij na | 15 min | na de laatste waarde boven een grens |
| In het donker: storm voorbij na | – | rustige tijd zolang de zon onder de horizon staat; leeg: zoals hierboven |
| In het donker: rustig onder (wind) | – | in het donker eindigt de storm niet zolang de wind deze waarde haalt; leeg: de stormgrens |
| In het donker: rustig onder (windstoten) | – | hetzelfde voor windstoten |
| Vorst bij of onder | 0 °C | bij vorst bewegen rolluiken niet automatisch |
| Vorst voorbij na | 60 min | nadat de temperatuur weer tot boven de grens is gestegen |
| Dicht boven | – | buitentemperatuur waarboven rolluiken sluiten, totdat het weer 1 °C koeler is; leeg: uit |
| Dicht onder | – | buitentemperatuur waaronder rolluiken sluiten, totdat het weer 1 °C warmer is; leeg: uit |

*Dicht boven* en *Dicht onder* gaan voor een handmatige pauze: een rolluik dat je met de hand opent, wordt weer gesloten zolang de grens van toepassing is (zie [welke regel wint](how-it-works.md#which-rule-wins-examples)).

### Winter {#winter}

![Base controller Winter options](images/ha-config-winter.png)

| Instelling | Standaard | Werking |
|---|---|---|
| Winter onder (gemiddelde 24 uur) | 12 °C | de winterstand is aan zolang de tijdgewogen gemiddelde buitentemperatuur van de afgelopen 24 uur onder deze grens ligt (1 °C hysterese), met de keuzelijst *Winterstand* op *Automatisch* |

### Afwezig en vakantie {#away-and-holiday}

Als er niemand thuis is, kan de warmte eerder worden buitengehouden en maakt verblinding niet uit; bij vakantie
verschuiven de schematijden bovendien elke dag een beetje zodat het huis bewoond lijkt. Zie [Afwezig en vakantie](how-it-works.md#away-and-holiday).

![Base controller Away and holiday options](images/ha-config-away.png)

| Instelling | Standaard | Werking |
|---|---|---|
| Aanwezigheidsentiteit | geen | een `zone.home` (telt het aantal personen in de zone), een `person` of `device_tracker`, een `group` of een `binary_sensor` (aan: er is iemand thuis). Leeg: het huis is nooit afwezig, behalve wanneer de schakelaar *Vakantie* aan staat |
| Afwezig na | 15 min | hoe lang er niemand thuis moet zijn voordat het huis als afwezig telt; thuiskomen telt direct |
| Afwezig: warmtebescherming lager met | 3 °C | beide hittegrenzen (buiten en kamer) zijn zoveel lager tijdens afwezigheid |
| Vakantie: verschuiving tot | 30 min | de maximale willekeurige verschuiving van de schematijden bij vakantie; 0: geen verschuiving |

### Taal {#language}

![Base controller Language options](images/ha-config-language.png)

De instelschermen, entiteitsnamen, toestandswaarden en reparaties zijn beschikbaar in dezelfde elf talen; Home Assistant
toont ze in de taal van je profiel. Een regiovariant gebruikt de dichtstbijzijnde taal: Braziliaans Portugees (`pt-BR`)
toont Portugees, Traditioneel Chinees (`zh-Hant`) toont Vereenvoudigd Chinees, Zwitserduits toont Duits. Elke andere
taal toont Engels.

| Instelling | Standaard | Werking |
|---|---|---|
| Taal | Systeemtaal | de taal van de kaart en van de entiteitsnamen: het systeem of een van elf talen (English, Nederlands, Deutsch, Français, Español, Português, Italiano, 简体中文 (Vereenvoudigd Chinees), 한국어 (Koreaans), 日本語 (Japans) en ไทย (Thais)). Instelschermen en toestandswaarden in de eigen kaarten van Home Assistant volgen altijd de taal van je profiel |

## Een rolluik {#a-shutter}

*Opnieuw configureren* opent een menu: **Instellingen**, **Schema-overrides**, **Terug naar het standaardschema**,
**Kalibreren** (de assistent, of een tabel van de gemeten punten; zie [Kalibreren](calibration.md)),
**Daglicht-overrides**, **Kalibratiepunt toevoegen**, **Horizon** en **Raam- en deurcontacten**.

### Instellingen {#settings}

Een rolluik toevoegen en *Instellingen* hebben twee pagina's. De eerste vraagt welke cover het is en het **type**; de tweede
toont de instellingen die bij dat type horen.

![A shutter's Settings](images/ha-config-shutter.png)

| Instelling | Standaard | Werking |
|---|---|---|
| Type | Rolluik | *Rolluik* of *Jaloezie* (experimenteel, zie [Jaloezieën](#venetian-blinds)) |
| Rolluik | verplicht | de cover-entiteit die het rolluik beweegt; deze moet een stand ondersteunen |
| Naam | naam van de cover | de naam van het apparaat van het rolluik |
| Raamrichting | verplicht | graden: 0 = noord, 90 = oost, 180 = zuid, 270 = west: de richting waarin het glas kijkt (zie [voorbeelden](#window-direction-tilt-and-sun-elevations)) |
| Hellingshoek raam | 90° | graden ten opzichte van horizontaal: 90 = verticaal, 0 = plat; minder voor een dakraam |
| Laagste zonshoogte | 0° | hieronder wordt de zon geblokkeerd (gebouwen, bomen); een [horizon](#horizon) kan dit per richting verhogen. Moet onder de hoogste liggen |
| Hoogste zonshoogte | 90° | hierboven wordt de zon geblokkeerd (een overstek, een balkon) |
| Kamertemperatuursensor | – | voor *Hittewering vanaf (kamer)* |
| Motorvermogensensor | gevonden op het apparaat van de cover | geeft aan wanneer de motor draait: gebruikt bij de kalibratie en om handmatige bewegingen direct te herkennen |
| Looptijd | – | seconden van helemaal open tot helemaal dicht; gemeten door de kalibratie wanneer er geen motorvermogensensor is |
| Maximale stand | 100 % | de automaat opent het rolluik nooit verder; met de hand kan dit wel. Onder 100 % sluit het rolluik bij storm (zie [voorbeelden](#maximum-position)) |
| Minimale stand | 0 % | de automaat sluit het rolluik nooit verder; met de hand kan dit wel. Hoogstens de *Maximale stand* (zie [voorbeelden](#minimum-position-night-position-and-the-slit-in-the-heat)) |
| Referentierit na | 4 bewegingen | na zoveel bewegingen zonder een eindpunt te raken gaat de volgende beweging eerst naar een eindpunt, zodat de positieschatting van de module niet afdrijft; 0 = nooit (zie [Rolluiken die nooit een eindpunt halen](calibration.md#shutters-that-never-reach-an-end)) |
| Hittewering | aan | laat het rolluik zakken wanneer de zon op het raam schijnt en het warm is |
| Hitteweringsstand | 30 % | stand tijdens hittewering; met de drie onderstaande kamervelden de laagste stand die wordt gebruikt |
| Hitte: dicht betekent | Dicht | *Dicht* of *Spleet*: waar *Sluiten boven* en een *Hitteweringsstand* van 0 % het rolluik naartoe sturen |
| Onderkant raam boven de vloer | – | cm (inches bij Amerikaanse eenheden); met *Raamhoogte* en *Zon de kamer in*: volgt de [hitteweringsstand de zon](how-it-works.md#heat-protection) |
| Raamhoogte | die uit de kalibratie | cm (inches bij Amerikaanse eenheden); de hoogte van het glas |
| Zon de kamer in | – | m (feet bij Amerikaanse eenheden); direct zonlicht mag zover over de vloer naar binnen schijnen |
| Hittewering vanaf (buiten) | de basiswaarde | override voor dit rolluik |
| Hittewering vanaf (kamer) | de basiswaarde | override voor dit rolluik |
| Hete dag vanaf (verwachting) | de basiswaarde | override van de basisgrenswaarde voor de verwachting; leeg: de basiswaarde |
| Verblinding | uit | laat het rolluik zakken wanneer felle zon op het raam schijnt, ongeacht de temperatuur (zie [Verblindingsbescherming](how-it-works.md#glare-protection)) |
| Verblindingsstand | 40 % | stand tijdens verblindingsbescherming; met de kamervelden de laagste stand die wordt gebruikt |
| Verblinding vanaf | 70 % | zonfactor vanaf welke de zon als fel telt |
| Gevel-lichtsensor | – | alleen bij de zonbron *Lichtsensoren*: een lichtsensor bij dit raam die voor dit rolluik bepaalt of het zonnig is |

Het formulier weigert een cover die niet op een stand kan worden gezet, een cover die al een rolluikcontroller heeft, en
een *Laagste zonshoogte* die niet onder de *Hoogste zonshoogte* ligt, en een *Minimale stand* boven de *Maximale stand*.

**Instellingen die ook entiteiten zijn.** *Maximale stand*, *Minimale stand*, *Hittewering*, *Hitteweringsstand*,
*Verblinding*, *Verblindingsstand* en *Verblinding vanaf* zijn ook entiteiten van het rolluik
(zie [Entiteiten](entities.md#each-shutter)). De waarde in *Instellingen* is de beginwaarde van de entiteit. Zodra je
de entiteit wijzigt (een dashboard, een automatisering), wordt de waarde van de entiteit behouden en wijzigt het formulier
deze niet meer: pas deze vanaf dat moment via de entiteit aan.

### Jaloezieën {#venetian-blinds}

**Experimenteel.** De ondersteuning voor jaloezieën is nieuw en nog niet op veel jaloezieën geprobeerd. Ze
wordt verder geïntegreerd; [reacties](https://github.com/abroeders/smart-shutter-control/issues) zijn welkom.

Kies per apparaat het **type** (*Rolluik* of *Jaloezie*) op de eerste pagina; de tweede pagina volgt het type.

![Jaloezieën](images/ha-config-blind.png)

| Instelling | Standaard | Werking |
|---|---|---|
| Lamellen | aan | de lamellen openen zoals per situatie is ingesteld |
| Lamellenbediening | wat de cover kan | *Kantelstand* (de cover zet zijn lamellen zelf; de standaard als dat kan) of *Kort omhoog* (vraagt openen en stoppen) |
| Lamellenopening na zonwering | 50 % | bij *Kantelstand*: na hitte- of verblindingsbeveiliging en *Dicht boven* |
| Korte beweging na zonwering | 2,5 s | bij *Kort omhoog*: hetzelfde, als de tijd dat de jaloezie omhoog gaat, 1–10 s |

Een jaloezie heeft geen *Hitte: dicht betekent*, spleetstand of *Stand bij storm*: bij storm gaat ze altijd helemaal
omhoog. De card tekent de jaloezie met open of dichte lamellen.

Staat *Lamellen* aan, dan vraagt een volgende pagina de opening in de andere situaties, in % kantelstand of in
seconden (0–10) van de korte beweging, zoals gekozen bij *Lamellenbediening*. 0 betekent dicht: geen
lamellenstap.

![De pagina met de lamellenopeningen](images/ha-config-blind-slats.png)

| Instelling | Standaard | Wanneer |
|---|---|---|
| Donkere ochtend | 0 | vanaf de ochtendtijd tot de [daglichtgrens](#daylight-gate) het niveau *Open vanaf* haalt (of tot de laatste openingstijd) |
| Open | 0 | overdag |
| Schemering | 0 | tijdens de schemerfase |
| Nacht | 0 | 's nachts, bij de nachtsluiting in de winter en bij *Dicht onder* |

*Donkere ochtend* vraagt de daglichtgrens en een lichtsensor; zonder die twee doet het niets. Handbediening, een
slot, storm, vorst en de raamcontacten geven nooit een lamellenstap.

*Voorbeeld met een korte beweging:* hittestand 30 %, *Korte beweging na zonwering* 2,5 s. De zon komt op het
raam: de jaloezie zakt naar 30 %, gaat 2,5 s omhoog en stopt, op ongeveer 33 %. De lamellen zijn open. Dat telt
niet als handbediening en de jaloezie wordt niet teruggestuurd naar 30 %. Gaan de lamellen niet ver genoeg open,
maak de tijd dan langer; klimt de jaloezie te ver, maak hem korter.

*Voorbeeld van een donkere ochtend:* ochtendtijd 07:00, *Open vanaf* 400 lx, *Donkere ochtend*
1,5 s. Om 07:00 is het nog donker: de jaloezie blijft beneden en gaat 1,5 s omhoog, zodat de lamellen een
beetje open staan. Om 07:45 is het niveau bereikt en gaat de jaloezie zoals gewoonlijk omhoog.

Bij een korte beweging:

- nadat de jaloezie **omhoog** is gegaan, heeft die beweging de lamellen al geopend: er volgt geen stap;
- vraagt een situatie op dezelfde stand een **grotere** opening, dan gaat de jaloezie het verschil omhoog;
- vraagt ze een **kleinere**, dan wordt de stand opnieuw gestuurd, wat de lamellen sluit, en volgt daarna de
  stap.

De standaardwaarden zijn een uitgangspunt: probeer ze uit op je jaloezie. Een kalibratie meet de hele slag (er
is geen loslaatpunt of spleet te vinden).

### Raam- en deurcontacten {#window-and-door-contacts}

Alle velden zijn optioneel. De contacten houden het rolluik vrij van een open deur of laten een kier voor een gekanteld raam.

![A shutter's Window and door contacts](images/ha-config-contacts.png)

| Instelling | Standaard | Werking |
|---|---|---|
| Contact geopend | – | binaire sensor; aan betekent dat de deur of het raam open is |
| Contact gekanteld | – | binaire sensor; aan betekent dat het raam gekanteld is |
| Buitensluitstand | 100 % | zolang geopend houdt de automatische sturing het rolluik minstens zo hoog |
| Ventilatiestand | de spleetstand | zolang gekanteld houdt de automatische sturing het rolluik minstens zo hoog (%) |

Stel bij een jaloezie de *Ventilatiestand* zelf in: leeg gebruikt die de spleetstand, en die heeft een jaloezie
niet.

Hoe de standen zich gedragen, met een tijdlijn, staat onder [Buitensluitbeveiliging en ventilatie](how-it-works.md#lockout-and-ventilation).

### Horizon {#horizon}

![A shutter's Horizon table](images/ha-config-horizon.png)

Een tabel met een rij per punt: *Zonrichting (°)* (0 tot 360) en *Laagste zonshoogte (°)* (0 tot 60). De knop
*Zon is weg van het raam* voegt punten toe; hier kun je ze corrigeren, toevoegen of verwijderen. Een richting mag slechts
één keer voorkomen. Laat de tabel leeg voor geen horizon. Zie [Zon op het raam](how-it-works.md#sun-on-the-window) en het
[voorbeeld](#horizon-profile).

### Schema-overrides {#schedule-overrides}

Dezelfde velden als het [standaardschema](#schedule). Elk veld is standaard leeg of *Overnemen*: het rolluik
volgt dan het standaardschema, waarvan de waarde onder het veld wordt getoond. Vul een waarde in om die ene
instelling te overschrijven. *Terug naar het standaardschema* wist alle overrides van het rolluik.

De sensor *Volgende actie* heeft een attribuut `overrides` met een overzicht van wat het rolluik overrulet.

### Daglicht-overrides {#daylight-overrides}

![A shutter's daylight overrides](images/ha-config-shutter-daylight.png)

De [daglichtgrens](#daylight-gate) per rolluik, op twee pagina's. **Lichtsensor**: een eigen sensor voor dit
rolluik (bijvoorbeeld bij zijn eigen raam); leeg betekent de basissensor. Zonder enige lichtsensor wordt de
tweede pagina niet aangeboden. **Daglicht-overrides**: *Daglicht gebruiken* (overnemen, aan of uit) en elk niveau van
de basispagina. Leeg of *Overnemen* volgt de basisinstellingen, waarvan de waarde onder het veld wordt getoond.

## Voorbeelden {#examples}

Uitgewerkte voorbeelden voor de instellingen die het lastigst goed te krijgen zijn. De rolluiken zijn fictief:
`cover.living_room`, `cover.bedroom`.

### Raamrichting, hellingshoek en zonshoogten {#window-direction-tilt-and-sun-elevations}

De **raamrichting** is de richting waarin het glas kijkt: kijk uit het raam, de kompasrichting recht
voor je is de richting. Leg een kompas-app plat tegen het glas, met de bovenrand naar buiten wijzend.

| Het raam van `cover.living_room` kijkt uit op | Raamrichting |
|---|---|
| noordoost | 45° |
| zuid | 180° |
| iets ten westen van zuid (20°) | 200° |
| zuidwest | 225° |

De zon telt als **op het raam** wanneer de invalshoek kleiner is dan de *Grootste invalshoek*
(85°). Voor een raam op het zuiden (180°) met verticaal glas:

| Zonneazimut | Zonshoogte | Invalshoek | Op het raam? |
|---|---|---|---|
| 150° | 30° | 41° | ja |
| 255° | 20° | 76° | ja |
| 265° | 20° | 85.3° | nee, net voorbij de grens |
| 270° (recht naar het westen) | 10° | 90° | nee: de zon bevindt zich in het vlak van het glas |

Een **dakraam** op een zuidhelling met een hoek van 40° heeft *Raamrichting* 180° en *Hellingshoek raam* 40°. De
zon op azimut 180° en hoogte 50° schijnt dan loodrecht op het glas (0°). (Een raam met een andere hellingshoek dan 90°
gebruikt de vaste hittewerings- en verblindingsstanden: de onderstaande kamergeometrie werkt alleen bij verticaal glas.)

**Laagste zonshoogte** en **Hoogste zonshoogte** blokkeren de zon op basis van hoogte:

- Het dak van het huis van de buren reikt vanuit het raam gezien tot 12° boven de horizon: stel *Laagste zonshoogte*
  in op 12. Een zon lager dan 12° schijnt niet op het raam, dus de hittewering start er niet voor.
- Het balkon boven het raam houdt de zon van het glas zodra deze hoger staat dan 55°: stel *Hoogste zonshoogte*
  in op 55.

Gebruik voor een obstakel dat in de ene richting hoog is en in de andere laag de [horizon](#horizon-profile).

### Maximale stand {#maximum-position}

`cover.bedroom` heeft een *Maximale stand* van 80 %, omdat het rolluik bij helemaal openen wordt tegengehouden
door een plant op de vensterbank. Dan geldt:

| Wat vraagt om een stand | Resultaat |
|---|---|
| het schema, *Open-stand* 100 % | 80 % |
| hittewering, *Hitteweringsstand* 30 % | 30 % (het maximum begrenst alleen omhoog) |
| het schema sluit het rolluik (nacht, 0 %) | 0 %: sluiten wordt nooit begrensd |
| je versleept de kaart of drukt op openen bij de cover | 100 %: met de hand kan het verder |
| de actie `set_lock` met `force_open` | 100 %: een uitdrukkelijke opdracht |
| een geopend deurcontact met *Buitensluitstand* 100 % | 100 %: veiligheid gaat voor |
| een gekanteld raamcontact met *Ventilatiestand* 90 % | 80 %: comfort blijft binnen het maximum |
| storm | 0 %: onder 100 % sluit het rolluik bij storm, omdat er geen veilig open eindpunt is |

### Minimale stand, nachtstand en spleet in de hitte {#minimum-position-night-position-and-the-slit-in-the-heat}

Drie manieren om te voorkomen dat een rolluik helemaal sluit. Home Assistant toont een cover alleen bij 0 % als
*dicht*; een rolluik met een minimum is dus nooit *dicht* (zie de [FAQ](faq.md#why-does-the-shutter-never-show-closed)).

**Minimale stand.** `cover.bedroom` heeft een *Minimale stand* van 25 %: er blijft een kier open voor wat licht en
voor de kat op de vensterbank.

| Wat om een stand vraagt | Resultaat |
|---|---|
| het schema, nacht (0 %) | 25 % |
| *Sluiten boven* bereikt, of hittewering met 0 % | 25 % |
| de ochtendspleet | 25 %: het minimum is de echte kier, in plaats van de spleet van de module |
| hittewering, *Hitteweringsstand* 30 % | 30 %: het minimum begrenst alleen naar beneden |
| een deurcontact met *Buitensluitstand* 100 % | 100 %: veiligheid gaat voor |
| je sleept de kaart of drukt op sluiten van de cover | 0 %: met de hand kan het verder |
| de actie `set_lock` met `force_closed` | 0 %: een expliciete opdracht |
| storm | 0 % of 100 %: bij storm zijn alleen de eindpunten veilig, het minimum geldt niet |
| vorst | niet bewogen |

Bij een *Maximale stand* van 20 % en een *Minimale stand* van 25 % wint het maximum (20 %). Het formulier weigert die
combinatie; het maximum via de entiteit onder het minimum zetten wordt geaccepteerd en geeft hetzelfde resultaat.

**Nachtstand.** Het schema gaat 's nachts naar een stand in plaats van te sluiten: *Nachtstand* 25 % (of *Nacht-spleet*
aan: naar de spleetstand, het percentage telt dan niet). Hittewering overdag mag het rolluik nog steeds helemaal
sluiten. Wintermodus (*de hele dag dicht*) en *Sluiten onder* blijven dicht. Met een *Minimale stand* gaat de nacht
naar de hoogste van de twee.

| Instellingen | Nacht | Hittewering overdag |
|---|---|---|
| standaard | dicht | zoals ingesteld |
| *Nachtstand* 25 % | eerst dicht, dan 25 % | zoals ingesteld, mag helemaal sluiten |
| *Nacht-spleet* aan | eerst dicht, dan de spleet | zoals ingesteld |
| *Minimale stand* 25 % | eerst dicht, dan 25 % | ook niet onder 25 % |

*Eerst dicht:* als de nachtfase een rolluik naar een stand boven 0 % stuurt, sluit het eerst helemaal, wacht tot de
cover is aangekomen en gaat dan naar de stand. Zo corrigeert de module elke nacht haar positieschatting aan het
dichte eindpunt en kan de nachtstand de kalibratie niet laten afdrijven. Het kost alleen de afstand van de stand
naar het eindpunt en terug. Het rolluik gaat direct naar de stand als een deur- of raamcontact het omhoog houdt
(buitensluiting, ventilatie), als het er al staat, en bij vorst, een handmatige pauze of een vergrendeling.

**Spleet in de hitte.** *Hitte: dicht betekent* = *Spleet* stuurt *Sluiten boven* en een *Hitteweringsstand* van 0 %
naar de spleetstand (onderlat op de vensterbank, lamellen uit elkaar) in plaats van helemaal dicht. Een
*Hitteweringsstand* boven 0 %, de koudegrens, wintermodus, de nacht en verblindingsbescherming veranderen niet. Met een
*Minimale stand* boven 0 wordt de spleet het minimum.

### Beschaduwingsdiepte en kamergeometrie {#shading-depth-and-room-geometry}

Hittewering en verblindingsbescherming gaan normaal gesproken naar een vaste stand (*Hitteweringsstand*, *Verblindingsstand*).
Met drie kamermaten zakken ze slechts zover als nodig is. De woonkamer: het glas begint 90 cm boven de vloer
(*Onderkant raam boven de vloer* 90), is 150 cm hoog (*Raamhoogte* 150), en direct zonlicht mag 2 m de kamer in
schijnen (*Zon de kamer in* 2), bijvoorbeeld tot aan de bank. *Hitteweringsstand* is 30 %. Voor een raam op het
zuiden met de zon er recht voor:

| Zonshoogte | Stand die de zon binnen 2 m houdt | Gebruikt (naar beneden afgerond op 10 %, minimaal 30 %) |
|---|---|---|
| 25° | 2 % | 30 % |
| 30° | 17 % | 30 % |
| 40° | 52 % | 50 % |
| 45° | 73 % | 70 % |
| 50° | 99 % | 90 % |
| 55° | 100 % | 100 % (het rolluik blijft open) |

Zon die onder een hoek binnenkomt, legt een langere weg af naar de vloer: bij hoogte 40° met de zon 45° opzij
is de stand 98 %, gebruikt 90 %. De stand verandert hoogstens eens per 15 minuten. De formule staat in
[Hoe het werkt](how-it-works.md#heat-protection).

### Horizonprofiel {#horizon-profile}

Gebouwen en bomen blokkeren een lage zon op verschillende hoogten per richting. Druk op een heldere avond, wanneer de zon
verdwijnt achter iets terwijl hittewering of verblindingsbescherming het rolluik omlaag houdt, op de knop *Zon
is weg van het raam*. De richting van de zon en haar hoogte (plus 0,1°) worden een punt. Stel dat je over twee
avonden twee punten vastlegt: richting 200° op hoogte 25,0° (een hoge boom) en richting 230° op 12,0° (een
lager dak). *Laagste zonshoogte* is 0°:

| Zonrichting | Gebruikte horizon | Waarom |
|---|---|---|
| 184° | geen (0°) | meer dan 15° vóór het eerste punt |
| 185° | 25,0° | het eerste punt geldt tot 15° vóór zichzelf |
| 200° | 25,0° | het punt zelf |
| 215° | 18,5° | halverwege de twee punten: 25 − (25 − 12) × 15 / 30 |
| 230° tot 245° | 12,0° | het laatste punt geldt tot 15° verder |
| 246° | geen (0°) | meer dan 15° na het laatste punt |

De hoogste van de horizon en de *Laagste zonshoogte* telt: met een *Laagste zonshoogte* van 15° moet de zon in
richting 235° boven 15° staan, niet 12°. Een nieuw punt binnen 3° richting van een bestaand punt vervangt
dat punt. *Opnieuw configureren → Horizon* toont de tabel om dit aan te passen.
