<!-- source: 913369877a87 -->
# Funktionsweise {#how-it-works}

Jede Minute und immer dann, wenn sich eine Eingabe ändert, bestimmt die Integration für jeden Rollladen, wo er stehen soll,
und bewegt ihn nur, wenn sich diese Position ändert.

## Regeln und Prioritäten {#rules-and-priorities}

Jede Regel kann eine Position vorschlagen. Der erste Vorschlag nach Priorität gewinnt; *Obergrenzen* (*Caps*) können ihn verringern; ein *endgültiger* (*final*)
Vorschlag wird durch niedrigere Regeln nicht mehr geändert.

| Priorität | Regel | Vorschlag |
|---|---|---|
| 10 | Sturm | ganz offen oder ganz geschlossen (endgültig) |
| 11 | Frost | nicht bewegen (endgültig) |
| 12 | Sperre | halten, ganz offen oder ganz geschlossen, wie durch eine Automation eingestellt (endgültig) |
| 15 | Temperaturgrenzen | geschlossen über *Schließen über* oder unter *Schließen unter* (endgültig) |
| 20 | manuelle Pause | lässt den Rollladen dort stehen, wo er hingestellt wurde (endgültig) |
| 30 | Ausschlafen | geschlossen während der Spalt- und Tagesphase |
| 40 | Hitzeschutz | höchstens die Hitzeschutzposition (Obergrenze / Cap) |
| 41 | Blendschutz | höchstens die Blendschutzposition (Obergrenze / Cap) |
| 50 | Winter | bei starker Kälte ganztägig geschlossen; in der Dämmerung einen geschlossenen Rollladen nie anheben (Obergrenze / Cap) |
| 60 | Zeitplan | die Position der aktuellen Phase |

Ist der Schalter *Automatische Steuerung (alle Rollläden)* ausgeschaltet, wird keine einzige Regel abgefragt (auch Sturm nicht): Der
*Grund* lautet *Automatische Steuerung pausiert*, und nichts bewegt sich von selbst.

Danach begrenzt die **maximale Position** jedes automatische Ziel (außer vollständiges Schließen). Der Sensor
*Grund* gibt an, welche Regel entschieden hat; sein Attribut `decision` führt in der Reihenfolge der Priorität auf, was **jede** Regel gemeldet hat:
die vorgeschlagene Position (`target`, `cap` oder `final`), ob diese entschieden hat (`applied`), oder warum sie
nichts vorgeschlagen hat (`why` mit `values`), zum Beispiel:

```yaml
- {rule: heat, priority: 40, result: none, why: too_cold, values: {outdoor: 9.5, limit: 22}}
- {rule: glare, priority: 41, result: cap, position: 40, applied: true, why: bright,
   values: {factor: 100, limit: 55}}
```

Codes: `off`, `night`, `below_horizon`, `above_overhang`, `not_facing` (die Sonne steht nicht vor dem
Fenster), `not_sunny`, `too_cold`, `waiting` / `leaving` (Sekunden bis zum Ablauf der Verzögerung), `bright` /
`not_bright` (Sonnenfaktor im Vergleich zu *Blendschutz ab*), `not_day`, `phase`, `calm`, `no_frost`, `within_limits`,
`no_pause`, `not_cold`, `locked` / `unlocked` (die Sperr-Regel) und für die Tür-Untergrenzen (aufgeführt als
`contacts`, vor allen Regeln) `opened`, `opened_hold`, `tilted`, `tilted_hold` und `contacts_closed`. Die Karte zeigt die Liste unter **Warum?**. Das Attribut wird nicht im Verlauf
aufgezeichnet (es ändert sich bei jeder Auswertung).

![Eine Rollladenkarte mit geöffneter Entscheidungsliste: Hitzeschutz begrenzt die 100 % des Tages auf 30 %](images/card-why.png)

**Bewegung nur bei Änderungen.** Das Ziel des Zeitplans wird gesendet, wenn eine Phase beginnt, wenn sich eine Einstellung ändert oder wenn
eine höherrangige Regel endet. Ein Rollladen, der mitten in einer Phase verstellt wurde, bleibt bis zur nächsten Phase dort stehen.

### Welche Regel gewinnt (Beispiele) {#which-rule-wins-examples}

Die Regeln werden von oben nach unten abgefragt; die erste mit einem Ziel entscheidet, Obergrenzen (Caps) verringern dieses nur. `cover.living_room`
hat *Maximale Position* 100 %, *Hitzeschutzposition* 30 %, *Blendschutzposition* 40 %. Um 22:00 Uhr abends ist Nacht
(Ziel 0 %), die Tagesphase möchte 100 %.

| Situation | Vorschläge | Ergebnis | *Grund* |
|---|---|---|---|
| Tag, sonnig und 30 °C, Sonne am Fenster | Hitzeschutz: Cap 30 %, Zeitplan: 100 % | 30 % | Hitzeschutz |
| Ebenso und helle Sonne (Blendschutz 40 %) | Hitzeschutz Cap 30 %, Blendschutz Cap 40 % | 30 %: das niedrigste Cap | Hitzeschutz |
| Ebenso und Sturm (Modus *Nächstes Ende*) | Sturm (endgültig): die anderen wollen 30 %, unter 50 → geschlossenes Ende | 0 % | Sturm |
| Sturm und die anderen wollen 100 % (keine Sonne) | Sturm: 100 ist mindestens 50 → offenes Ende | 100 % | Sturm |
| Du drückst um 10:00 Uhr den Wandschalter mitten in einer Hitzeschutzphase | manuelle Pause (endgültig) | bleibt dort stehen, wo du ihn hingestellt hast, bis zur nächsten Phase | Manuell |
| 10:00 Uhr, Sperre *Öffnen erzwingen* per Automation gesetzt, sonnig und heiß | Sperre (endgültig) | 100 % | Gesperrt |
| Dieselbe Sperre und Frost | Frost (endgültig, kommt zuerst) | nicht bewegt | Frost |
| Schließen unter 5 °C, draußen 3 °C, du öffnest den Rollladen von Hand | Temperaturgrenzen (15) vor manuell (20) | innerhalb von Sekunden wieder geschlossen | Temperaturgrenzen |
| Tag, keine Sonne, 15 °C, Ausschlafen aktiv | Ausschlafen 0 % | 0 % bis zur Ausschlafzeit | Ausschlafen |
| Tag, Hitzeschutz-Cap 30 %, *Maximale Position* 80 % | Hitzeschutz-Cap 30 %; das Maximum begrenzt nur nach oben | 30 % | Hitzeschutz |
| Nacht, *Minimale Position* 25 % | Zeitplan 0 % | 25 %, nachdem zuerst ganz geschlossen wurde | Zeitplan |
| *Schließen über* erreicht, *Hitze: geschlossen bedeutet* = *Spalt* | Temperaturgrenze (endgültig), Spalt | der Spalt | Hitzegrenze |
| Tag möchte 100 %, *Maximale Position* 80 % | Zeitplan 100 % | 80 % | Zeitplan |
| Tür offen, *Aussperrschutz-Position* 100 %, Hitzeschutz-Cap 30 % | Untergrenze nach den Regeln | 100 % | Aussperrschutz |
| Fenster gekippt, *Lüftungsposition* 50 %, Hitzeschutz-Cap 30 % | Untergrenze nach den Regeln hebt 30 → 50 an | 50 % | Lüftung |

