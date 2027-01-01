<!-- source: 913369877a87 -->
# Hoe het werkt {#how-it-works}

Elke minuut, en telkens wanneer een invoer verandert, bepaalt de integratie voor elk rolluik waar het moet staan,
en beweegt het alleen wanneer dat verandert.

## Regels en prioriteiten {#rules-and-priorities}

Elke regel kan een stand voorstellen. Het eerste voorstel op prioriteit wint; *bovengrenzen* (*caps*) kunnen die verlagen; een *definitief*
voorstel wordt niet gewijzigd door lagere regels.

| Prioriteit | Regel | Stelt voor |
|---|---|---|
| 10 | storm | helemaal open of helemaal dicht (definitief) |
| 11 | vorst | niet bewegen (definitief) |
| 12 | vergrendeling | vasthouden, helemaal open of helemaal dicht, zoals ingesteld door een automatisering (definitief) |
| 15 | temperatuurgrenzen | dicht boven *Dicht boven* of onder *Dicht onder* (definitief) |
| 20 | handmatige pauze | laat het rolluik staan waar het gezet is (definitief) |
| 30 | uitslapen | dicht tijdens de spleet- en dagfase |
| 40 | hittewering | hooguit de hitteweringsstand (bovengrens / cap) |
| 41 | verblinding | hooguit de verblindingsstand (bovengrens / cap) |
| 50 | winter | de hele dag dicht bij strenge kou; bij schemering een gesloten rolluik nooit openen (bovengrens / cap) |
| 60 | schema | de stand van de huidige fase |

Met de schakelaar *Automatische sturing (alle rolluiken)* uit wordt er geen enkele regel geraadpleegd (ook storm niet): de
*Reden* is *Automatische sturing gepauzeerd* en er beweegt niets vanzelf.

Daarna begrenst de **maximale stand** elk automatisch doel (behalve helemaal sluiten). De sensor
*Reden* geeft aan welke regel de doorslag gaf; het attribuut `decision` vermeldt wat **elke** regel zei, op volgorde van prioriteit:
de stand die hij voorstelde (`target`, `cap` of `final`), of die de doorslag gaf (`applied`), of waarom hij
niets voorstelde (`why` met `values`), bijvoorbeeld:

```yaml
- {rule: heat, priority: 40, result: none, why: too_cold, values: {outdoor: 9.5, limit: 22}}
- {rule: glare, priority: 41, result: cap, position: 40, applied: true, why: bright,
   values: {factor: 100, limit: 55}}
```

Codes: `off`, `night`, `below_horizon`, `above_overhang`, `not_facing` (de zon staat niet voor het
raam), `not_sunny`, `too_cold`, `waiting` / `leaving` (seconden tot de vertraging afloopt), `bright` /
`not_bright` (zonfactor ten opzichte van *Verblinding vanaf*), `not_day`, `phase`, `calm`, `no_frost`, `within_limits`,
`no_pause`, `not_cold`, `locked` / `unlocked` (de vergrendelingsregel), en voor de deur-ondergrenzen (vermeld als
`contacts`, vóór alle regels) `opened`, `opened_hold`, `tilted`, `tilted_hold` en `contacts_closed`. De kaart toont de lijst onder **Waarom?**. Het attribuut wordt niet opgeslagen in de
geschiedenis (het verandert bij elke evaluatie).

![Een rolluikkaart met de beslissingenlijst geopend: hittewering begrenst de 100 % van de dag op 30 %](images/card-why.png)

**Beweegt alleen bij veranderingen.** Het doel van het schema wordt gestuurd wanneer een fase begint, wanneer een instelling verandert, of wanneer
een hogere regel eindigt. Een rolluik dat halverwege een fase is bewogen, blijft daar staan tot de volgende fase.

### Welke regel wint (voorbeelden) {#which-rule-wins-examples}

De regels worden van bovenaf geraadpleegd; de eerste met een doel beslist, bovengrenzen verlagen dit alleen. `cover.living_room`
heeft *Maximale stand* 100 %, *Hitteweringsstand* 30 %, *Verblindingsstand* 40 %. 's Avonds om 22:00 is het nacht
(doel 0 %), de dagfase wil 100 %.

