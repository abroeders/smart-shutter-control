<!-- source: 6a158f7affca -->
# Entitäten {#entities}

Die Namen folgen der Einstellung *Sprache* der Integration (oder der Systemsprache von Home Assistant).

## Basis-Controller {#base-controller}

![Geräteseite und Entitäten des Basis-Controllers](images/ha-device-base.png)

| Entität | Zeigt oder tut |
|---|---|
| Sensor *Sonnenfaktor* | PV-Leistung oder Beleuchtungsstärke als % ihres gelernten Werts bei klarem Himmel für diesen Sonnenstand; Attribute `source` (`learned`, `pv_peak`, `pv_peak_weather`, `lux_learned`, `lux_limit`, `weather`, `geometry`), `sun_source`, `weather`, `cloud_coverage` (% von der Wetter-Entität, für die Karte), `lux`, `sun_azimuth`, `sun_elevation`, `learned_days` (Tage mit Daten für den aktuellen Sonnenstand) und `learned_days_needed` (7: ab dann ist `source` gleich `learned`) |
| Sensor *Vorhergesagtes Maximum* | die heutige Höchsttemperatur aus der täglichen Vorhersage der Wetter-Entität; Attribut `date` |
| binary_sensor *Sonnig* | Sonnenfaktor über dem Schwellenwert (mit Hysterese) |
| binary_sensor *Heißer Tag* | die vorhergesagte Höchsttemperatur für heute erreicht die Basis-Hitzegrenze; Attribute `forecast_max`, `limit` |
| binary_sensor *Wochenende oder Feiertag* | heute gelten die Wochenendzeiten; Attribut `holiday` (sein Name) |
| binary_sensor *Sturm* | Sturm (siehe [Funktionsweise](how-it-works.md#storm)); Attribute `source` (Wind oder Böe), `value`, `since`, `until`, `wind`, `gust` (km/h) |
| binary_sensor *Frost* | Frost: keine automatischen Fahrten; Attribut `since` |
| binary_sensor *Winter* | Wintermodus aktiv; Attribute `mean_24h`, `mode` |
| binary_sensor *Abwesend* | an, solange das Haus als abwesend gilt: niemand für die Dauer von *Abwesend nach* zu Hause oder Urlaub; Attribut `since` (wann es abwesend wurde; leer bei anwesend). Keine Geräteklasse, da *Anwesenheit* das Gegenteil bedeuten würde |
| Schalter *Urlaub* | an: Urlaubsmodus. Das Haus gilt sofort als abwesend und die Zeiten des Zeitplans verschieben sich jeden Tag zufällig. Nur du oder eine Automation schalten ihn an; die Integration tut dies nie. Bleibt bei Neustarts erhalten |
| Auswahl *Wintermodus* | *Auto* (über den 24-Stunden-Mittelwert), *An*, *Aus* |
| Schalter *Ausschlafen (alle Rollläden)* | schaltet Ausschlafen für jeden Rollladen an oder aus |
| Schalter *Automatische Steuerung (alle Rollläden)* | aus: kein Rollladen fährt von selbst, **nicht einmal bei Sturm**; manuelle Bedienung funktioniert weiterhin. Wieder an: Jeder Rollladen fährt sofort auf seine Wunschposition. Die eigenen Schalter *Automatische Steuerung* der Rollläden behalten ihren Zustand |

## Jeder Rollladen {#each-shutter}

![Geräteseite und Entitäten eines Rollladens](images/ha-device.png)

| Entität | Zeigt oder tut |
|---|---|
| Cover *Rollladen* (bei einer Jalousie: *Jalousie*) | die reale (kalibrierte) Position; Öffnen, Schließen, Stoppen und Position einstellen wirken als manuelle Aktion. *Öffnet*/*Schließt*, während er fährt. Attribute `module_position`, `direction`, `calibrated`, `slit`, `physical_cover` (die Entitäts-ID des Covers, das er bewegt). Eine Jalousie hat die Geräteklasse *blind* und zeigt die Lamellenposition, wenn ihr Cover eine meldet |
| Nummer *Öffnung* | die reale Öffnung in %; Einstellen fährt den Rollladen dorthin (manuell, ignoriert die maximale Position) |
| Nummer *Maximale Position* | die automatische Steuerung öffnet den Rollladen nie weiter |
| Nummer *Minimale Position* | die automatische Steuerung schließt den Rollladen nie weiter |
| Nummer *Hitzeschutzposition* | Position während des Hitzeschutzes |
| Nummer *Blendschutzposition* | Position während des Blendschutzes |
| Nummer *Blendschutz ab* | Sonnenfaktor (%), ab dem die Sonne für den Blendschutz als hell gilt |
| Schalter *Automatische Steuerung* | aus: die Integration bewegt diesen Rollladen nicht; an: er fährt sofort auf die Wunschposition |
| Schalter *Hitzeschutz* | Hitzeschutz für diesen Rollladen |
| Schalter *Blendschutz* | Blendschutz für diesen Rollladen (standardmäßig aus) |
| Schalter *Ausschlafen* | bleibt in den kommenden Phasen Spalt und Tag geschlossen; endet bei einer manuellen Aktion oder um *Ausschlafen bis*. Wird er eingeschaltet, nachdem diese Zeit heute bereits vergangen ist, gilt er für morgen. Bleibt bei einem Neustart erhalten |
| binary_sensor *Blockiert* (Diagnose) | an, wenn eine Fahrt nicht angekommen ist, auch nicht nach einem zweiten Versuch; Attribute `target`, `position` (Modulpositionen). Eine Reparaturmeldung besagt dasselbe; beide verschwinden bei der nächsten Fahrt, die ankommt (siehe [Funktionsweise](how-it-works.md#did-the-move-arrive)) |
| Auswahl *Sperre* | *Keine*, *Halten*, *Öffnen erzwingen* oder *Schließen erzwingen*: zeigt die Sperre des Rollladens an und setzt eine Sperre ohne Endzeit; Attribut `until` (die Endzeit einer Sperre mit Dauer, sonst leer). Siehe [Sperren](how-it-works.md#locks) und die [Aktion](actions.md) |
| Taste *Automatische Steuerung fortsetzen* | beendet eine manuelle Pause sowie eine Sperre und fährt den Rollladen auf die Wunschposition |
| Taste *Sonne hat das Fenster verlassen* | erfasst den aktuellen Sonnenstand beim Verlassen des Fensters als Punkt seines [Horizonts](how-it-works.md#sun-on-the-window) |
| Sensor *Grund* | warum der Rollladen dort steht, wo er steht: Leerlauf, Automatische Steuerung aus, Automatische Steuerung pausiert (alle Rollläden), Manuell, Kalibrierung läuft, Sonne, Zeitplan, Ausschlafen, Sturm, Frost, Hitzegrenze, Kältegrenze, Winter, Blendung, Gesperrt, Aussperrschutz, Lüftung. Attribute `target_position`, `max_position`, `min_position`, `moves_since_end`, `reference_run` (eine Referenzfahrt läuft), `slat_step` (Jalousie: `pending`, `done` oder `none`), `language`, `decision` (was jede Regel besagte, siehe [Funktionsweise](how-it-works.md#rules-and-priorities)) |
| Sensor *Nächste Aktion* | Zeitpunkt des nächsten Phasenwechsels; Attribute `phase`, `position`, `following` (die beiden danach), `overrides`, und mit einem Lichtsensor `light_gate` (`off`, `waiting`, `passed`, `fallback`), `light_level` und `light_released` (die [Helligkeitsgrenze](configuration.md#daylight-gate)) |
| Sensor *Phase* | Nacht, Spalt, Tag oder Dämmerung |
| Sensor *Zustand* | Geschlossen, Spalt (Spalte offen, Endleiste auf der Fensterbank), Teilweise offen, Offen; Attribute `opening`, `module_position` |
| Sensor *Kalibrierung* (Diagnose) | kalibriert oder nicht; die Punkte, das Modell und die Genauigkeit pro Richtung |
| binary_sensor *Sonne am Fenster* | die Sonne steht vor dem Fenster und wird nicht blockiert (nur Geometrie); Attribute `phase` und `glare_phase` (der Zustand von Hitze- und Blendschutz: `open`, `pending`, `shading` oder `leaving`), `window_azimuth`, `window_tilt`, `incidence`, `shading_from_depth` (mit den Raumfeldern), `horizon` (der niedrigste Sonnenstand in der aktuellen Richtung der Sonne, mit einem Horizont); mit einem Fassaden-Lichtsensor auch `sunny`, `sun_factor`, `lux`, `source` |
| binary_sensor *Manuelle Pause* | die automatische Steuerung ist nach einer manuellen Aktion pausiert; Attribute `since`, `until`, `source` |

Das Entscheidungsprotokoll (Decision Trace) enthält eine Zeile *contacts*, solange ein geöffneter oder gekippter Kontakt eine Mindestposition für Aussperrschutz oder Lüftung erzwingt, sowie während der einminütigen Haltezeit nach dem Schließen.

**Einstellungen und Entitäten.** *Maximale Position*, *Minimale Position*, *Hitzeschutzposition*, *Blendschutzposition*, *Blendschutz ab* und die Schalter *Hitzeschutz* und *Blendschutz* beginnen mit dem Wert aus den *Einstellungen* des Rollladens (*Automatische Steuerung* beginnt als aktiv). Nachdem du die Entität geändert hast, bleibt ihr Wert erhalten; eine spätere Änderung des Felds in den *Einstellungen* überschreibt ihn nicht. Beispiel: *Maximale Position* steht in den *Einstellungen* auf 100 %; du stellst die Zahl auf 80 %; eine spätere Änderung in den *Einstellungen* auf 90 % belässt die Zahl bei 80 %. Stelle den Wert an der Entität ein.