Eine Untergrenze durch einen Kontakt **hebt nur an**: Steht der Rollladen auf 30 % und die Lüftungsposition liegt bei 20 %, bewegt sich
nichts. Eine Obergrenze (Cap) verringert nur: Ein Rollladen, der bereits auf 20 % steht, wird durch den Hitzeschutz nicht auf 30 % angehoben.

```mermaid
flowchart LR
  I["Eingaben: Zeit, Sonne, PV oder Lux, Temperaturen, Wind"] --> R["Regeln nach Priorität"]
  R --> L["minimale und maximale Position"]
  L --> C["Kalibrierung: tatsächliche → Modulposition"]
  C --> M["cover.set_cover_position, nur wenn sich das Ziel ändert;<br/>ganz offen/geschlossen über cover.open_cover / close_cover"]
```

## Der Tag eines Rollladens {#the-day-of-a-shutter}

```mermaid
stateDiagram-v2
    [*] --> Nacht
    Nacht --> Spalt: Spaltzeit (Werktag oder Wochenende)
    Spalt --> Tag: Öffnungszeit
    Nacht --> Tag: Öffnungszeit (keine Spaltphase)
    Tag --> Dämmerung: Sonnenuntergang + Dämmerungsminuten
    Dämmerung --> Nacht: Sonnenuntergang + Schließminuten, innerhalb nicht vor / nicht nach
    Tag --> Nacht: (keine Dämmerungsphase)
```

Wochenendtage und Feiertage verwenden die Wochenendzeiten. Mit *Nicht vor Sonnenaufgang* wartet der Morgen auf die Sonne.
Sonnenaufgang und Sonnenuntergang werden anhand deines Home-Assistant-Standorts berechnet.

### Tageslicht {#daylight-gate}

