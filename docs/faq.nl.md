<!-- source: 56ddeee7bd0c -->
# Veelgestelde vragen en problemen {#faq-and-troubleshooting}

## Veelgestelde vragen {#faq}

**Vervangt het de eigen bediening van mijn rolluikmodules?**
Nee. Het beweegt je bestaande cover-entiteiten. Wandschakelaars en afstandsbedieningen blijven werken; de integratie merkt dit op en pauzeert (zie [handbediening](how-it-works.md#manual-operation)).

**Heb ik pv-panelen nodig?**
Nee. Kies in plaats daarvan lichtsensoren (lux) als zonbron, of geen: dan gebruikt de integratie de weerentiteit, en anders alleen de geometrie (hittewering treedt dan in werking zodra de zon op het raam staat en het warm is).

**Welke lichtsensor werkt goed?**
Een die direct zonlicht meet: 50.000–100.000 lx. Veel bewegingsmelders stoppen bij een paar duizend lux; de bronnenpagina toont de hoogste waarde van elke sensor in de afgelopen 30 dagen en waarschuwt wanneer deze waarschijnlijk volloopt.

**Moet ik kalibreren?**
Nee, maar zonder kalibratie betekent 50 % de helft van de looptijd (wat meestal een stuk lager is dan halverwege), en gebruikt de spleetstand een vaste modulestand (20 %).

**Kan één rolluik andere tijden aanhouden?**
Ja: *Opnieuw configureren → Schema-overrides*. Alles wat je op *Overnemen* laat staan, volgt het standaardschema.

**Hoe zorg ik dat de integratie één rolluik niet beweegt?**
Zet de schakelaar *Automatisch* van dat rolluik uit.

**Kan ik het gebruiken in automatiseringen?**
Ja. Gebruik de cover-entiteit van het rolluik van de integratie (bewegingen hiervan tellen als handbediening), de schakelaars *Automatisch* en *Uitslapen*, en de knop *Automaat hervatten*.

**Hoe sluit ik alle rolluiken bij een hagelwaarschuwing, of laat ik ze met rust tijdens het ramen lappen?**
Vergrendel ze vanuit een automatisering met de actie `smart_shutter_control.set_lock`: *Geforceerd dicht* voor een bepaalde duur, *Geforceerd open*, of *Vasthouden* om ze te laten staan waar ze staan. Storm en vorst gaan nog steeds voor, en een open deur tilt een gesloten rolluik nog steeds op. Zie [Acties](actions.md).

**Hoe bepaal ik mijn raamrichting?**
Houd een kompas-app plat tegen het glas met de bovenkant naar buiten gericht: de aflezing is de richting. Zuid is 180°, west 270°. Een raam dat 20° ten westen van zuid kijkt, is 200°. Bij een verkeerde waarde staat de zon op het verkeerde moment van de dag op het raam: controleer de binaire sensor *Zon op het raam* rond het middaguur (zuid) of 's avonds (west). Meer hierover in [Instellingen](configuration.md#window-direction-tilt-and-sun-elevations).

**Wat is het verschil tussen *Maximale stand* en *Open-stand*?**
*Open-stand* is wat het schema vraagt in de dagfase. *Maximale stand* begrenst elk automatisch doel (behalve sluiten). Met een *Open-stand* van 100 % en een *Maximale stand* van 80 % opent het rolluik tot 80 %; met een *Open-stand* van 60 % en een maximale stand van 80 %, tot 60 %. Zie [Maximale stand](configuration.md#maximum-position).

**Twee regels spreken elkaar tegen. Welke wint er?**
Die met het laagste prioriteitsnummer, met als uitzondering dat hitte- en verblindingsbescherming alleen verlagen en de laagste stand wint. Storm, vorst, vergrendeling, temperatuurgrenzen en handmatige pauze gaan voor. Zie [Welke regel wint](how-it-works.md#which-rule-wins-examples).

**Ik heb een waarde aangepast in de Instellingen van het rolluik, maar er verandert niets.**
De maximale stand, de standen voor hitte en verblinding, *Verblinding vanaf* en de schakelaars *Hittewering* en *Verblinding* zijn ook entiteiten. Zodra je de entiteit hebt gewijzigd, blijft die waarde behouden. Pas deze aan op de entiteit (zie [Entiteiten](entities.md#each-shutter)).

**Uitslapen: wat doet het?**
De schakelaar *Uitslapen* houdt het rolluik dicht in de komende spleet- en dagfase, tot *Uitslapen tot* (bijvoorbeeld 09:00) of tot een handbediening. Schakel je hem na 09:00 in, dan geldt hij voor morgenochtend.

**Waarom opent het rolluik niet helemaal?**
Controleer de *Maximale stand* en de *Open-stand* van het schema. De automaat gaat nooit boven de maximale stand; met de hand kan dat wel.

<a id="why-does-the-shutter-never-show-closed"></a>
**Waarom toont het rolluik nooit *dicht*?**
Met een *Minimale stand* (of een *Nachtstand* boven 0 %, of *Nacht-spleet*) stopt het rolluik voor 0 %, en Home
Assistant toont een cover alleen bij 0 % als *dicht*. Een automatisering die op *dicht* wacht, gaat nooit af; gebruik
de stand, bijvoorbeeld *huidige stand is hoogstens 25*.

**Waarom gaat het rolluik eerst helemaal omlaag en dan een stukje omhoog?**
Dat is *eerst dicht*: als de nachtfase een rolluik naar een stand boven 0 % stuurt, sluit het eerst helemaal zodat de
module haar positieschatting corrigeert, en gaat dan naar de stand. Na *Referentierit na* bewegingen zonder eindpunt
gebeurt hetzelfde bij elke beweging. Zet *Referentierit na* op 0 om het tellen uit te zetten (de nacht blijft eerst
sluiten). Zie [Rolluiken die nooit een eindpunt halen](calibration.md#shutters-that-never-reach-an-end).

**Mijn rolluiken gingen op een grijze ochtend omlaag voor verblinding. Waarom?**
In de eerste weken heeft de integratie het pv-vermogen bij heldere hemel nog niet voor elke stand van de zon geleerd (attribuut `learned_days` van de zonfactor ligt onder `learned_days_needed`) en gebruikt hij een globale curve op basis van het piekvermogen pv. Stel *Helling panelen* en *Richting panelen* van je panelen in (configureer de basiscontroller opnieuw) zodat die curve klopt; in het begin voorkomt een weerentiteit die bewolking meldt ook dat zon als fel wordt gezien. Heb je geen weerentiteit, voeg er dan een toe of verhoog *Verblinding vanaf* voor de eerste weken.

**Ik stopte het rolluik of keerde de richting om terwijl het bewoog, en het ging weer terug. Waarom?**
Sinds #108 wordt een omkering tijdens een automatische beweging herkend als handbediening. Halverwege stoppen wordt alleen herkend met een motorvermogensensor; zonder zo'n sensor kan de integratie een stop niet onderscheiden van een trage module en stuurt hij de stand nog een keer. Druk nogmaals op de schakelaar, of gebruik achteraf de knop *Automaat hervatten*.

**Waarom opende mijn rolluik 20 minuten te vroeg?**
Waarschijnlijk vakantiestand: als de schakelaar *Vakantie* aan staat (zie de binaire sensor *Afwezig* en de decision trace van het schema, `shift_morning` en `shift_evening`), verschuift elke schematijd met maximaal *Vakantie: verschuiving tot* minuten (standaard 30), elke dag anders, zodat het huis bewoond lijkt. Zet *Vakantie* uit, of stel de verschuiving in op 0, voor exacte tijden. Zie [Afwezig en vakantie](how-it-works.md#away-and-holiday).

**Leert de integratie? Hoe lang duurt dat?**
Ja. De integratie leert de heldere-hemelwaarde van je pv-vermogen of lichtsensoren per stand van de zon: ongeveer een week voor de standen waar de zon nu dagelijks langskomt, en de standen van een ander seizoen in dat seizoen. Tot die tijd schat hij het in. Zie [Leren](how-it-works.md#learning-the-first-weeks).

**Welk piekvermogen pv vul ik in: de panelen of de omvormer?**
De panelen: de som van hun Wp-vermogens (20 × 400 Wp = 8 kWp), ook als de omvormer een lager vermogen heeft, en voor alle systemen waarvan je pv-sensoren hebt toegevoegd. Een te lage waarde zorgt ervoor dat de zonfactor in de eerste weken te snel 100 % bereikt. Pas dit aan onder *Opnieuw configureren* van de basiscontroller.

**Het is zonnig en de zon staat op het raam, maar het rolluik gaat niet omlaag. Waarom?**
Hittewering vereist ook warmte: een buitentemperatuur vanaf 22 °C of een kamertemperatuur vanaf 24 °C (of een verwachting van een hete dag; als er niemand thuis is liggen beide grenzen 3 °C lager). Op een zonnige maar koele dag laat het rolluik bewust open. Schakel voor de verblindende lage zon in de herfst en winter *Verblinding* in. Het besluitoverzicht (*Waarom?* op de kaart) toont `too_cold` met de bijbehorende waarden.

**In de feestdagen van mijn agenda staan dagen zoals Moederdag.**
Een agenda van een online kalender bevat vaak ook feestdagen of gedenkdagen die geen officiële vrije dagen zijn. *Configureren → Feestdagen*, tweede stap: vink de dagen uit die voor jou gewone werkdagen zijn.

**Mijn lichtsensor lijkt te stoppen bij een paar duizend lux.**
Veel bewegingsmelders meten licht maar tot een paar duizend lux: ze lopen vol bij elk normaal daglicht. Wanneer je lichtsensoren kiest, toont het formulier de hoogste waarde van elke sensor in de afgelopen 30 dagen en waarschuwt wanneer er een onder 10.000 lx blijft. Gebruik een sensor buiten die 50.000 lx of meer haalt, of kies voor pv-vermogen.

**Welke windsensor moet ik gebruiken?**
Een beschutte windmeter meet te laag. De stormpagina toont de hoogste waarden van de afgelopen 30 dagen; stel de grenzen daarop af. Een windstootwaarde van een weerdienst is vaak representatiever.

**De rolluiken openen of sluiten later dan het schema aangeeft. Waarom?**
Met de [daglichtgrens](configuration.md#daylight-gate) aan wacht een verandering op het lichtniveau. De sensor *Volgende actie* toont `light_gate`: `waiting` betekent dat het niveau nog niet is bereikt. Het rolluik beweegt in elk geval op *Open niet na* of *Dicht niet na*.

**Kan ik de daglichtgrens gebruiken zonder lichtsensor?**
Nee. De daglichtpagina's bieden hun instellingen alleen aan met een lichtsensor, hetzij die van de basiscontroller of een van het rolluik. Zonder lichtsensor werkt het schema op basis van de klok en de zon.

### De jaloezie gaat na de zonwering een stukje omhoog {#the-blind-goes-up-a-little-after-sun-protection}

Dat is *Kort omhoog*, waarmee de lamellen van een jaloezie openen. Zet *Lamellen* uit als ze dicht moeten
blijven, zet de tijd van die situatie op 0 of kies een kortere. Zie
[Jaloezieën](configuration.md#venetian-blinds).

### De lamellen gaan niet open op een donkere ochtend {#the-slats-do-not-open-on-a-dark-morning}

*Donkere ochtend* vraagt de daglichtgrens met een lichtsensor, een waarde boven 0 en de jaloezie op de stand van
de nacht. Na een handbediening pauzeert de automatische sturing eerst. Een korte beweging geeft geen stap nadat
de jaloezie omhoog is gegaan.

### Kan ik een melding krijgen bij storm? {#can-i-get-a-notification-in-a-storm}

De integratie stuurt zelf geen berichten. Gebruik de stormsensor van de basiscontroller in een automatisering
(jouw entiteit en meldactie kunnen anders heten):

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
      message: "{{ 'Storm: rolluiken en jaloezieën gaan omhoog' if trigger.id == 'storm' else 'De storm is voorbij' }}"
```

## Problemen oplossen {#troubleshooting}

| Probleem | Controleer |
|---|---|
| Het rolluik beweegt niet | sensor *Reden*: uit (schakelaar *Automatisch*), handmatig (knop *Automaat hervatten*), vorst, of het rolluik staat al op het doel |
| Het beweegt weer terug nadat ik het heb verplaatst | *Na handbediening* staat op *negeren*, of er is een storm actief, of er geldt een temperatuurgrens (*Dicht boven* / *Dicht onder*): die gaan voor de handmatige pauze |
| Het gaat op en neer bij wolken | verhoog *Openen na*, of verlaag *Zonnig vanaf* |
| De lage winterzon schijnt de kamer in | schakel *Verblinding* in voor dat rolluik; stel *Verblindingsstand* en *Verblinding vanaf* in |
| Hittewering treedt nooit in werking | binaire sensor *Zon op het raam* (raamrichting, zonshoogtes); sensor *Zonfactor*; de hittegrenzen |
| Feestdagen ontbreken | *Configureren → Feestdagen*: kies de agenda, waarna de tweede stap de dagen toont. Een agenda die laat laadt, wordt opnieuw gelezen zodra deze beschikbaar is |
| Kalibratie stopt voortijdig of wacht lang | stel de *Motorvermogensensor* in of controleer deze (deze moet in rust rond 0 W meten), of meet de *Looptijd* |
| Het rolluik blijft *openen* of *sluiten* | de *Motorvermogensensor* is blijven hangen boven 5 W (de melding van 0 W is verloren gegaan). Hij telt niet meer mee als hij looptijd × 1,5 + 30 s niets heeft gemeld (180 s zonder looptijd), uiterlijk een minuut later. Voorbeeld: looptijd 40 s, dus 90 s na de laatste melding |
| De kaart staat niet in de kaartenkiezer | laad de browser opnieuw (na een update kan de oude kaart nog in de cache staan) |
| Het instelformulier weigert een waarde | het bericht geeft aan welke: een richting moet 0–360° zijn, de laagste zonshoogte onder de hoogste, een kalibratiestand 1–99 zonder dubbelen, een feestdagregel als `2026-12-24 naam` of `12-31 naam` |
| Entiteitnamen in de verkeerde taal | *Configureren → Taal*; namen die je zelf hebt aangepast blijven behouden |

**Logboeken:** voeg toe aan `configuration.yaml` en herstart:

```yaml
logger:
  logs:
    custom_components.smart_shutter_control: debug
```

**Diagnostische gegevens:** *Instellingen → Apparaten en diensten → Smart Shutter Control → ⋮ → Diagnostische gegevens downloaden* levert één JSON-bestand op voor de basiscontroller en elk rolluik: de instellingen, de zon- en weerwaarden, en per rolluik de stand, fase, reden, het besluit van elke regel, de volgende actie en de laatste opdracht. Coördinaten, de locatienaam en entiteiten van personen en device trackers zijn vervangen door `**REDACTED**`. Namen van rolluiken en de overige entiteit-id's blijven in het bestand staan, dus open en controleer het voordat je het bij een issue voegt. De sensor *Kalibratie* (attributen) en de geschiedenis van *Reden* laten ook zien wat de integratie besloot en waarom.