| Situatie | Voorstellen | Resultaat | *Reden* |
|---|---|---|---|
| Dag, zonnig en 30 °C, zon op het raam | hitte: cap 30 %, schema: 100 % | 30 % | hittewering |
| Zelfde, en felle zon (verblinding 40 %) | hitte cap 30 %, verblinding cap 40 % | 30 %: de laagste cap | hittewering |
| Zelfde, en storm (modus *Dichtstbijzijnde eind*) | storm (definitief): de andere willen 30 %, onder 50 → dicht uiteinde | 0 % | storm |
| Storm, en de andere willen 100 % (geen zon) | storm: 100 is minstens 50 → open uiteinde | 100 % | storm |
| Je drukt om 10:00 op de wandschakelaar midden in een hittefase | handmatige pauze (definitief) | blijft staan waar je hem zette tot de volgende fase | handmatig |
| 10:00, vergrendeling *Geforceerd open* ingesteld door automatisering, zonnig en warm | vergrendeling (definitief) | 100 % | vergrendeld |
| Zelfde vergrendeling, en vorst | vorst (definitief, komt eerst) | niet bewogen | vorst |
| Dicht onder 5 °C, buiten 3 °C, je opent het rolluik met de hand | temperatuurgrenzen (15) vóór handmatig (20) | binnen enkele seconden weer gesloten | temperatuurgrenzen |
| Dag, geen zon, 15 °C, uitslapen actief | uitslapen 0 % | 0 % tot de uitslaaptijd | uitslapen |
| Dag, hitte-cap 30 %, *Maximale stand* 80 % | hitte-cap 30 %; het maximum begrenst alleen naar boven | 30 % | hittewering |
| Dag wil 100 %, *Maximale stand* 80 % | schema 100 % | 80 % | schema |
| Nacht, *Minimale stand* 25 % | schema 0 % | 25 %, na eerst helemaal sluiten | schema |
| *Sluiten boven* bereikt, *Hitte: dicht betekent* = *Spleet* | temperatuurgrens (definitief), spleet | de spleet | hittegrens |
| Deur open, *Buitensluitstand* 100 %, hitte-cap 30 % | ondergrens na de regels | 100 % | buitensluitbeveiliging |
| Raam gekanteld, *Ventilatiestand* 50 %, hitte-cap 30 % | ondergrens na de regels verhoogt 30 → 50 | 50 % | ventilatie |

Een ondergrens van een contact **verhoogt** alleen: met het rolluik op 30 % en een ventilatiestand van 20 % beweegt er
niets. Een bovengrens (cap) verlaagt alleen: een rolluik dat al op 20 % staat, wordt door hittewering niet verhoogd naar 30 %.

```mermaid
flowchart LR
  I["invoer: tijd, zon, pv of lux, temperaturen, wind"] --> R["regels op prioriteit"]
  R --> L["maximale stand"]
  L --> C["kalibratie: werkelijke stand → modulestand"]
  C --> M["cover.set_cover_position, alleen wanneer het doel verandert;<br/>helemaal open/dicht via cover.open_cover / close_cover"]
```

## De dag van een rolluik {#the-day-of-a-shutter}

```mermaid
stateDiagram-v2
    [*] --> Nacht
    Nacht --> Spleetstand: spleettijd (doordeweeks of weekend)
    Spleetstand --> Dag: open-tijd
    Nacht --> Dag: open-tijd (geen spleetfase)
    Dag --> Schemer: zonsondergang + schemerminuten
    Schemer --> Nacht: zonsondergang + sluitminuten, binnen niet vóór / niet na
    Dag --> Nacht: (geen schemerfase)
```

Weekenddagen en feestdagen gebruiken de weekendtijden. Met *Niet vóór zonsopkomst* wacht de ochtend op de zon.
Zonsopkomst en zonsondergang worden berekend op basis van je Home Assistant-locatie.

### Daglichtgrens {#daylight-gate}

