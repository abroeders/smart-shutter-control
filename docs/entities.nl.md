<!-- source: 6a158f7affca -->
# Entiteiten {#entities}

Namen volgen de instelling *Taal* van de integratie (of de systeemtaal van Home Assistant).

## Basiscontroller {#base-controller}

![Apparaatpagina en entiteiten van de basiscontroller](images/ha-device-base.png)

| Entiteit | Toont of doet |
|---|---|
| sensor *Zonfactor* | pv-vermogen of verlichtingssterkte als % van de geleerde heldere-hemelwaarde voor deze zonnestand; attributen `source` (`learned`, `pv_peak`, `pv_peak_weather`, `lux_learned`, `lux_limit`, `weather`, `geometry`), `sun_source`, `weather`, `cloud_coverage` (%, uit de weerentiteit, voor de kaart), `lux`, `sun_azimuth`, `sun_elevation`, `learned_days` (dagen met gegevens voor de huidige zonnestand) en `learned_days_needed` (7: vanaf dan is `source` gelijk aan `learned`) |
| sensor *Verwachte maximumtemperatuur* | de maximumtemperatuur van vandaag uit de dagelijkse verwachting van de weerentiteit; attribuut `date` |
| binary_sensor *Zonnig* | zonfactor boven de drempelwaarde (met hysterese) |
| binary_sensor *Hete dag* | de verwachte maximumtemperatuur van vandaag bereikt de basis-hittegrens; attributen `forecast_max`, `limit` |
| binary_sensor *Weekend of feestdag* | vandaag gebruikt de weekendtijden; attribuut `holiday` (de naam) |
| binary_sensor *Storm* | storm (zie [Hoe het werkt](how-it-works.md#storm)); attributen `source` (wind of windstoot), `value`, `since`, `until`, `wind`, `gust` (km/h) |
| binary_sensor *Vorst* | vorst: geen automatische bewegingen; attribuut `since` |
| binary_sensor *Winter* | winterstand actief; attributen `mean_24h`, `mode` |
| binary_sensor *Afwezig* | aan zolang het huis als afwezig telt: niemand thuis gedurende de tijd *Afwezig na*, of vakantie; attribuut `since` (wanneer het huis afwezig werd; leeg bij thuis). Geen apparaatklasse, omdat *Aanwezigheid* het tegenovergestelde zou betekenen |
| switch *Vakantie* | aan: vakantiestand. Het huis telt meteen als afwezig en de tijden van het schema verschuiven elke dag willekeurig. Alleen jij of een automatisering zet hem aan; de integratie doet dat nooit. Blijft bewaard bij een herstart |
| select *Winterstand* | *Automatisch* (op basis van het 24-uursgemiddelde), *Aan*, *Uit* |
| switch *Uitslapen (alle rolluiken)* | schakelt uitslapen in of uit voor elk rolluik |
| switch *Automatische sturing (alle rolluiken)* | uit: geen enkel rolluik beweegt vanzelf, **ook niet bij storm**; handbediening werkt nog steeds. Weer aan: elk rolluik gaat meteen naar de gewenste stand. De eigen *Automatisch*-schakelaars van de rolluiken behouden hun toestand |

## Elk rolluik {#each-shutter}

![Apparaatpagina en entiteiten van een rolluik](images/ha-device.png)

| Entiteit | Toont of doet |
|---|---|
| cover *Rolluik* (bij een jaloezie: *Jaloezie*) | de werkelijke (gekalibreerde) stand; openen, sluiten, stoppen en stand instellen werken als een handbediening. *Openen*/*sluiten* terwijl het beweegt. Attributen `module_position`, `direction`, `calibrated`, `slit`, `physical_cover` (het entiteit-id van de cover die het beweegt). Een jaloezie heeft de apparaatklasse *blind* en toont de kantelstand als de cover er een meldt |
| number *Opening raam* | de werkelijke opening in %; instellen beweegt het rolluik daarnaartoe (handmatig, negeert de maximale stand) |
| number *Maximale stand* | de automaat opent het rolluik nooit verder |
| number *Minimale stand* | de automaat sluit het rolluik nooit verder |
| number *Hitteweringsstand* | stand tijdens hittewering |
| number *Verblindingsstand* | stand tijdens verblinding |
| number *Verblinding vanaf* | zonfactor (%) vanaf welke de zon als fel telt voor verblindingsbescherming |
| switch *Automatisch* | uit: de integratie beweegt dit rolluik niet; aan: het beweegt meteen naar de gewenste stand |
| switch *Hittewering* | hittewering voor dit rolluik |
| switch *Verblinding* | verblindingsbescherming voor dit rolluik (standaard uit) |
| switch *Uitslapen* | blijft dicht in de komende spleet- en dagfase; eindigt bij een handbediening of op *Uitslapen tot*. Schakel je hem in nadat die tijd vandaag al verstreken is, dan geldt hij voor morgen. Blijft bewaard bij een herstart |
| binary_sensor *Vastgelopen* (diagnostisch) | aan wanneer een beweging niet is aangekomen, ook niet na een tweede poging; attributen `target`, `position` (modulestanden). Een reparatiebericht meldt hetzelfde; beide verdwijnen bij de volgende beweging die wel aankomt (zie [Hoe het werkt](how-it-works.md#did-the-move-arrive)) |
| select *Vergrendeling* | *Geen*, *Vasthouden*, *Geforceerd open* of *Geforceerd dicht*: toont de vergrendeling van het rolluik en stelt er een in zonder eindtijd; attribuut `until` (de eindtijd van een vergrendeling met een duur, anders leeg). Zie [Vergrendeling](how-it-works.md#locks) en de [actie](actions.md) |
| button *Automaat hervatten* | beëindigt een handmatige pauze en een vergrendeling, en beweegt het rolluik naar de gewenste stand |
| button *Zon is weg van het raam* | legt vast waar de zon nu het raam verlaat als een punt van zijn [horizon](how-it-works.md#sun-on-the-window) |
| sensor *Reden* | waarom het rolluik staat waar het staat: geen actie, automatisch uit, automatische sturing gepauzeerd (alle rolluiken), handmatig, kalibreren, zon, schema, uitslapen, storm, vorst, hittegrens, koudegrens, winter, verblinding, vergrendeld, buitensluitbeveiliging, ventilatie. Attributen `target_position`, `max_position`, `min_position`, `moves_since_end`, `reference_run` (een referentierit loopt), `slat_step` (jaloezie: `pending`, `done` of `none`), `language`, `decision` (wat elke regel voorstelde, zie [Hoe het werkt](how-it-works.md#rules-and-priorities)) |
| sensor *Volgende actie* | tijdstip van de volgende faseverandering; attributen `phase`, `position`, `following` (de twee erna), `overrides`, en met een lichtsensor `light_gate` (`off`, `waiting`, `passed`, `fallback`), `light_level` en `light_released` (de [daglichtgrens](configuration.md#daylight-gate)) |
| sensor *Fase* | nacht, spleetstand, dag of schemer |
| sensor *Stand* | dicht, spleetstand (spleten open, onderlat op de dorpel), deels open, open; attributen `opening`, `module_position` |
| sensor *Kalibratie* (diagnostisch) | gekalibreerd of niet gekalibreerd; de punten, het model en de nauwkeurigheid per richting |
| binary_sensor *Zon op het raam* | de zon staat voor het raam en wordt niet geblokkeerd (alleen geometrie); attributen `phase` en `glare_phase` (de toestand van hitte- en verblindingsbescherming: `open`, `pending`, `shading` of `leaving`), `window_azimuth`, `window_tilt`, `incidence`, `shading_from_depth` (met de kamervelden), `horizon` (de laagste zonshoogte in de huidige richting van de zon, met een horizon); met een gevel-lichtsensor ook `sunny`, `sun_factor`, `lux`, `source` |
| binary_sensor *Handmatige pauze* | de automaat is gepauzeerd na een handbediening; attributen `since`, `until`, `source` |

Het besluitoverzicht (decision trace) bevat een regel *contacts* zolang een geopend of gekanteld contact een buitensluit- of ventilatiestand afdwingt, en zolang deze na het sluiten één minuut wordt vastgehouden.

**Instellingen en entiteiten.** *Maximale stand*, *Minimale stand*, *Hitteweringsstand*, *Verblindingsstand*, *Verblinding vanaf* en de schakelaars *Hittewering* en *Verblinding* beginnen met de waarde uit *Instellingen* van het rolluik (*Automatisch* begint aan). Nadat je de entiteit hebt gewijzigd, blijft die waarde behouden; het veld later aanpassen in *Instellingen* overschrijft deze niet. Voorbeeld: *Maximale stand* staat op 100 % in *Instellingen*; je stelt het getal in op 80 %; een latere wijziging in *Instellingen* naar 90 % laat het getal op 80 % staan. Stel het in op de entiteit.