Mit der [Helligkeitsgrenze](configuration.md#daylight-gate) warten die Übergänge am Morgen, in der Dämmerung und zur Nacht auf das
Lichtniveau eines Außensensors. Die geplante Zeit ist der früheste Zeitpunkt; die Änderung erfolgt, wenn das Niveau
über die Haltedauer anhielt, und spätestens zu *Öffnen nicht nach* oder *Schließen nicht nach*.

```mermaid
stateDiagram-v2
    [*] --> Warten: geplante Zeit erreicht
    Warten --> Freigegeben: Niveau hielt die Haltedauer an
    Warten --> Fallback: späteste Zeit erreicht
    Freigegeben --> [*]: nächster Tag
    Fallback --> [*]: nächster Tag
```

Einmal freigegeben bleibt eine Änderung für diesen Tag freigegeben: Das Lichtniveau wird nicht mehr berücksichtigt. Ohne Lichtsensor,
bei einem unlesbaren Sensor zum spätesten Zeitpunkt oder bei deaktivierter Helligkeitsgrenze läuft der Zeitplan wie gewohnt.

### Nachtposition und Referenzfahrt {#night-position-and-reference-run}

Die Nachtphase fährt auf die *Nachtposition* (0 % = geschlossen), mit *Nacht-Spalt* in die Spaltstellung oder auf
die *Minimale Position*, wenn diese höher ist. Über 0 % schließt der Rollladen zuerst ganz (*zuerst ganz zu*),
damit das Modul seine Positionsschätzung jede Nacht korrigiert.

Ein Modul fährt Zwischenpositionen nach seiner eigenen Laufzeitschätzung und korrigiert sie nur an einem
Endpunkt. Die Integration zählt die Positionsbefehle seit dem letzten Endpunkt (auch von Hand oder über die Tasten
des Moduls). Nach *Referenzfahrt nach* Fahrten (Standard 4) geht die nächste automatische Fahrt zuerst zu einem
Endpunkt und dann an ihre Position. Gewählt wird der Endpunkt mit dem kürzesten Weg; der offene entfällt bei einer
*Maximalen Position* unter 100 % (etwas könnte den Rollladen blockieren), der geschlossene, solange ein Tür- oder
Kippkontakt ihn oben hält. Nicht bei Frost, einer manuellen Pause, einer Sperre `hold` oder während der
Kalibrierung; ein Sturm fährt ohnehin zu einem Endpunkt. Der Sensor *Grund* zeigt `reference_run`, solange eine
Referenzfahrt läuft. Siehe [Rollläden, die nie einen Endpunkt erreichen](calibration.md#shutters-that-never-reach-an-end).

## Sonne am Fenster {#sun-on-the-window}

Die Integration berechnet den Sonnenstand (NOAA-Algorithmus, ca. 0,1°) und den Einfallswinkel `i`
zwischen der Sonne und der nach außen gerichteten Fensternormale:

```
cos i = sin α · cos β + cos α · sin β · cos(γ − A)
```

mit Sonnenhöhe `α`, Sonnenazimut `γ`, Fensterrichtung `A` und Fensterneigung `β`. Die Sonne steht **am
Fenster**, wenn sie über dem Horizont steht, zwischen dem niedrigsten und höchsten Sonnenstand des Rollladens liegt und
`i` kleiner als der größte Einfallswinkel (85°) ist.

**Horizont.** Gebäude und Bäume verdecken eine tief stehende Sonne in unterschiedlichen Höhen in verschiedenen Richtungen. Drücke die
Taste *Sonne hat das Fenster verlassen* (auf dem Gerät des Rollladens oder auf der Karte, während Hitze- oder Blendschutz den Rollladen gesenkt hat) in
dem Moment, in dem die Sonne hinter einem Hindernis verschwindet: Die aktuelle Richtung und Höhe der Sonne werden zu einem Punkt
des Horizonts dieses Fensters, und die Sonne gilt sofort als nicht mehr am Fenster. Ein Punkt innerhalb von 3° Richtung ersetzt einen älteren
Punkt. Zwischen den Punkten wird der Horizont interpoliert; die äußersten Punkte gelten bis zu 15° weiter; andernfalls gilt nur
*Niedrigster Sonnenstand*. Der höhere der beiden Werte zählt. Einsehen und Bearbeiten lassen sich die Punkte unter
*Neu konfigurieren → Horizont*.

## Scheint die Sonne? {#is-it-sunny}

Der Basis-Controller verwendet **eine** Sonnenquelle: PV-Leistung oder Lichtsensoren (Lux), nie beides.

Beide sind ein direktes Maß für Sonnenschein, aber ihr Wert bei klarem Himmel hängt von den Modulen oder vom Standort des
Sensors ab. Die Integration **lernt** dies: Der Himmel ist in Zellen von Sonnenständen (10° × 5°) unterteilt, und für
jede Zelle wird der hohe Tageswert (95. Perzentil) der letzten 30 Tage gespeichert. Der **Sonnenfaktor** ist der
aktuelle Wert als Anteil dieser Referenz. Sonnig ab 60 %, nicht mehr sonnig unter 45 %.

Bis eine Zelle eine Historie von 7 Tagen hat:

| Sonnenquelle | Dann |
|---|---|
| PV-Leistung | eine grobe Kurve bei klarem Himmel anhand der PV-Spitzenleistung, falls angegeben |
| Lichtsensoren | sonnig ab einem festen Grenzwert (30 000 lx), nicht sonnig unter 80 % davon |

Die grobe PV-Kurve nutzt den Einfallswinkel der Sonne auf die Module (*Modulneigung* und *Modulausrichtung*), sodass eine
tief stehende Wintersonne auf geneigten Modulen erwartungsgemäß viel mehr Ertrag bringt als auf flachen Modulen. Sie modelliert nur direktes
Sonnenlicht; bei tief stehender Sonne besteht der Großteil der PV-Leistung aus diffusem Licht, sodass die Kurve niemals unter ihren Wert für flache
Module mit der Sonne bei **10°** fällt. Solange die Referenz noch frisch ist, spielt der Zustand der Wetter-Entität mit: Unter
10° Sonnenhöhe entscheidet er (`sunny` oder `partlycloudy`: sonnig), und ab 10° verhindert ein Himmel, der nicht sonnig ist (`cloudy`, `rainy`,
`fog`, …), dass helle Sonne angenommen wird. Der Faktor wird weiterhin angezeigt; `source` lautet dann `pv_peak_weather`. Ein grauer Tag
zählt dadurch nicht als helle Sonne. Die Attribute `learned_days` und `learned_days_needed` des Sonnenfaktors
zeigen an, wie weit die aktuelle Zelle gelernt ist.

Ohne Werte (oder ohne Sonnenquelle) wird der Zustand der Wetter-Entität verwendet, andernfalls nur die Geometrie.

### Lernen (die ersten Wochen) {#learning-the-first-weeks}

Die Integration **lernt selbstständig** anhand deiner Installation: Sie weiß im Voraus nicht, wie viel PV-Leistung oder Licht
deine Sensoren bei klarem Himmel liefern. Das lernt sie aus den gemessenen Werten, aufgeteilt nach Zellen des Himmels.

- Einer Zelle wird nach **7 Tagen** mit Daten vertraut. Eine Zelle erhält nur Daten, solange die Sonne darin steht; daher sind die Zellen
  um die Mittagszeit zuerst gelernt, die Zellen für den frühen Morgen und späten Abend später, und die Sonnenstände einer
  anderen Jahreszeit erst in dieser Jahreszeit: Das Lernen läuft über das gesamte Jahr fort.
- Jede Zelle speichert die **letzten 30 Tage**, sodass die Referenz den Jahreszeiten folgt sowie verschmutzten oder gereinigten Modulen, einem Baum,
  der gewachsen ist oder gefällt wurde, oder zusätzlichen Modulen.
- Bis eine Zelle gelernt ist, verwendet die Integration die grobe Kurve aus der *PV-Spitzenleistung* (oder den festen Lux-Grenzwert)
  und ab 10° Sonnenhöhe den Zustand der Wetter-Entität (siehe oben). Der Sensor *Sonnenfaktor* zeigt an, welche: Das Attribut
  `source` ist während des Lernens `pv_peak` oder `pv_peak_weather` (Lichtsensoren: `lux_limit`), danach `learned` (Lichtsensoren:
  `lux_learned`); `learned_days` und `learned_days_needed` geben an, wie weit die aktuelle Zelle ist.
- Der gleitende 24-Stunden-Mittelwert der Außentemperatur für den Wintermodus beginnt bei der Installation: Am ersten Tag umfasst er die
  Stunden seitdem.

Was während des Lernens zu tun ist:

- Gib die *PV-Spitzenleistung* der Module an (siehe [Einstellungen](configuration.md#sources)), die *Modulneigung*
  und die *Modulausrichtung* sowie eine Wetter-Entität: Je genauer die grobe Kurve ist, desto besser funktionieren die ersten Wochen.
- Passe *Sonnig ab* oder *Blendschutz ab* nicht aufgrund der Beobachtungen der ersten Woche an: Prüfe dies erst wieder, sobald `source` für
  die relevanten Tageszeiten auf `learned` steht.
- Bei einem Update oder Neustart geht nichts verloren: Die gelernten Werte werden dauerhaft gespeichert. Das Entfernen des Basis-Controllers
  startet den Lernprozess neu.

Beispiel: Am 1. März installiert, `cover.living_room` zeigt nach Süden. Die Zellen um die Mittagszeit haben um den
8. März ihre 7 Tage erreicht. Eine Morgenzelle, durch die die Sonne an klaren Tagen eine halbe Stunde pro Tag wandert, hat bis dahin ebenfalls 7 Tage an Daten.
Die Integration zählt Tage mit Daten, nicht sonnige Tage: Graue Tage senken die Referenz kaum, da
es sich um den hohen Wert (95. Perzentil) der Tage handelt. Eine Zelle, die in einer Woche ohne klaren Himmel gelernt wurde, beginnt zu
niedrig und korrigiert sich an den nächsten klaren Tagen. Die Sonne steht im Frühjahr jede Woche höher; im Mai steht die
Mittagssonne daher in Zellen, in denen sie im März nie stand: Diese werden im Mai gelernt.

**Lichtsensoren:** Der höchste Sensor des Basis-Controllers zählt. Ein Rollladen kann einen eigenen
**Fassaden-Lichtsensor** haben; dieser Sensor entscheidet dann für diesen Rollladen mit einer eigenen gelernten Referenz. Viele
Bewegungsmelder messen nur bis zu einigen Tausend Lux und können Sonne nicht von heller Bewölkung unterscheiden: Die Quellenseite
zeigt für jeden Sensor den Höchstwert der letzten 30 Tage an.

### Sonnenfaktor und Blendschutzgrenze: Beispiele {#sun-factor-and-glare-threshold-examples}

**Gelernte Referenz (PV).** `sensor.pv_power` erreichte 4 000 W an den klarsten Tagen um diesen Sonnenstand
(die Referenz). Dann gilt:

| `sensor.pv_power` | Sonnenfaktor | Sonnig? |
|---|---|---|
| 1 600 W | 40 % | nein |
| 2 400 W | 60 % | ja, ab hier |
| 2 000 W | 50 % | weiterhin ja (der sonnige Zustand bleibt bis 45 % erhalten) |
| 1 700 W | 42 % | nein, unter 45 % (1 800 W) |
| 2 800 W | 70 % | ja; mit *Blendschutz ab* 70 % beginnt der Blendschutz |
| 2 200 W | 55 % | weiterhin Blendschutz (hält bis 15 Punkte unter *Blendschutz ab* an) |
| 2 000 W | 50 % | Blendschutz endet |

**Frische Referenz, PV-Spitzenleistung.** Bei 5 kWp, Modulen mit 35° Neigung nach Süden und der Sonne bei 55° Höhe genau im
Süden steht die Sonne senkrecht auf den Modulen: Die grobe Kurve erwartet 0,8 × 5 000 W = 4 000 W. Sonnig ab
2 400 W. Ein grauer Himmel der Wetter-Entität blockiert dies ab 10° Sonnenhöhe weiterhin.

**Frische Referenz, Lichtsensor.** Die feste Grenze von 30 000 lx entspricht einer Referenz von 50 000 lx. 35 000 lx sind
70 %, erreichen also gerade *Blendschutz ab* 70 %; sonnig ab 30 000 lx, nicht sonnig unter 24 000 lx.

Erhöhe *Blendschutz ab* (80 %), wenn der Rollladen bei Licht schließt, das dich nicht stört; verringere den Wert (50 %), um früher
zu reagieren.

## Hitzeschutz {#heat-protection}

Wenn die Sonne am Fenster steht, es sonnig ist und es warm ist (Außen- oder Raumtemperatur erreicht oder überschreitet den
Grenzwert), fährt der Rollladen nach 5 Minuten auf seine Hitzeschutzposition herunter. Er fährt 20 Minuten, nachdem
eine dieser Bedingungen entfällt, wieder nach oben oder sofort, sobald die Sonne am Fenster vorbeigewandert ist. Vorbeiziehende Wolken lassen den Rollladen nicht
ständig auf- und abfahren.

Der Hitzeschutz startet auch dann, wenn weder eine Außen- noch eine Raumtemperatur verfügbar ist (es zählt dann als warm).
Nach einem Neustart fährt ein Rollladen, dessen Bedingungen bereits erfüllt sind, sofort auf die Hitzeschutzposition, ohne die 5 Minuten Wartezeit.
Manuelle Pause, Ausschlafen und Sperre bleiben bei einem Neustart erhalten.

**Heißer Tag.** Mit einer Wetter-Entität liest die Integration beim Start (sowie sobald die Wetter-Entität verfügbar ist)
und alle 30 Minuten das Tagesmaximum aus deren täglicher Wettervorhersage ab. Erreicht dieses den Wert *Heißer Tag ab (Vorhersage)* (28 °C; ein Rollladen kann einen eigenen Wert verwenden),
wartet der Hitzeschutz nicht mehr auf die Außen- oder Raumtemperatur: An einem solchen Tag fährt der Rollladen herunter, sobald die Sonne am Fenster steht und es sonnig ist,
nach denselben 5 Minuten, selbst an einem kühlen Morgen. Ein leeres Feld in
den Basiseinstellungen schaltet dies aus; ohne Wetter-Entität oder tägliche Vorhersage ändert sich nichts.

**Hitzeschutzposition nach Sonnenstand.** Sind *Fensterunterkante über dem Boden*, *Fensterhöhe* (oder
die aus der Kalibrierung) und *Sonne in den Raum* konfiguriert, senken Hitze- und Blendschutz den Rollladen nur so weit wie nötig ab,
um direktes Sonnenlicht innerhalb dieser Tiefe auf dem Boden zu halten. Bei einem vertikalen Fenster mit Sonnenhöhe `e` und dem horizontalen
Winkel `γ` der Sonne zur Fensternormale lautet der Profilwinkel `tan φ = tan e / cos γ`; Licht durch die Oberkante einer Öffnung `o`
über der Unterkante des Glases `s` reicht `(s + o) / tan φ` in den Raum, also:

```
o = depth · tan φ − s          position = 100 · o / window height
```

Die Position wird auf 10 % abgerundet, niemals tiefer als die feste *Hitzeschutzposition* / *Blendschutzposition*, und
ändert sich höchstens einmal alle 15 Minuten. Eine hoch stehende Sommersonne lässt so den Großteil des Fensters frei; eine tief stehende Sonne schließt
den Rollladen bis zur festen Position. Ein schräges Fenster behält die feste Position bei. *Sonne am Fenster* zeigt die berechnete
Position als `shading_from_depth` an.

## Blendschutz {#glare-protection}

Hitzeschutz benötigt Wärme; eine tief stehende Wintersonne kann jedoch auch an einem kalten Tag blenden. **Blendschutz** (Schalter pro
Rollladen, standardmäßig aus) senkt den Rollladen nach 5 Minuten auf seine **Blendschutzposition**, wenn:

- die Sonne an **diesem Fenster** steht (dieselben Werte für Fensterrichtung, Neigung, größten Einfallswinkel und Sonnenstände
  wie beim Hitzeschutz), sodass ein Nordfenster niemals auf eine Sonne im Süden reagiert;
- die Sonne **hell** ist: Der Sonnenfaktor (PV-Leistung oder Licht als Anteil des Werts bei klarem Himmel oder der eigene Faktor des
  Fassaden-Lichtsensors) liegt bei oder über *Blendschutz ab* (70 %). Ohne Sonnenfaktor entscheidet *Sonnig*;
- es sich um die **Tagesphase** des Zeitplans handelt (nicht Spalt, Dämmerung oder Nacht).

Die Temperatur wird nicht berücksichtigt und die Funktion ist auch im Winter aktiv. Einmal heruntergefahren, bleibt der Rollladen stehen, bis der Sonnenfaktor 15
Punkte unter *Blendschutz ab* sinkt; er fährt 20 Minuten nach Wegfall einer Bedingung wieder nach oben, und sofort, sobald die Sonne das
Fenster verlässt oder die Tagesphase endet. Ist gleichzeitig der Hitzeschutz aktiv, gewinnt die niedrigere Position.

## Manuelle Bedienung {#manual-operation}

Eine Positionsänderung, die nicht von der Integration gesendet wurde, gilt als **manuell**: ein Wandschalter, eine Fernbedienung, die App des Moduls oder
die eigenen Cover- und *Öffnung*-Entitäten der Integration. Mit einem Motorleistungssensor wird eine manuelle Bewegung innerhalb einer
Sekunde erkannt. Dies gilt auch, während die Integration den Rollladen selbst bewegt: Das Drücken des Schalters entgegen der
Richtung einer automatischen Fahrt oder das Stoppen auf halbem Weg (mit einem Leistungssensor) zählt als manuelle Bedienung, und die
Integration sendet ihre Position nicht erneut. Anschließend gilt:

| Nach einer manuellen Aktion | Auswirkung |
|---|---|
| Pause bis zur nächsten Phase (Standard) | die automatische Steuerung lässt den Rollladen bis zum nächsten Phasenwechsel in Ruhe |
| Für eine Weile pausieren | … für *Pause nach einer manuellen Aktion* (120 Min.) |
| Ignorieren | keine Pause |

Die automatische Steuerung **setzt fort**:
- wenn die Pause abläuft (der Rollladen fährt dann auf die gewünschte Position);
- mit der Taste *Automatische Steuerung fortsetzen* oder durch Einschalten des Schalters *Automatische Steuerung*: Der Rollladen fährt sofort;
- wenn du den Rollladen von Hand auf die Position fährst, die die Automatik ohnehin anfahren wollte.

Eine manuelle Aktion beendet auch das Ausschlafen. Sturm bleibt während einer Pause aktiv, ebenso wie die Temperaturgrenzen (sie haben
Vorrang vor der Pause).

**Beispiele** für `cover.living_room` mit der Standardeinstellung *Pause bis zur nächsten Phase*. Die Tagesphase beginnt um
07:00 Uhr, die Dämmerung um 20:00 Uhr:

| Uhrzeit | Was geschieht | Ergebnis |
|---|---|---|
| 09:00 | Du schließt den Rollladen am Wandschalter | pausiert; Hitzeschutz und Zeitplan lassen ihn in Ruhe |
| 15:00 | Immer noch pausiert, die Sonne steht am Fenster und es sind 30 °C | bleibt geschlossen; keine Fahrt durch Hitzeschutz |
| 20:00 | Dämmerungsphase beginnt | Pause beendet; der Rollladen fährt auf die Dämmerungsposition |

Mit *Für eine Weile pausieren* (120 Min.) gibt derselbe Schalter um 09:00 Uhr die Steuerung um 11:00 Uhr wieder frei: Der Rollladen fährt
dann auf die gewünschte Position. Mit *Ignorieren* gibt es überhaupt keine Pause: Die nächste Auswertung (innerhalb von Sekunden) sendet
die gewünschte Position erneut, sodass der Rollladen fast sofort zurückfährt. Nutze dies, wenn der Wandschalter nur kurzfristig
eingreifen soll, ohne die Automatik zu übersteuern.

Wenn um 09:00 Uhr die gewünschte Position 100 % beträgt und du den Rollladen von Hand auf 100 % öffnest, endet die Pause sofort
(du hast getan, was die Automatik vorgegeben hat).

## Sperren {#locks}

Eine Automation kann einen Rollladen mit der [Aktion](actions.md) `smart_shutter_control.set_lock` sperren, oder du kannst
die Auswahl *Sperre* des Rollladens einstellen. Die Sperre ist eine eigene Regel, und solange sie aktiv ist, entscheidet sie über
alles, was unter ihr steht. Die Modi:

| Modus | Der Rollladen |
|---|---|
| *Halten* | wird von der Integration nicht bewegt; er bleibt dort, wo er steht |
| *Öffnen erzwingen* | fährt ganz auf (100 %), auch über die *Maximale Position*: ein ausdrücklicher Befehl, wie eine manuelle Bedienung |
| *Schließen erzwingen* | fährt ganz zu (0 %) |
| *Keine* | ist nicht gesperrt |

**Reihenfolge.** Sturm kommt zuerst, dann Frost, dann die Sperre: Bei Sturm fährt der Rollladen auf die Sturmposition
und bei Frost wird er nicht bewegt, egal was die Sperre vorgibt; die Sperre gilt wieder, sobald Sturm oder Frost beendet sind. Temperaturgrenzen,
manuelle Pause, Ausschlafen, Hitze- und Blendschutz, Winter und der Zeitplan werden nicht angewendet, solange die
Sperre aktiv ist.

**Tür-Untergrenzen.** Die Untergrenzen für Aussperrschutz und Lüftung gelten nach den Regeln (siehe unten): Ein auf *Schließen erzwingen*
gesetzter Rollladen wird weiterhin auf seine Aussperrschutz- oder Lüftungsposition angehoben, solange die Tür offen oder das Fenster
gekippt ist, und schließt sich danach wieder. Der *Grund* lautet dann *Aussperrschutz* oder *Lüftung*.

**Wie eine Sperre endet.**

- Ihre Dauer ist abgelaufen (eine ohne Dauer eingestellte Sperre gilt, bis sie beendet wird).
- Die Aktion mit Modus *Keine* oder die Auswahl auf *Keine* gesetzt.
- Jede manuelle Aktion an diesem Rollladen (Wandschalter, Fernbedienung, App oder die eigene Cover- oder Öffnungs-Entität der Integration): Die Sperre endet und die gewohnte [manuelle Bedienung](#manual-operation) folgt.
- Die Taste *Automatische Steuerung fortsetzen*, die auch eine manuelle Pause beendet.

Wenn eine Sperre endet, fährt der Rollladen dorthin, was die Automatik vorgibt. Eine neue Sperre ersetzt die derzeit
aktive, einschließlich Modus und Endzeit. Ist der Schalter *Automatische Steuerung* des Rollladens aus oder *Automatische Steuerung
(alle Rollläden)* aus, bewegt sich nichts; die Sperre bleibt gespeichert und gilt wieder, sobald die Automatik wieder aktiv ist, sofern sie
nicht abgelaufen ist. Eine Sperre und ihre Endzeit bleiben bei einem Neustart erhalten. Solange der Kalibrierungsassistent läuft, wartet die Sperre.

Der Sensor *Grund* zeigt *Gesperrt*, und der Entscheidungs-Trace gibt an, welcher Modus aktiv ist.

**Beispiele.** `cover.living_room` hat einen täglichen Zeitplan und Hitzeschutz:

| Automation stellt ein | Um 14:00 Uhr, sonnig und 30 °C | Ergebnis |
|---|---|---|
| `hold`, 120 Minuten, um 13:00 Uhr | Hitzeschutz will 30 % | Der Rollladen bleibt bis 15:00 Uhr dort stehen, wo er ist; danach fährt er auf 30 % |
| `force_open`, keine Dauer | würde herunterfahren | 100 % bis die Sperre auf `none` gesetzt wird |
| `force_closed` für 60 Minuten (Film) | – | 0 % bis die Stunde um ist; danach was die Regeln vorgeben |
| `hold`, danach drückst du den Wandschalter | – | Die Sperre endet; die gewohnte manuelle Pause folgt |
| `hold`, während der Wind über der Grenze liegt | Sturm entscheidet | Der Rollladen fährt auf die Sturmposition; das Halten gilt nach dem Sturm wieder |

## Aussperrschutz und Lüftung {#lockout-and-ventilation}

Ein geöffneter Kontakt hebt den Rollladen sofort auf seine Aussperrschutz-Position an und hält ihn dort, solange die Tür oder
das Fenster geöffnet ist. Eine laufende manuelle Pause endet, eine manuelle Fahrt im geöffneten Zustand wird jedoch respektiert. Bei Sturm bedeutet
die Aussperrschutz-Untergrenze ganz offen, und dies darf auch die maximale Position überschreiten. Gleichzeitig geöffnet und gekippt nutzt die
Aussperrschutz-Untergrenze.

Ein gekippter Kontakt hält den Rollladen auf der Lüftungsposition bzw. auf der Spaltposition, wenn *Lüftungsposition*
leer ist. Lüftung dient dem Komfort: Die maximale Position und Sturm gelten weiterhin.

Während Frost bewegt sich nichts (der Rollladen könnte festgefroren sein), ebenso während der Kalibrierung, bei ausgeschaltetem Schalter *Automatische Steuerung*
des Rollladens oder wenn die gesamte Integration pausiert ist. Ein Kontakt, der nicht verfügbar ist (`unavailable`), behält seinen letzten Status.

Schließt sich ein Kontakt, bleibt die Untergrenze noch eine Minute lang aktiv, sodass ein kurzer Gang nach draußen oder drinnen den Rollladen nicht sofort in Bewegung setzt.
Nach dieser Wartezeit fährt der Rollladen auf die Position, die die Regeln vorgeben. Der *Grund* lautet *Aussperrschutz* oder
*Lüftung*, solange der Kontakt ihn anhebt oder hält.

**Beispiele.** `cover.living_room` hat *Aussperrschutz-Position* 100 %, *Lüftungsposition* 30 %, *Maximale Position* 80 %,
und der Zeitplan hat ihn für die Nacht geschlossen (0 %). `binary_sensor.terrace_door` ist der geöffnete Kontakt,
`binary_sensor.kitchen_window` der gekippte:

| Zeitpunkt | Ergebnis |
|---|---|
| 22:00 Terrassentür öffnet sich | Der Rollladen fährt auf 100 % (über das Maximum: Sicherheit zuerst) |
| 22:05 Tür schließt sich | Bleibt 60 s auf 100 %, fährt danach auf 0 % |
| 22:10 Die Tür ist geschlossen und das Fenster ist gekippt (der eigene Rollladen des Küchenfensters funktioniert genauso) | Der Rollladen fährt auf 30 % und hält dort an |
| 22:15 Sowohl geöffnet als auch gekippt | 100 %: Geöffnet gewinnt |
| Bei Sturm mit geöffneter Terrassentür | 100 %: Die Aussperrschutz-Untergrenze bedeutet ganz offen |
| Frost, Tür geöffnet | Nicht bewegt: Der Rollladen könnte festgefroren sein |
| *Lüftungsposition* leer | Der Rollladen fährt auf den Spalt, die kleinste Öffnung über geschlossen |

## Kam die Fahrt an? {#did-the-move-arrive}

Nach jeder gesendeten Position (automatisch oder über die eigenen Entitäten) prüft die Integration, ob der
Rollladen dort angekommen ist: mit einem Motorleistungssensor, sobald der Motor gestoppt hat (frühestens nach 10 s, damit auch
ein Befehl bemerkt wird, der den Motor gar nicht erst gestartet hat), ohne Sensor nach 1,5 × der Laufzeit + 30 s
(180 s, wenn die Laufzeit nicht bekannt ist). Sie fragt das Modul nach seiner Position und akzeptiert ±2 %. Steht der
Rollladen nicht dort, wird derselbe Befehl **noch einmal** gesendet. Kommt auch dieser nicht an, schaltet der Binärsensor
*Blockiert* ein und eine Reparaturmeldung erscheint unter *Einstellungen → Reparaturen*; beide verschwinden bei der nächsten Fahrt,
die ankommt. Eine manuelle Bewegung dazwischen (Wandschalter, Fernbedienung) bricht die Prüfung ab. Auch **Stopp** auf der eigenen Cover-Entität der Integration bricht sie ab: Eine gestoppte Fahrt wird nicht erneut gesendet. Die automatische Steuerung läuft ganz normal
weiter: Blockiert zu sein verhindert die nächste Entscheidung nicht.

## Sturm {#storm}

Es herrscht Sturm, solange die Windgeschwindigkeit oder die Windböen an oder über ihrem Grenzwert liegen, bis 15 Minuten nach dem letzten Wert
darüber. Während eines Sturms steht ein Rollladen mit automatischer Steuerung **nur ganz offen oder ganz geschlossen**, niemals
dazwischen (halb geöffnete Lamellen bieten Angriffsfläche für den Wind):

- *Nächstes Ende* (Standard): das Ende, das dem am nächsten liegt, was die anderen Regeln aktuell vorgeben. Ein Rollladen, der tagsüber offen
  gesperrt ist, schließt, sobald der Abend beginnt.
- *Ganz offen* oder *Ganz geschlossen*: immer dieses Endziel.
- Ein Rollladen, dessen maximale Position unter 100 % liegt, schließt.

Eine manuelle Fahrt auf eine Zwischenposition wird innerhalb weniger Sekunden wieder auf ein Ende zurückgesetzt; das Ziehen auf der Karte
rastet direkt an einem Ende ein.

Eine Jalousie ignoriert *Sturmposition* und die maximale Position: Bei Sturm fährt sie immer ganz hoch.

| Situation | Rollladen | Jalousie |
|---|---|---|
| Sturm, *Nächstes Ende*, Maximum 100 % | nächstes Ende | 100 % |
| Sturm, Maximum 80 % | 0 % | 100 % |
| Sturm, *Ganz geschlossen* | 0 % | 100 % |

### Längere Ruhe im Dunkeln {#longer-calm-in-the-dark}

Ein Rollladen oder eine Jalousie, die nachts wieder herunterfährt, ist laut. Deshalb kann die Freigabe strenger
sein, solange die Sonne unter dem Horizont steht. Die Grenzen für das Dunkle lösen nie einen Sturm aus, sie
halten nur einen laufenden Sturm aufrecht. Ein Beispiel mit *Sturm: Windgeschwindigkeit ab* 22 km/h,
*Sturm endet nach* 10 min, *Im Dunkeln: Sturm endet nach* 70 min und *Im Dunkeln: ruhig unter (Wind)* 14 km/h:

| Zeit | Wind | Ergebnis |
|---|---|---|
| 23:00 | 25 km/h | Sturm, ganz hoch |
| 23:10 | 18 km/h | unter der Sturmgrenze, aber nicht ruhig: die Wartezeit beginnt neu |
| 23:30 | 8 km/h | ruhig, die letzte Unruhe war um 23:10 |
| 00:20 | 8 km/h | 70 Minuten nach 23:10: der Sturm ist vorbei, die Nachtposition gilt wieder |

Tagsüber würden dieselben 18 km/h nichts verzögern: Der Sturm endet 10 Minuten nach dem letzten Wert ab
22 km/h. Das Attribut `until` des Sturmsensors zeigt das erwartete Ende.

## Jalousien: die Lamellen {#venetian-blinds-the-slats}

(Experimentell.) Jede Situation hat ihre eigene Lamellenöffnung: nach dem Sonnenschutz, ein dunkler Morgen (die
Helligkeitsgrenze wartet), der Tag, die Dämmerung und die Nacht (siehe
[Jalousien](configuration.md#venetian-blinds)). Steht die Jalousie dort, wo sie stehen soll, und verlangt die
Situation eine andere Öffnung als die der Lamellen, stellt die Steuerung sie ein: mit der Lamellenposition oder
mit einer kurzen Fahrt nach oben. Sturm, Frost, eine Sperre, die Fensterkontakte und eine manuelle Pause lösen
keinen Lamellenschritt aus. Nach einer kurzen Fahrt steht die Jalousie einige Prozent höher als ihr Ziel; die
Steuerung merkt sich das und fährt sie nicht erneut nach unten, was die Lamellen schließen würde. Meldungen
während dieser Fahrt gelten nicht als manuelle Bedienung; eine Fahrt nach unten während des Schritts schon.

## Frost {#frost}

Bei oder unter der Frostgrenze bewegen sich die Rollläden nicht automatisch: Sie könnten am Fensterrahmen festgefroren sein. Frost
endet 60 Minuten, nachdem die Temperatur wieder über den Grenzwert gestiegen ist. Sturm bleibt bei Frost weiterhin aktiv.

## Winter {#winter}

Der Wintermodus ist aktiv, solange die zeitgewichtete mittlere Außentemperatur der letzten 24 Stunden unter 12 °C liegt (oder
wenn die Auswahl *Wintermodus* auf *An* steht). Im Winter:

- bleibt ein Rollladen bei oder unter −5 °C zur Wärmedämmung **den ganzen Tag geschlossen** (eine manuelle Aktion übersteuert dies);
- fährt ein geöffneter Rollladen am Abend auf die Dämmerungsposition und schließt danach wie gewohnt, aber ein Rollladen, der bereits geschlossen ist,
  **bleibt geschlossen**;
- öffnet der Zeitplan den Rollladen tagsüber bei Sonne am Fenster für kostenlose Solarwärme (Hitzeschutz ist
  in der Kälte nicht aktiv).

## Abwesend und Urlaub {#away-and-holiday}

Das Zuhause gilt als **abwesend**, wenn die Anwesenheits-Entität (eine Zone, Person, ein Device-Tracker, eine Gruppe oder ein Binärsensor,
eingestellt unter *Abwesend und Urlaub*) über die Dauer von *Abwesend nach* (15 Minuten) ununterbrochen gemeldet hat, dass niemand zu Hause ist, oder
wenn der Schalter *Urlaub* eingeschaltet ist. Das Nachhausekommen zählt sofort. Ein Zustand `unknown` oder `unavailable` gilt als
zu Hause, sodass sich nichts ändert, wenn ein Sensor ausfällt. Nach einem Neustart, wenn niemand zu Hause ist, gilt das Zuhause nach
Ablauf von *Abwesend nach* ab dem Start wieder als abwesend. Ohne Anwesenheits-Entität ist das Zuhause niemals abwesend, es sei denn, es ist Urlaub.
Der Binärsensor *Abwesend* zeigt dies an.

Bei Abwesenheit:

- Beginnt der **Hitzeschutz** bei niedrigeren Temperaturen: Beide Grenzwerte sind um *Abwesend: Hitzeschutz niedriger um* (3 °C)
  niedriger, für jeden Rollladen, auch für solche mit eigenen Grenzwerten. Die Hitzeschutzposition, die Sonne, die Prüfung auf sonnig und
  der Grenzwert für die Vorhersage heißer Tage bleiben unverändert. Beispiel: Mit den Standardwerten schützt ein Rollladen vor Hitze bei einer Außentemperatur
  von 22 °C oder einer Raumtemperatur von 24 °C; bei Abwesenheit greift der Hitzeschutz bereits bei **19 °C oder 21 °C**.
- Macht der **Blendschutz** nichts. Ein wegen Blendung heruntergefahrener Rollladen fährt über die gewohnte Öffnungsverzögerung wieder hoch.
- Bleibt alles andere (Zeitplan, Winter, Sturm, Frost, Sperren, manuelle Bedienung, Türen und Fenster) unverändert. Bei
  kühlem Wetter erfolgt keine zusätzliche Beschattung: Der solare Wärmegewinn im Winter bleibt erhalten.

Wenn jemand nach Hause kommt, gelten bei der nächsten Auswertung wieder die gewohnten Grenzwerte. Der Hitzeschutz endet dann über
seine gewohnte Öffnungsverzögerung, sodass ein Rollladen nicht sofort hochfährt, sobald die Tür geöffnet wird.

### Urlaub: ein bewohntes Zuhause {#holiday-a-lived-in-house}

Im Urlaub verschiebt sich jede Zeit des Zeitplans ein wenig, damit die Rollläden nicht jeden Tag zur exakt gleichen
Minute öffnen und schließen. Der Morgen (Spalt und Öffnen) verschiebt sich um eine zufällige Minutenzahl, der Abend (Dämmerung und
Schließen) um eine andere, jeweils zwischen −*Urlaub: Zeitverschiebung bis zu* und +*Urlaub: Zeitverschiebung bis zu* (standardmäßig
30 Minuten). Die Reihenfolge Spalt → Öffnen und Dämmerung → Schließen bleibt erhalten.

- Die Verschiebungen unterscheiden sich pro Tag und pro Rollladen, jedoch nicht nach einem Neustart: Sie basieren auf einer Zufallszahl, die einmalig generiert
  und gespeichert wurde, dem Datum und dem Rollladen, sodass ein Neustart oder Neuladen dieselben Zeiten für denselben Tag ergibt.
- Die Verschiebung erfolgt **nach** den gewohnten Grenzen, sodass ein Rollladen im Urlaub bis zu 30 Minuten vor Sonnenaufgang
  öffnen oder bis zu 30 Minuten nach der spätesten Schließzeit schließen kann.
- Wochentags- und Wochenendzeiten folgen wie gewohnt dem Kalender. *Ausschlafen* bleibt unverändert.

Beispiel: Ein Rollladen, der um 07:30 Uhr öffnet, öffnet an einem Urlaubstag um 07:12 Uhr (Morgenverschiebung −18) und an einem
anderen um 07:51 Uhr (+21). Der Abend verschiebt sich unabhängig davon: Bei einer Schließung um 20:00 Uhr und einer Abendverschiebung von +21 schließt er
um 20:21 Uhr. Der Entscheidungs-Trace des Zeitplans zeigt die Verschiebungen von heute als `shift_morning` und `shift_evening`
(Minuten) an. Abwesend und Urlaub fügen keinen neuen Grund hinzu: Ein Rollladen im Hitzeschutz zeigt weiterhin *Sonne*.

Die Integration schaltet *Urlaub* niemals von selbst ein; erstelle dafür bei Bedarf eine Automation (einen Kalender, eine längere Abwesenheit).