Met de [daglichtgrens](configuration.md#daylight-gate) wachten de overgangen in de ochtend, schemering en nacht op het
lichtniveau van een buitensensor. De geplande tijd is het vroegste moment; de wijziging vindt plaats wanneer het niveau
de aanhoudtijd heeft volgehouden, en uiterlijk op *Open niet na* of *Dicht niet na*.

```mermaid
stateDiagram-v2
    [*] --> Wachten: geplande tijd bereikt
    Wachten --> Vrijgegeven: niveau hield de aanhoudtijd aan
    Wachten --> Terugval: uiterste tijd bereikt
    Vrijgegeven --> [*]: volgende dag
    Terugval --> [*]: volgende dag
```

Eenmaal vrijgegeven blijft een wijziging voor die dag vrijgegeven: er wordt niet meer naar het lichtniveau gekeken. Zonder lichtsensor,
bij een onleesbare sensor op het uiterste tijdstip of met de daglichtgrens uit loopt het schema zoals altijd.

### Nachtstand en referentierit {#night-position-and-reference-run}

De nachtfase gaat naar de *Nachtstand* (0 % = dicht), naar de spleet met *Nacht-spleet*, of naar de *Minimale stand* als
die hoger is. Boven 0 % sluit het rolluik eerst helemaal (*eerst dicht*), zodat de module elke nacht haar
positieschatting corrigeert.

Een module voert tussenstanden uit op haar eigen looptijdschatting en corrigeert die alleen aan een eindpunt. De
integratie telt de standcommando's sinds het rolluik voor het laatst een eindpunt haalde (ook met de hand of met de
knoppen van de module). Na *Referentierit na* bewegingen (standaard 4) gaat de volgende automatische beweging eerst
naar een eindpunt en dan naar de stand. Het eindpunt met de kortste route wordt gekozen; het open eindpunt valt af
onder een *Maximale stand* van 100 % (er kan iets het rolluik blokkeren), het dichte eindpunt zolang een deur- of
kantelraamcontact het omhoog houdt. Niet bij vorst, een handmatige pauze, een vergrendeling `hold` of de kalibratie;
een storm gaat sowieso naar een eindpunt. De sensor *Reden* toont `reference_run` zolang er een loopt. Zie
[Rolluiken die nooit een eindpunt halen](calibration.md#shutters-that-never-reach-an-end).

## Zon op het raam {#sun-on-the-window}

De integratie berekent de stand van de zon (NOAA-algoritme, circa 0,1°) en de invalshoek `i`
tussen de zon en de naar buiten gerichte normaal van het raam:

```
cos i = sin α · cos β + cos α · sin β · cos(γ − A)
```

met zonshoogte `α`, zonsazimut `γ`, raamrichting `A` en hellingshoek van het raam `β`. De zon staat **op het
raam** wanneer deze boven de horizon staat, tussen de laagste en hoogste zonshoogte van het rolluik ligt, en
`i` kleiner is dan de grootste invalshoek (85°).

**Horizon.** Gebouwen en bomen blokkeren een lage zon op verschillende hoogtes in verschillende richtingen. Druk op de
knop *Zon is weg van het raam* (op het apparaat van het rolluik, of op de kaart terwijl hittewering of verblinding het rolluik heeft laten zakken) op
het moment dat de zon achter een obstakel verdwijnt: de huidige richting en hoogte van de zon worden een punt van
de horizon van het raam, en de zon is direct van het raam af. Een punt binnen 3° richting vervangt een ouder
punt. Tussen punten wordt de horizon geïnterpoleerd; de buitenste punten gelden tot 15° verder; elders geldt alleen
*Laagste zonshoogte*. De hoogste van de twee telt. Bekijk en bewerk de punten onder
*Opnieuw configureren → Horizon*.

## Is het zonnig? {#is-it-sunny}

De basiscontroller gebruikt **één** zonbron: PV-vermogen of lichtsensoren (lux), nooit allebei.

Beide zijn een directe maat voor zonneschijn, maar hun waarde bij heldere hemel hangt af van de panelen of van waar de
sensor zich bevindt. De integratie **leert** dit: de hemel is verdeeld in cellen van zonnestanden (10° × 5°), en voor
elke cel wordt de hoge dagwaarde (95e percentiel) van de afgelopen 30 dagen bijgehouden. De **zonfactor** is de
huidige waarde als fractie van die referentie. Zonnig vanaf 60 %, niet meer zonnig onder 45 %.

Tot een cel 7 dagen geschiedenis heeft:

| Zonbron | Dan |
|---|---|
| PV-vermogen | een ruwe heldere-hemelkromme op basis van het piekvermogen pv, indien ingesteld |
| Lichtsensoren | zonnig vanaf een vaste grens (30.000 lx), niet zonnig onder 80 % daarvan |

De ruwe PV-kromme gebruikt de invalshoek van de zon op de panelen (*Helling panelen* en *Richting panelen*), waardoor een
lage winterzon op schuine panelen naar verwachting veel meer oplevert dan op platte panelen. Dit modelleert alleen direct
zonlicht; bij een lage zon bestaat het meeste PV-vermogen uit diffuus licht, waardoor de kromme nooit onder de waarde voor platte
panelen met de zon op **10°** zakt. Zolang de referentie nog vers is, speelt de toestand van de weerentiteit mee: onder
10° geeft die de doorslag (`sunny` of `partlycloudy`: zonnig), en vanaf 10° blokkeert een hemel die niet zonnig is (`cloudy`, `rainy`,
`fog`, …) felle zon. De factor wordt nog steeds weergegeven; `source` is dan `pv_peak_weather`. Een grijze dag
telt daardoor niet als felle zon. De attributen `learned_days` en `learned_days_needed` van de zonfactor
tonen hoe ver de huidige cel geleerd is.

Zonder waarden (of zonder zonbron) gebruikt hij de toestand van de weerentiteit, en anders alleen de geometrie.

### Leren (de eerste weken) {#learning-the-first-weeks}

De integratie **traint zichzelf** op jouw installatie: hij weet van tevoren niet hoeveel PV-vermogen of licht
je sensoren bij een heldere hemel geven. Dat leert hij uit de waarden die hij ziet, per cel van de hemel.

- Een cel wordt vertrouwd na **7 dagen** met gegevens. Een cel krijgt alleen gegevens zolang de zon erin staat, dus de cellen
  rond het middaguur zijn als eerste geleerd, de cellen voor de vroege ochtend en late avond later, en de zonnestanden van
  een ander seizoen pas in dat seizoen: het leren gaat het hele jaar door.
- Elke cel bewaart de **laatste 30 dagen**, zodat de referentie de seizoenen volgt, evenals vervuilde of schoongemaakte panelen, een boom
  die gegroeid of gekapt is, of extra panelen.
- Tot een cel is geleerd, gebruikt de integratie de ruwe kromme van *Piekvermogen pv* (of de vaste lux-grens)
  en, vanaf 10° zonshoogte, de toestand van de weerentiteit (zie hierboven). De sensor *Zonfactor* toont welke: het attribuut
  `source` is tijdens het leren `pv_peak` of `pv_peak_weather` (lichtsensoren: `lux_limit`), daarna `learned` (lichtsensoren:
  `lux_learned`); `learned_days` en `learned_days_needed` geven aan hoe ver de huidige cel is.
- De gemiddelde buitentemperatuur over 24 uur voor de winterstand begint bij installatie: op de eerste dag beslaat deze de
  uren sinds de installatie.

Wat te doen tijdens het leren:

- Vul het *Piekvermogen pv* van de panelen in (zie [Instellingen](configuration.md#sources)), de *Helling panelen*
  en de *Richting panelen*, en een weerentiteit: hoe beter de ruwe kromme, hoe beter de eerste weken verlopen.
- Stel *Zonnig vanaf* of *Verblinding vanaf* niet bij op basis van wat er in de eerste week gebeurt: bekijk dit pas opnieuw zodra `source` op
  `learned` staat voor de momenten van de dag die ertoe doen.
- Er gaat niets verloren bij een update of herstart: de geleerde waarden worden opgeslagen. Het verwijderen van de basiscontroller
  start het leerproces opnieuw.

Voorbeeld: geïnstalleerd op 1 maart, `cover.living_room` kijkt naar het zuiden. De cellen rond het middaguur hebben rond
8 maart hun 7 dagen bereikt. Een ochtendcel waar de zon op heldere dagen een halfuur per dag doorheen beweegt, heeft tegen die tijd ook 7 dagen aan gegevens.
De integratie telt dagen met gegevens, niet zonnige dagen: grijze dagen verlagen de referentie nauwelijks, omdat
het de hoge waarde (95e percentiel) van de dagen betreft. Een cel die geleerd is in een week zonder heldere hemel begint te
laag en corrigeert zichzelf op de eerstvolgende heldere dagen. De zon staat in het voorjaar elke week hoger, dus in mei staat de
middagzon in cellen waar hij in maart nooit stond: die worden in mei geleerd.

**Lichtsensoren:** de hoogste sensor van de basiscontroller telt. Een rolluik kan een eigen
**gevel-lichtsensor** hebben; die sensor beslist dan voor dat rolluik, met een eigen geleerde referentie. Veel
bewegingssensoren meten slechts tot enkele duizenden lux en kunnen zon niet onderscheiden van heldere bewolking: de bronnenpagina
toont voor elke sensor de hoogste waarde van de afgelopen 30 dagen.

### Zonfactor en verblindingsgrens: voorbeelden {#sun-factor-and-glare-threshold-examples}

**Geleerde referentie (pv).** `sensor.pv_power` bereikte 4.000 W op de helderste dagen rond deze zonnestand
(de referentie). Dan geldt:

| `sensor.pv_power` | Zonfactor | Zonnig? |
|---|---|---|
| 1.600 W | 40 % | nee |
| 2.400 W | 60 % | ja, vanaf hier |
| 2.000 W | 50 % | nog steeds ja (de zonnige toestand blijft behouden tot 45 %) |
| 1.700 W | 42 % | nee, onder 45 % (1.800 W) |
| 2.800 W | 70 % | ja; met *Verblinding vanaf* 70 % begint de verblinding |
| 2.200 W | 55 % | nog steeds verblinding (dit houdt stand tot 15 punten onder *Verblinding vanaf*) |
| 2.000 W | 50 % | verblinding eindigt |

**Verse referentie, piekvermogen pv.** Bij 5 kWp, panelen onder 35° gericht op het zuiden en de zon op 55° hoogte pal in het
zuiden, staat de zon loodrecht op de panelen: de ruwe kromme verwacht 0,8 × 5.000 W = 4.000 W. Zonnig vanaf
2.400 W. Een grijze lucht van de weerentiteit blokkeert dit vanaf 10° hoogte nog steeds.

**Verse referentie, lichtsensor.** De vaste grens van 30.000 lx komt overeen met een referentie van 50.000 lx. 35.000 lx is
70 %, dus bereikt net *Verblinding vanaf* 70 %; zonnig vanaf 30.000 lx, niet zonnig onder 24.000 lx.

Verhoog *Verblinding vanaf* (80 %) als het rolluik zakt voor licht dat je niet stoort; verlaag het (50 %) om eerder
te reageren.

## Hittewering {#heat-protection}

Wanneer de zon op het raam staat, het zonnig is en het warm is (buiten- of kamertemperatuur op of boven de
grens), zakt het rolluik na 5 minuten naar zijn hitteweringsstand. Het gaat weer omhoog 20 minuten nadat
een van deze voorwaarden wegvalt, of direct zodra de zon voorbij het raam is gedraaid. Overdrijvende wolken laten het rolluik niet op
en neer bewegen.

Hittewering start ook wanneer er noch een buiten- noch een kamertemperatuur beschikbaar is (het telt dan als warm).
Na een herstart gaat een rolluik waarvan de voorwaarden al gelden direct naar de hitteweringsstand, zonder de 5 minuten wachttijd.
Handmatige pauze, uitslapen en vergrendeling blijven bewaard na een herstart.

**Hete dag.** Met een weerentiteit leest de integratie bij de start (en zodra de weerentiteit beschikbaar is)
en elke 30 minuten het dagmaximum uit de dagelijkse weersverwachting. Wanneer dit *Hete dag vanaf (verwachting)* bereikt (28 °C; een rolluik kan een eigen waarde gebruiken),
wacht de hittewering niet meer op de buiten- of kamertemperatuur: op zo'n dag zakt het rolluik zodra de zon op het raam staat en het zonnig is,
na dezelfde 5 minuten, zelfs op een koele ochtend. Leeglaten in
de basisinstellingen schakelt dit uit; zonder weerentiteit of dagelijkse verwachting verandert er niets.

**Hitteweringsstand volgt de zon.** Met *Onderkant raam boven de vloer*, *Raamhoogte* (of
die uit de kalibratie) en *Zon de kamer in* ingesteld, laten hittewering en verblinding het rolluik slechts zover zakken als nodig is
om direct zonlicht binnen die diepte over de vloer te houden. Voor een verticaal raam, met zonshoogte `e` en `γ`
de horizontale hoek van de zon met de raamnormaal, is de profielhoek `tan φ = tan e / cos γ`; licht door de bovenkant van een opening `o`
boven de onderkant van het glas `s` reikt `(s + o) / tan φ` de kamer in, dus

```
o = depth · tan φ − s          position = 100 · o / window height
```

De stand wordt naar beneden afgerond op 10 %, nooit lager dan de vaste *Hitteweringsstand* / *Verblindingsstand*, en
verandert hooguit eens per 15 minuten. Een hoge zomerzon laat zo het grootste deel van het raam open; een lage zon sluit
het tot de vaste stand. Een schuin raam behoudt de vaste stand. *Zon op het raam* toont de berekende
stand als `shading_from_depth`.

## Verblindingsbescherming {#glare-protection}

Hittewering heeft warmte nodig; een lage winterzon kan verblinden op een koude dag. **Verblinding** (schakelaar per
rolluik, standaard uit) laat het rolluik na 5 minuten zakken naar zijn **verblindingsstand** wanneer:

- de zon op **dit raam** staat (dezelfde raamrichting, hellingshoek, grootste invalshoek en zonshoogten
  als bij hittewering), zodat een noordelijk raam nooit reageert op een zon in het zuiden;
- de zon **fel** is: de zonfactor (PV-vermogen of licht als deel van de waarde bij heldere lucht, of de eigen factor van de gevel-lichtsensor)
  op of boven *Verblinding vanaf* (70 %) ligt. Zonder zonfactor beslist *Zonnig*;
- het de **dagfase** van het schema is (niet spleetstand, schemer of nacht).

Er wordt niet naar de temperatuur gekeken en het werkt ook in de winter. Eenmaal gezakt blijft het rolluik staan tot de zonfactor 15
punten onder *Verblinding vanaf* komt; het gaat 20 minuten nadat een voorwaarde wegvalt weer omhoog, direct zodra de zon van het
raam verdwijnt of de dagfase eindigt. Als ook hittewering actief is, wint de laagste stand.

## Handbediening {#manual-operation}

Een standswijziging die de integratie niet heeft gestuurd is **handbediening**: een wandschakelaar, een afstandsbediening, de app van de module of
de eigen cover- en *Opening raam*-entiteiten van de integratie. Met een motorvermogensensor wordt een handmatige beweging binnen een
seconde opgemerkt. Dit geldt ook terwijl de integratie zelf het rolluik beweegt: de schakelaar indrukken tegen de
richting van een automatische beweging in, of deze halverwege stoppen (met een vermogensensor), telt als handbediening, en de
integratie stuurt zijn stand niet opnieuw. Vervolgens:

| Na handbediening | Effect |
|---|---|
| pauze tot de volgende fase (standaard) | de automaat laat het rolluik met rust tot de volgende fasewisseling |
| een tijd lang pauze | … gedurende *Pauze na handbediening* (120 min) |
| negeren | geen pauze |

De automaat **hervat**:
- wanneer de pauze afloopt (het rolluik beweegt dan naar de gewenste stand);
- met de knop *Automaat hervatten*, of door de schakelaar *Automatisch* aan te zetten: het rolluik beweegt direct;
- wanneer je het rolluik met de hand naar de stand beweegt die de automaat toch al wilde.

Een handmatige actie beëindigt ook het uitslapen. Storm blijft actief tijdens een pauze, evenals de temperatuurgrenzen (die gaan
voor de pauze).

**Voorbeelden** voor `cover.living_room`, met het standaard *pauze tot de volgende fase*. De dagfase begint om
07:00, schemering om 20:00:

| Tijd | Wat er gebeurt | Resultaat |
|---|---|---|
| 09:00 | je sluit het rolluik via de wandschakelaar | gepauzeerd; hittewering en schema laten het met rust |
| 15:00 | nog steeds gepauzeerd, de zon staat op het raam en het is 30 °C | blijft dicht; geen hitteweringsbeweging |
| 20:00 | schemerfase begint | pauze voorbij; het rolluik beweegt naar de schemerstand |

Met *een tijd lang pauze* (120 min) geeft dezelfde schakelaar om 09:00 de regeling om 11:00 weer terug: het rolluik beweegt
dan naar wat gewenst is. Met *negeren* is er helemaal geen pauze: de volgende evaluatie (binnen enkele seconden) stuurt
de gewenste stand opnieuw, zodat het rolluik vrijwel direct teruggaat. Gebruik dat als je wilt dat de wandschakelaar alleen tijdelijk
bijstuurt, maar de automaat niet overruled.

Als om 09:00 de gewenste stand 100 % is en je opent het rolluik met de hand naar 100 %, eindigt de pauze direct
(je deed wat de automaat wil).

## Vergrendelingen {#locks}

Een automatisering kan een rolluik vergrendelen met de [actie](actions.md) `smart_shutter_control.set_lock`, of je kunt
de keuzelijst *Vergrendeling* van het rolluik instellen. De vergrendeling is een eigen regel, en zolang deze actief is beslist hij voor
alles wat eronder staat. De modi:

| Modus | Het rolluik |
|---|---|
| *Vasthouden* | wordt niet bewogen door de integratie; het blijft staan waar het staat |
| *Geforceerd open* | gaat helemaal open (100 %), ook boven de *Maximale stand*: een expliciete opdracht, zoals handbediening |
| *Geforceerd dicht* | gaat helemaal dicht (0 %) |
| *Geen* | is niet vergrendeld |

**Volgorde.** Storm komt eerst, dan vorst, dan de vergrendeling: bij storm gaat het rolluik naar de stormstand
en bij vorst wordt het niet bewogen, wat de vergrendeling ook zegt; de vergrendeling geldt weer zodra die voorbij zijn. Temperatuurgrenzen,
handmatige pauze, uitslapen, hittewering, verblinding, winter en het schema worden niet gebruikt zolang de
vergrendeling actief is.

**Deur-ondergrenzen.** De ondergrenzen voor buitensluiten en ventilatie gelden na de regels (zie hieronder): een *Geforceerd dicht*
rolluik wordt nog steeds opgetild naar zijn buitensluitstand of ventilatiestand zolang de deur openstaat of het raam gekanteld
is, en gaat daarna weer dicht. De *Reden* is dan *Buitensluitbeveiliging* of *Ventilatie*.

**Hoe een vergrendeling eindigt.**

- De duur ervan is verstreken (een vergrendeling ingesteld zonder duur blijft actief tot deze wordt opgeheven).
- De actie met modus *Geen*, of de keuzelijst ingesteld op *Geen*.
- Elke handmatige actie op dat rolluik (wandschakelaar, afstandsbediening, app, of de eigen cover- of opening-entiteit van de integratie): de vergrendeling eindigt en de gebruikelijke [handbediening](#manual-operation) volgt.
- De knop *Automaat hervatten*, die ook een handmatige pauze beëindigt.

Wanneer een vergrendeling eindigt, beweegt het rolluik naar wat de automaat wil. Een nieuwe vergrendeling vervangt degene
die actief is, inclusief de modus en eindtijd. Met de schakelaar *Automatisch* van het rolluik uit, of *Automatische sturing
(alle rolluiken)* uit, beweegt er niets; de vergrendeling blijft bewaard en is weer van toepassing zodra de automaat weer aan staat, tenzij hij
is verlopen. Een vergrendeling en zijn eindtijd blijven bewaard bij een herstart. Zolang de kalibratie-assistent draait, wacht de vergrendeling.

De sensor *Reden* toont *Vergrendeld*, en het beslissingstrace vermeldt welke modus.

**Voorbeelden.** `cover.living_room` heeft een dagelijks schema en hittewering:

| Automatisering stelt in | Om 14:00, zonnig en 30 °C | Resultaat |
|---|---|---|
| `hold`, 120 minuten, om 13:00 | hittewering wil 30 % | het rolluik blijft staan waar het staat tot 15:00; daarna beweegt het naar 30 % |
| `force_open`, geen duur | zou zakken | 100 % tot de vergrendeling op `none` wordt gezet |
| `force_closed` gedurende 60 minuten (film) | – | 0 % tot het uur voorbij is; daarna wat de regels willen |
| `hold`, daarna druk je op de wandschakelaar | – | de vergrendeling eindigt; de gebruikelijke handmatige pauze volgt |
| `hold` terwijl de wind boven de grens ligt | storm beslist | het rolluik gaat naar de stormstand; het vasthouden geldt weer na de storm |

## Buitensluitbeveiliging en ventilatie {#lockout-and-ventilation}

Een geopend contact tilt het rolluik direct op naar zijn buitensluitstand en houdt het daar zolang de deur of
het raam openstaat. Een actieve handmatige pauze eindigt, maar een handmatige beweging terwijl het openstaat wordt gerespecteerd. Bij storm betekent
de buitensluit-ondergrens helemaal open, en dit mag boven de maximale stand gaan. Tegelijk geopend en gekanteld gebruikt de
buitensluit-ondergrens.

Een gekanteld contact houdt het rolluik op de ventilatiestand, of op de spleetstand wanneer *Ventilatiestand*
leeg is. Ventilatie is comfort: de maximale stand en storm blijven van toepassing.

Er beweegt niets tijdens vorst (het rolluik kan vastgevroren zijn), tijdens kalibratie, met de schakelaar *Automatisch*
van het rolluik uit of met de hele integratie gepauzeerd. Een contact dat niet beschikbaar is (`unavailable`), behoudt zijn laatste status.

Wanneer een contact sluit, blijft de ondergrens nog één minuut actief, zodat even naar buiten of binnen lopen het rolluik niet direct in beweging brengt.
Na deze wachttijd beweegt het rolluik naar de stand die de regels willen. De *Reden* is *Buitensluitbeveiliging* of
*Ventilatie* zolang het contact het optilt of vasthoudt.

**Voorbeelden.** `cover.living_room` heeft *Buitensluitstand* 100 %, *Ventilatiestand* 30 %, *Maximale stand* 80 %,
en het schema heeft hem voor de nacht gesloten (0 %). `binary_sensor.terrace_door` is het geopende contact,
`binary_sensor.kitchen_window` het gekantelde:

| Moment | Resultaat |
|---|---|
| 22:00 terrasdeur gaat open | het rolluik gaat naar 100 % (boven het maximum: veiligheid eerst) |
| 22:05 deur gaat dicht | blijft 60 s op 100 %, gaat daarna naar 0 % |
| 22:10 de deur is dicht en het raam is gekanteld (het eigen rolluik van het keukenraam werkt hetzelfde) | het rolluik gaat naar 30 % en blijft daar staan |
| 22:15 zowel open als gekanteld | 100 %: geopend wint |
| bij storm met de terrasdeur open | 100 %: de buitensluit-ondergrens betekent helemaal open |
| vorst, deur open | niet bewogen: het rolluik kan vastgevroren zijn |
| *Ventilatiestand* leeg | het rolluik gaat naar de spleetstand, de kleinste opening boven dicht |

## Kwam de beweging aan? {#did-the-move-arrive}

Na elke stand die de integratie stuurt (automatisch of via de eigen entiteiten), controleert deze of het
rolluik daar is aangekomen: met een motorvermogensensor zodra de motor is gestopt (op zijn vroegst na 10 s, zodat een
commando dat de motor nooit heeft gestart ook wordt opgemerkt), zonder sensor na 1,5 × de looptijd + 30 s
(180 s wanneer de looptijd niet bekend is). De integratie vraagt de module om zijn stand en accepteert ±2 %. Als het
rolluik daar niet staat, wordt hetzelfde commando **nog één keer** gestuurd. Komt ook dat niet aan, dan schakelt de binaire
sensor *Vastgelopen* in en verschijnt er een reparatiemelding onder *Instellingen → Reparaties*; beide verdwijnen bij de volgende beweging
die wel aankomt. Een handmatige beweging tussendoor (wandschakelaar, afstandsbediening) annuleert de controle. Ook **Stop** op de eigen cover-entiteit van de integratie annuleert de controle: een beweging die je hebt gestopt wordt niet opnieuw gestuurd. De automaat gaat gewoon door
als altijd: vastgelopen zijn blokkeert de volgende beslissing niet.

## Storm {#storm}

Het is storm zolang de windsnelheid of de windstoten op of boven hun grens liggen, tot 15 minuten na de laatste waarde
daarboven. Tijdens een storm staat een rolluik met automatische sturing **alleen helemaal open of helemaal dicht**, nooit
ertussenin (halfopen lamellen vangen wind):

- *Dichtstbijzijnde eind* (standaard): het eind dat het dichtst ligt bij wat de andere regels nu willen. Een rolluik dat overdag open
  vergrendeld staat, sluit wanneer de avond begint.
- *Helemaal open* of *Helemaal dicht*: altijd dat eindpunt.
- Een rolluik waarvan de maximale stand onder 100 % ligt, sluit.

Een handmatige beweging naar een tussenstand wordt binnen enkele seconden teruggestuurd naar een uiteinde; slepen op de kaart
springt direct naar een uiteinde.

Een jaloezie negeert *Stand bij storm* en de maximale stand: bij storm gaat ze altijd helemaal omhoog.

| Situatie | Rolluik | Jaloezie |
|---|---|---|
| storm, *Dichtstbijzijnde eind*, maximum 100 % | dichtstbijzijnd eind | 100 % |
| storm, maximum 80 % | 0 % | 100 % |
| storm, *Helemaal dicht* | 0 % | 100 % |

### Langer rust in het donker {#longer-calm-in-the-dark}

Een rolluik of jaloezie die 's nachts weer zakt maakt lawaai, daarom kan de vrijgave strenger zijn zolang de zon
onder de horizon staat. De grenzen voor het donker starten nooit een storm, ze houden alleen een lopende storm
vast. Een voorbeeld met *Storm: windsnelheid vanaf* 22 km/h, *Storm voorbij na* 10 min, *In het donker: storm
voorbij na* 70 min en *In het donker: rustig onder (wind)* 14 km/h:

| Tijd | Wind | Gevolg |
|---|---|---|
| 23:00 | 25 km/h | storm, helemaal omhoog |
| 23:10 | 18 km/h | onder de stormgrens maar niet rustig: het wachten begint opnieuw |
| 23:30 | 8 km/h | rustig, de laatste onrust was om 23:10 |
| 00:20 | 8 km/h | 70 minuten na 23:10: de storm is voorbij, de nachtpositie geldt weer |

Overdag zou dezelfde 18 km/h niets uitstellen: de storm eindigt 10 minuten na de laatste waarde van 22 km/h of
meer. Het attribuut `until` van de stormsensor toont het verwachte einde.

## Jaloezieën: de lamellen {#venetian-blinds-the-slats}

(Experimenteel.) Elke situatie heeft een eigen lamellenopening: na zonwering, een donkere ochtend (de
daglichtgrens wacht), overdag, schemering en nacht (zie [Jaloezieën](configuration.md#venetian-blinds)). Staat
de jaloezie waar ze moet staan en vraagt de situatie een andere opening dan de lamellen hebben, dan stelt de
sturing die in: met de kantelstand of met een korte beweging omhoog. Storm, vorst, een slot, de raamcontacten en
een handmatige pauze geven geen lamellenstap. Na een korte beweging staat de jaloezie een paar procent hoger dan
het doel; de sturing onthoudt dat en stuurt haar niet opnieuw omlaag, want dat zou de lamellen sluiten.
Meldingen tijdens die beweging gelden niet als handbediening; een beweging omlaag tijdens de stap wel.

## Vorst {#frost}

Bij of onder de vorstgrens bewegen de rolluiken niet automatisch: ze kunnen vastgevroren zijn aan het kozijn. Vorst
eindigt 60 minuten nadat de temperatuur weer boven de grens is gestegen. Storm blijft actief tijdens vorst.

## Winter {#winter}

De winterstand is actief zolang de tijdgewogen gemiddelde buitentemperatuur van de afgelopen 24 uur onder 12 °C ligt (of
wanneer de keuzelijst *Winterstand* op *Aan* staat). In de winter:

- blijft een rolluik bij of onder −5 °C **de hele dag dicht** ter isolatie (een handmatige actie overrulet dit);
- gaat een open rolluik 's avonds naar de schemerstand en sluit daarna zoals gebruikelijk, maar een rolluik dat al dicht is
  **blijft dicht**;
- opent het schema het rolluik bij zon op het raam overdag voor gratis zonnewarmte (hittewering is niet
  actief in de kou).

## Afwezig en vakantie {#away-and-holiday}

Het huis telt als **afwezig** wanneer de aanwezigheidsentiteit (een zone, persoon, device tracker, groep of binaire sensor,
ingesteld onder *Afwezig en vakantie*) gedurende *Afwezig na* (15 minuten) onafgebroken heeft aangegeven dat er niemand thuis is, of
wanneer de schakelaar *Vakantie* aan staat. Thuiskomen telt direct. Een status `unknown` of `unavailable` telt als
thuis, zodat er niets verandert als een sensor uitvalt. Na een herstart met niemand thuis telt het huis weer als afwezig
na verloop van *Afwezig na* vanaf de start. Zonder aanwezigheidsentiteit is het huis nooit afwezig, tenzij het vakantie is.
De binaire sensor *Afwezig* geeft dit weer.

Tijdens afwezigheid:

- Begint de **hittewering** bij lagere temperaturen: beide grenzen zijn *Afwezig: warmtebescherming lager met* (3 °C)
  lager, voor elk rolluik, ook een rolluik met eigen grenzen. De hitteweringsstand, de zon, de controle op zonnig en
  de grens voor de hete-dagverwachting blijven ongewijzigd. Voorbeeld: met de standaardwaarden weert een rolluik hitte bij een buitentemperatuur
  van 22 °C of een kamertemperatuur van 24 °C; bij afwezigheid weert het hitte bij **19 °C of 21 °C**.
- Doet de **verblinding** niets. Een rolluik dat gezakt was wegens verblinding gaat weer omhoog volgens de gebruikelijke open-vertraging.
- Blijft al het overige (schema, winter, storm, vorst, vergrendelingen, handbediening, deuren en ramen) ongewijzigd. Bij
  koel weer is er geen extra beschaduwing: de zonnewarmte in de winter blijft behouden.

Wanneer iemand thuiskomt, gelden bij de volgende evaluatie weer de gebruikelijke grenzen. De hittewering eindigt dan via
de gebruikelijke open-vertraging, zodat een rolluik niet direct omhoogschiet op het moment dat de deur opengaat.

### Vakantie: een bewoond huis {#holiday-a-lived-in-house}

Met vakantie verschuift elke schematijd een beetje, zodat de rolluiken niet elke dag op exact dezelfde
minuut openen en sluiten. De ochtend (spleetstand en opening) verschuift met een willekeurig aantal minuten, de avond (schemering en
sluiting) met een ander willekeurig aantal, telkens tussen −*Vakantie: verschuiving tot* en +*Vakantie: verschuiving tot* (standaard
30 minuten). De volgorde spleetstand → open en schemering → dicht blijft behouden.

- De verschuivingen verschillen per dag en per rolluik, maar niet per herstart: ze zijn gebaseerd op een willekeurig getal dat eenmalig gegenereerd
  en opgeslagen is, de datum en het rolluik, waardoor een herstart of herladen dezelfde tijden voor dezelfde dag oplevert.
- De verschuiving komt **na** de gebruikelijke grenzen, dus op vakantie kan een rolluik tot 30 minuten vóór zonsopkomst
  openen of tot 30 minuten na de uiterste sluittijd sluiten.
- Week- en weekendtijden volgen zoals gebruikelijk de kalender. *Uitslapen* blijft ongewijzigd.

Voorbeeld: een rolluik dat om 07:30 opent, opent op de ene vakantiedag om 07:12 (ochtendverschuiving −18) en op de
andere om 07:51 (+21). De avond verschuift onafhankelijk: bij sluiting om 20:00 en een avondverschuiving van +21 sluit het
om 20:21. Het beslissingstrace van het schema toont de verschuivingen van vandaag als `shift_morning` en `shift_evening`
(minuten). Afwezig en vakantie voegen geen nieuwe reden toe: een rolluik onder hittewering toont nog steeds *Zon*.

De integratie schakelt *Vakantie* nooit vanzelf in; gebruik een automatisering (een agenda, een langdurige afwezigheid) als je
dat wilt.
