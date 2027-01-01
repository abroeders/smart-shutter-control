<!-- source: c257ec2625ee -->
# Einstellungen {#configuration}

Der **Basis-Controller** enthält die Einstellungen für alle Rollläden. Jeder **Rollladen** hat seine eigenen Einstellungen und kann jede Einstellung des Basis-Zeitplans überschreiben.

| Wo | Wie zu öffnen |
|---|---|
| Quellen | *Smart Shutter Control → ⋮ → Neu konfigurieren* |
| Basiseinstellungen | *Smart Shutter Control → Konfigurieren* (Menü) |
| Ein Rollladen | die Zeile des Rollladens auf der Integrationsseite → *Neu konfigurieren* (Menü) |

## Quellen {#sources}

| Einstellung | Standard | Auswirkung |
|---|---|---|
| Außentemperatur | erforderlich | Frost, Hitzeschutz, Temperaturgrenzen, Wintermodus |
| Wetter | – | Fallback für „Ist es sonnig?“ ohne Sonnenquelle oder ohne deren Werte |
| Sonnenquelle | PV-Leistung | *PV-Leistung*, *Lichtsensoren (Lux)* oder *Keine*: bestimmt, ob die Sonne scheint (siehe [Funktionsweise](how-it-works.md#is-it-sunny)). Nie beides; eine zweite Seite zeigt nur die Felder der gewählten Quelle |
| Windgeschwindigkeitssensor | – | Sturmerkennung |
| Windböensensor | – | Sturmerkennung |

Sensoren dürfen in jeder Einheit melden, die Home Assistant kennt: Temperaturen (Außen-, Raum-, Wettervorhersage) werden beim Einlesen in °C und Windgeschwindigkeiten in km/h umgerechnet, sodass ein Sensor in °F oder mph funktioniert. Ein Wert ohne Einheit zählt als °C bzw. km/h. Die Einstellungen werden in deinem Einheitensystem angezeigt und eingegeben: in °C und km/h bei metrischen Einheiten, in °F und mph bei US-amerikanischen Einheiten (sie werden in °C und km/h gespeichert, sodass ein Wechsel des Einheitensystems sie beibehält). Längeneinstellungen werden ebenfalls in deinem Einheitensystem angezeigt: in cm und m bei metrischen Einheiten, in Zoll und Fuß bei US-amerikanischen Einheiten (sie werden in cm und m gespeichert). Die unten angegebenen Standardwerte verstehen sich in °C und km/h.

Das Ändern der Sonnenquelle über *Neu konfigurieren* lässt die Felder der anderen Quelle weg: Ein Basis-Controller speichert nie PV-Sensoren und Lichtsensoren zusammen. Wähle die Quelle und fülle danach die zugehörige Seite aus.

Sonnenquelle *PV-Leistung*:

!!! tip "PV-Spitzenleistung: Module zählen, nicht den Wechselrichter"
    20 Module mit 400 Wp ergeben **8 kWp**, auch wenn der Wechselrichter für 6 kW ausgelegt ist. Bei zwei Systemen, deren Sensoren addiert werden (ein Hausdach und ein Garagendach), gib die Module von beiden ein. Ein zu niedriger Wert lässt die erwartete Leistung zu gering ausfallen, sodass der Sonnenfaktor an einem diesigen Tag 100 % erreicht und Hitzeschutz oder Blendschutz zu früh aktiv werden, solange die Integration noch lernt.

| Einstellung | Standard | Auswirkung |
|---|---|---|
| PV-Leistungssensoren | erforderlich | ein oder mehrere Sensoren, werden addiert |
| PV-Spitzenleistung (kWp) | – | die gesamte Spitzenleistung **der Module** hinter den PV-Leistungssensoren: die Summe ihrer Wp-Angaben, nicht die Leistung des Wechselrichters. Wird für eine grobe Kurve bei klarem Himmel verwendet, solange die gelernte Referenz noch frisch ist (siehe [Lernen](how-it-works.md#learning-the-first-weeks)) |
| Modulneigung | 35° | Grad von der Horizontalen (0 = flach, 90 = senkrecht), für diese Kurve |
| Modulausrichtung | 180° | Richtung, in die die Module zeigen (0 = Norden, 90 = Osten, 180 = Süden, 270 = Westen), für diese Kurve |

Sonnenquelle *Lichtsensoren (Lux)*:

| Einstellung | Standard | Auswirkung |
|---|---|---|
| Lichtsensoren | erforderlich | ein oder mehrere Sensoren für Beleuchtungsstärke; der höchste Wert zählt. Die Seite zeigt den Höchstwert jedes Sensors der letzten 30 Tage und warnt einmalig, wenn einer unter 10 000 lx bleibt (er sättigt wahrscheinlich) |
| Sonnig ab (bis gelernt) | 30 000 lx | sonnig ab diesem Wert, solange die gelernte Referenz noch frisch ist (20 % Hysterese) |

## Basiseinstellungen (*Konfigurieren*) {#base-settings-configure}

### Zeitplan {#schedule}

Der Basis-Zeitplan: Jeder Rollladen folgt ihm, sofern er keine Einstellung überschreibt (siehe
[Zeitplan-Überschreibungen](#schedule-overrides)).

![Base controller Schedule options](images/ha-config-schedule.png)

| Einstellung | Standard | Auswirkung |
|---|---|---|
| Spalt an Werktagen | 08:00 | Beginn der Spaltphase an Werktagen |
| Öffnen an Werktagen | 08:30 | Beginn der Tagesphase an Werktagen |
| Spalt an Wochenenden und Feiertagen | 10:00 | dasselbe an Wochenendtagen und Feiertagen |
| Öffnen an Wochenenden und Feiertagen | 10:30 | dasselbe an Wochenendtagen und Feiertagen |
| Spaltphase | an | aus: keine Spaltphase, direkt von Nacht zu Tag |
| Nicht vor Sonnenaufgang | aus | an: Spalt und Öffnen warten auf den Sonnenaufgang (+ Minuten nach Sonnenaufgang), wenn dieser später ist |
| Minuten nach Sonnenaufgang | 0 | nur mit *Nicht vor Sonnenaufgang*; −120 bis 120 |
| Dämmerungsphase | an | aus: keine Dämmerungsphase, direkt von Tag zu Nacht |
| Dämmerung: Minuten nach Sonnenuntergang | 0 | Beginn der Dämmerungsphase; −120 bis 120. Eine Dämmerung, die zur oder nach der Schließzeit beginnen würde, entfällt |
| Dämmerungsposition | 35 % | Position während der Dämmerung |
| Schließen: Minuten nach Sonnenuntergang | 15 | Beginn der Nacht; −120 bis 180 |
| Schließen nicht vor | – | die Nacht beginnt nie früher als zu dieser Zeit |
| Schließen nicht nach | – | die Nacht beginnt nie später als zu dieser Zeit. Wird auch anstelle des Sonnenuntergangs verwendet, wo die Sonne nicht untergeht (Polartag oder Polarnacht); ohne diese Angabe 21:00 |
| Offen-Position | 100 % | Position während des Tages (nie über der maximalen Position des Rollladens) |
| Nachtposition | 0 % | Position während der Nachtphase; 0 = geschlossen. Liegt sie (oder die *Minimale Position*) über 0 %, schließt der Rollladen zuerst ganz und fährt dann dorthin (siehe [Beispiele](#minimum-position-night-position-and-the-slit-in-the-heat)) |
| Nacht-Spalt | aus | an: Die Nacht fährt in die Spaltstellung statt auf die *Nachtposition* |
| Spalt (Modulposition, unkalibriert) | 20 % | der Spalt für Rollläden, die nicht kalibriert sind; ein kalibrierter Rollladen verwendet seinen gemessenen Anhebepunkt (siehe [Kalibrieren](calibration.md#the-assistant)) |
| Ausschlafen bis | 12:00 | Ausschlafen endet spätestens zu dieser Zeit. Ein heute nach dieser Zeit eingeschaltetes Ausschlafen gilt für morgen früh |
| Nach einer manuellen Aktion | Pause bis zur nächsten Phase | *Pause bis zur nächsten Phase*, *Für eine Weile pausieren* oder *Ignorieren* (siehe [manuelle Bedienung](how-it-works.md#manual-operation)) |
| Pause nach einer manuellen Aktion | 120 min | nur für *Für eine Weile pausieren* |
| Sturmposition | Nächstes Ende | *Nächstes Ende*, immer *Ganz offen* oder immer *Ganz geschlossen* bei Sturm |
| Wintermodus | an | aus: der Wintermodus findet keine Anwendung |
| Winter: ganztägig geschlossen bei oder unter | −5 °C | im Winter bleibt der Rollladen bei oder unter dieser Außentemperatur den ganzen Tag geschlossen; leer: aus |

**Beispiele** (Standardwerte: Spalt 08:00, Öffnen 08:30, Dämmerung 0 Min. und Schließen 15 Min. nach Sonnenuntergang):

| Situation | Ergebnis |
|---|---|
| Werktag im Sommer, Sonnenuntergang 21:40 | Nacht bis 08:00, Spalt 08:00, Tag 08:30, Dämmerung 21:40 (35 %), Nacht 21:55 |
| *Schließen nicht nach* 21:30, am selben Abend | die Schließzeit 21:55 wird zu 21:30, was vor der Dämmerungszeit 21:40 liegt: keine Dämmerungsphase, der Tag geht um 21:30 direkt in die Nacht über |
| Werktag im Winter, Sonnenuntergang 16:30, *Schließen nicht vor* 18:00 | Tag bis zur Dämmerung um 16:30 (35 %), Nacht um 18:00 statt 16:45 |
| *Nicht vor Sonnenaufgang* an, Sonnenaufgang 08:10, 0 Minuten | Spalt 08:10 (nicht 08:00), Tag 08:30 |
| Dasselbe, Sonnenaufgang 08:40 | der Spalt würde um 08:40 zusammen mit dem Tag beginnen: die Spaltphase entfällt, die Nacht geht um 08:40 direkt in den Tag über |
| Sonntag | die Wochenendzeiten: Spalt 10:00, Tag 10:30 |

### Tageslicht {#daylight-gate}

Morgens öffnen und abends schließen nach der Helligkeit draußen, nicht nur nach der Uhr. Die Helligkeitsgrenze
**verzögert** eine Änderung des [Zeitplans](#schedule) nur; sie zieht sie niemals vor. Sie benötigt einen Lichtsensor
(Lux) im Freien. Es gibt zwei Seiten:

![Daylight sensor page](images/ha-config-daylight-sensor.png)

![Daylight levels page](images/ha-config-daylight.png)

1. **Lichtsensor**: ein Beleuchtungsstärkesensor im Freien. Leer: Die Lichtsensoren der Sonnenquelle werden verwendet
   (der höchste Wert zählt). Ohne Lichtsensor wird die zweite Seite nicht angeboten und der Zeitplan
   funktioniert wie zuvor.
2. **Tageslicht** (nur mit einem Lichtsensor):

| Einstellung | Standard | Auswirkung |
|---|---|---|
| Tageslicht verwenden | aus | aus: der Zeitplan nutzt nur Uhr und Sonne |
| Öffnen ab | 400 lx | Morgen: der Rollladen öffnet, wenn das Licht mindestens so hell ist, **nicht vor** der Öffnungszeit des Zeitplans |
| Abendstellung bei oder unter | – | die Abendstellung beginnt, wenn das Licht auf diesen Wert sinkt, statt bei Sonnenuntergang; leer: Sonnenuntergang wie zuvor |
| Schließen bei oder unter | 200 lx | Abend: der Rollladen schließt, wenn das Licht auf diesen Wert sinkt, **nicht vor** *Schließen nicht vor* |
| Wert muss anhalten | 10 min | der Wert muss so lange anhalten, damit eine vorbeiziehende Wolke den Rollladen nicht bewegt |
| Öffnen nicht nach | – | der Rollladen öffnet zu dieser Zeit, selbst wenn es noch dunkel ist; leer: drei Stunden nach der Öffnungszeit |

*Schließen nicht nach* ist der späteste Schließzeitpunkt; leer: zwei Stunden nach der geplanten Schließzeit. Ist der
Helligkeitswert bis dahin nicht erreicht, bewegt sich der Rollladen trotzdem.

Jede Änderung wird **einmal pro Tag** freigegeben: Nachdem der Rollladen geöffnet wurde, schließt ihn eine dunkle Wolke am
Mittag nicht wieder, und ein Neustart wiederholt das Warten nicht. Hitzeschutz und Blendschutz arbeiten weiterhin
über dem Zeitplan.

**Beispiel** (*Öffnen ab* 400 lx, 10 Min. anhalten, Öffnungszeit 07:00, *Öffnen nicht nach* 09:30):

| Situation | Ergebnis |
|---|---|
| 07:00, 150 lx | der Rollladen bleibt geschlossen |
| 07:38 der Wert erreicht 400 lx | 07:48: der Wert hielt 10 Minuten an, der Rollladen öffnet |
| Ein sehr dunkler Wintertag, nie über 400 lx | der Rollladen öffnet um 09:30 |
| Abend, *Schließen bei oder unter* 200 lx, *Schließen nicht vor* 17:30, dunkel um 16:50 | der Rollladen schließt um 17:30 |

Der Sensor *Nächste Aktion* zeigt die Helligkeitsgrenze im Attribut `light_gate` (`off`, `waiting`, `passed` oder
`fallback`), das Lichtniveau in `light_level` und die Freigabezeiten in `light_released`.

### Feiertage {#holidays}

An Wochenendtagen und Feiertagen nutzen die Zeitpläne ihre Wochenendzeiten. Die Seite besteht aus zwei Schritten.

![Base controller Holidays options, step 1](images/ha-config-holidays.png)

| Einstellung | Standard | Auswirkung |
|---|---|---|
| Feiertagskalender | – | eine Kalender-Entität, zum Beispiel aus Home Assistants *Holiday*-Integration |
| Wochenendtage | Samstag, Sonntag | Tage, die immer die Wochenendzeiten verwenden |
| Zu ignorierende Kalenderfeiertage | – | Kontrollkästchen mit den Feiertagen des Kalenders; markierte Tage gelten jedes Jahr als normale Tage |
| Zusätzliche Feiertage | – | ein Datum pro Zeile: `2026-12-24` (einmalig) oder `12-31` (jedes Jahr), optional gefolgt von einem Namen |
| Kein Feiertag | – | Daten aus dem Kalender, die als normale Tage zählen, gleiches Format |

Der Kalender wird beim Start von Home Assistant, sobald der Kalender verfügbar wird, und jede Nacht eingelesen.

Beispiel: *Zusätzliche Feiertage* mit den beiden nachfolgenden Zeilen macht den 24. Dezember 2026 zu einem einmaligen freien Tag und den 31. Dezember
(jedes Jahr) ebenfalls. *Kein Feiertag* mit `05-05` macht den 5. Mai zu einem normalen Werktag, auch wenn er im Kalender steht.

```
2026-12-24 Christmas Eve
12-31 New Year's Eve
```

Eine Zeile, die nicht gelesen werden kann, bricht die Seite mit einer Fehlermeldung ab, die die Zeilennummern nennt.

### Sonne {#sun}

![Base controller Sun options](images/ha-config-sun.png)

| Einstellung | Standard | Auswirkung |
|---|---|---|
| Sonnig ab | 60 % | PV-Leistung oder Licht (Lux) als Anteil des Werts bei klarem Himmel, ab dem es als sonnig gilt (−15 % Hysterese). Bei Lichtsensoren gilt die feste Grenze *Sonnig ab (bis gelernt)* in Lux, bis der Wert bei klarem Himmel gelernt ist |
| Größter Einfallswinkel | 85° | Sonne in einem größeren Winkel zum Fenster gilt als nicht auf das Fenster scheinend |
| Hitzeschutz ab (außen) | 22 °C | Hitzeschutz wird erst bei oder über dieser Außentemperatur aktiv, oder … |
| Hitzeschutz ab (Raum) | 24 °C | … bei oder über dieser Raumtemperatur (Rollläden mit einem Raumsensor) |
| Heißer Tag ab (Vorhersage) | 28 °C | vorhergesagtes Maximum, ab dem der Hitzeschutz nicht mehr auf die Außen- oder Raumtemperatur wartet; leer: aus |
| Schließen nach | 5 min | Minuten Sonne auf dem Fenster, bevor der Rollladen herunterfährt |
| Öffnen nach | 20 min | Minuten ohne Sonne, bevor er wieder hochfährt |

### Sturm und Frost {#storm-and-frost}

![Base controller Storm and frost options](images/ha-config-storm.png)

| Einstellung | Standard | Auswirkung |
|---|---|---|
| Sturm: Windgeschwindigkeit ab | 50 km/h | Sturm bei oder über dieser Windgeschwindigkeit; leer: nicht verwendet. Die Seite zeigt den Höchstwert der letzten 30 Tage |
| Sturm: Böen ab | 60 km/h | dasselbe für Böen |
| Sturm endet nach | 15 min | Minuten nach dem letzten Wert über einer Grenze |
| Im Dunkeln: Sturm endet nach | – | ruhige Zeit, solange die Sonne unter dem Horizont steht; leer: wie oben |
| Im Dunkeln: ruhig unter (Wind) | – | im Dunkeln endet der Sturm nicht, solange der Wind diesen Wert erreicht; leer: die Sturmgrenze |
| Im Dunkeln: ruhig unter (Böen) | – | dasselbe für Böen |
| Frost bei oder unter | 0 °C | bei Frost bewegen sich Rollläden nicht automatisch |
| Frost endet nach | 60 min | nachdem die Temperatur wieder über die Grenze gestiegen ist |
| Schließen über | – | Außentemperatur, ab der Rollläden schließen, bis sie wieder um 1 °C gesunken ist; leer: aus |
| Schließen unter | – | Außentemperatur, unter der Rollläden schließen, bis sie wieder um 1 °C gestiegen ist; leer: aus |

*Schließen über* und *Schließen unter* haben Vorrang vor einer manuellen Pause: Ein von Hand geöffneter Rollladen wird wieder
geschlossen, solange die Grenze zutrifft (siehe [welche Regel gewinnt](how-it-works.md#which-rule-wins-examples)).

### Winter {#winter}

![Base controller Winter options](images/ha-config-winter.png)

| Einstellung | Standard | Auswirkung |
|---|---|---|
| Winter unter (24-Stunden-Mittel) | 12 °C | der Wintermodus ist aktiv, solange die zeitgewichtete mittlere Außentemperatur der letzten 24 Stunden unter dieser Grenze liegt (1 °C Hysterese), bei Auswahl von *Wintermodus* auf *Auto* |

### Abwesend und Urlaub {#away-and-holiday}

Wenn niemand zu Hause ist, kann die Hitze früher abgehalten werden und Blendung spielt keine Rolle; im Urlaub
verschieben sich die Zeiten des Zeitplans zudem jeden Tag ein wenig, damit das Haus bewohnt wirkt. Siehe [Abwesend und Urlaub](how-it-works.md#away-and-holiday).

![Base controller Away and holiday options](images/ha-config-away.png)

| Einstellung | Standard | Auswirkung |
|---|---|---|
| Anwesenheits-Entität | keine | eine `zone.home` (zählt die Personen in der Zone), eine `person` oder ein `device_tracker`, eine `group` oder ein `binary_sensor` (an: jemand ist zu Hause). Leer: das Haus gilt nie als abwesend, außer der Schalter *Urlaub* ist an |
| Abwesend nach | 15 min | wie lange niemand zu Hause sein darf, bevor das Haus als abwesend gilt; Heimkommen zählt sofort |
| Abwesend: Hitzeschutz niedriger um | 3 °C | beide Hitzeschutzgrenzen (außen und Raum) sind während der Abwesenheit um diesen Wert niedriger |
| Urlaub: Zeitverschiebung bis zu | 30 min | die maximale zufällige Verschiebung der Zeitplanzeiten im Urlaub; 0: keine Verschiebung |

### Sprache {#language}

![Base controller Language options](images/ha-config-language.png)

Die Einstellungsbildschirme, Entitätsnamen, Zustandswerte und Reparaturen sind in denselben elf Sprachen verfügbar; Home Assistant
zeigt sie in deiner Profilsprache an. Eine regionale Variante verwendet das am nächsten liegende Set: Brasilianisches Portugiesisch (`pt-BR`)
zeigt Portugiesisch, traditionelles Chinesisch (`zh-Hant`) zeigt vereinfachtes Chinesisch, Schweizerdeutsch zeigt Deutsch. Jede andere
Sprache zeigt Englisch.

| Einstellung | Standard | Auswirkung |
|---|---|---|
| Sprache | Systemsprache | die Sprache der Karte und der Entitätsnamen: System oder eine von elf Sprachen (English, Nederlands, Deutsch, Français, Español, Português, Italiano, 简体中文 (Vereinfachtes Chinesisch), 한국어 (Koreanisch), 日本語 (Japanisch) und ไทย (Thailändisch)). Einstellungsbildschirme und Zustandswerte in Home Assistants eigenen Karten folgen immer deiner Profilsprache |

## Ein Rollladen {#a-shutter}

*Neu konfigurieren* öffnet ein Menü: **Einstellungen**, **Zeitplan-Überschreibungen**, **Auf den Basis-Zeitplan zurücksetzen**,
**Kalibrieren** (der Assistent oder eine Tabelle der gemessenen Punkte; siehe [Kalibrieren](calibration.md)),
**Tageslicht-Überschreibungen**, **Kalibrierungspunkt hinzufügen**, **Horizont** und **Fenster- und Türkontakte**.

### Einstellungen {#settings}

Das Hinzufügen eines Rollladens und *Einstellungen* haben zwei Seiten. Die erste fragt, um welche Cover-Entität es sich handelt, und nach dem **Typ**; die zweite
zeigt die Einstellungen, die zu diesem Typ passen.

![A shutter's Settings](images/ha-config-shutter.png)

| Einstellung | Standard | Auswirkung |
|---|---|---|
| Typ | Rollladen | *Rollladen* oder *Jalousie* (experimentell, siehe [Jalousien](#venetian-blinds)) |
| Rollladen | erforderlich | die Cover-Entität, die den Rollladen bewegt; sie muss eine Position unterstützen |
| Name | Name der Cover-Entität | der Name des Geräts des Rollladens |
| Fensterrichtung | erforderlich | Grad: 0 = Norden, 90 = Osten, 180 = Süden, 270 = Westen: die Richtung, in die das Glas zeigt (siehe [Beispiele](#window-direction-tilt-and-sun-elevations)) |
| Fensterneigung | 90° | Grad von der Horizontalen: 90 = senkrecht, 0 = flach; weniger für ein Dachfenster |
| Niedrigster Sonnenstand | 0° | darunter ist die Sonne blockiert (Gebäude, Bäume); ein [Horizont](#horizon) kann dies pro Richtung anheben. Muss unter dem höchsten liegen |
| Höchster Sonnenstand | 90° | darüber ist die Sonne blockiert (ein Überstand, ein Balkon) |
| Raumtemperatursensor | – | für *Hitzeschutz ab (Raum)* |
| Motorleistungssensor | am Gerät der Cover-Entität gefunden | zeigt, wann der Motor läuft: wird von der Kalibrierung genutzt und um manuelle Fahrten sofort zu erkennen |
| Laufzeit | – | Sekunden von ganz offen bis ganz geschlossen; wird von der Kalibrierung gemessen, wenn es keinen Motorleistungssensor gibt |
| Maximale Position | 100 % | die automatische Steuerung öffnet den Rollladen nie weiter; von Hand geht es. Unter 100 % schließt der Rollladen bei Sturm (siehe [Beispiele](#maximum-position)) |
| Minimale Position | 0 % | die automatische Steuerung schließt den Rollladen nie weiter; von Hand geht es. Höchstens die *Maximale Position* (siehe [Beispiele](#minimum-position-night-position-and-the-slit-in-the-heat)) |
| Referenzfahrt nach | 4 Fahrten | nach so vielen Fahrten ohne Endpunkt geht die nächste Fahrt zuerst zu einem Endpunkt, damit die Positionsschätzung des Moduls nicht abweicht; 0 = nie (siehe [Rollläden, die nie einen Endpunkt erreichen](calibration.md#shutters-that-never-reach-an-end)) |
| Hitzeschutz | an | senkt den Rollladen, wenn die Sonne auf das Fenster scheint und es warm ist |
| Hitzeschutzposition | 30 % | Position während des Hitzeschutzes; mit den drei nachfolgenden Raumfeldern die niedrigste verwendete Position |
| Hitze: geschlossen bedeutet | Geschlossen | *Geschlossen* oder *Spalt*: wohin *Schließen über* und eine *Hitzeschutzposition* von 0 % den Rollladen fahren |
| Fensterunterkante über dem Boden | – | cm (Zoll bei US-amerikanischen Einheiten); mit *Fensterhöhe* und *Sonne in den Raum*: die [Hitzeschutzposition folgt der Sonne](how-it-works.md#heat-protection) |
| Fensterhöhe | aus der Kalibrierung | cm (Zoll bei US-amerikanischen Einheiten); die Höhe des Glases |
| Sonne in den Raum | – | m (Fuß bei US-amerikanischen Einheiten); direktes Sonnenlicht darf so weit über den Boden reichen |
| Hitzeschutz ab (außen) | der Basiswert | Überschreibung für diesen Rollladen |
| Hitzeschutz ab (Raum) | der Basiswert | Überschreibung für diesen Rollladen |
| Heißer Tag ab (Vorhersage) | der Basiswert | Überschreibung des Vorhersage-Grenzwerts der Basis; leer: der Basiswert |
| Blendschutz | aus | senkt den Rollladen, wenn helle Sonne auf das Fenster scheint, unabhängig von der Temperatur (siehe [Blendschutz](how-it-works.md#glare-protection)) |
| Blendschutzposition | 40 % | Position während des Blendschutzes; mit den Raumfeldern die niedrigste verwendete Position |
| Blendschutz ab | 70 % | Sonnenfaktor, ab dem die Sonne als hell gilt |
| Fassaden-Lichtsensor | – | nur bei der Sonnenquelle *Lichtsensoren*: ein Lichtsensor an diesem Fenster, der für diesen Rollladen entscheidet, ob es sonnig ist |

Das Formular lehnt eine Cover-Entität ab, die nicht auf eine Position gestellt werden kann, eine Cover-Entität, die bereits einen
Rollladen-Controller besitzt, sowie einen *Niedrigsten Sonnenstand*, der nicht unter dem *Höchsten Sonnenstand* liegt.

Außerdem lehnt es eine *Minimale Position* über der *Maximalen Position* ab.

**Einstellungen, die auch Entitäten sind.** *Maximale Position*, *Minimale Position*, *Hitzeschutz*, *Hitzeschutzposition*,
*Blendschutz*, *Blendschutzposition* und *Blendschutz ab* sind auch Entitäten des Rollladens
(siehe [Entitäten](entities.md#each-shutter)). Der Wert in den *Einstellungen* ist der Startwert der Entität. Sobald du
die Entität änderst (über ein Dashboard oder eine Automation), bleibt deren Wert erhalten und das Formular ändert ihn nicht
mehr: Passe ihn ab diesem Zeitpunkt über die Entität an.

### Jalousien {#venetian-blinds}

**Experimentell.** Die Unterstützung für Jalousien ist neu und noch kaum erprobt. Sie wird weiter ausgebaut;
[Rückmeldungen](https://github.com/abroeders/smart-shutter-control/issues) sind willkommen.

Wählen Sie je Gerät den **Typ** (*Rollladen* oder *Jalousie*) auf der ersten Seite; die zweite folgt dem Typ.

![Jalousien](images/ha-config-blind.png)

| Einstellung | Standard | Wirkung |
|---|---|---|
| Lamellen | ein | die Lamellen so öffnen, wie für jede Situation eingestellt |
| Lamellensteuerung | was die Abdeckung kann | *Lamellenposition* (die Abdeckung stellt ihre Lamellen selbst; Standard, wenn sie das kann) oder *Kurz hochfahren* (braucht Öffnen und Stopp) |
| Lamellenöffnung nach Sonnenschutz | 50 % | bei *Lamellenposition*: nach Hitze- oder Blendschutz und *Schließen über* |
| Kurze Fahrt nach Sonnenschutz | 2,5 s | bei *Kurz hochfahren*: dasselbe, als Dauer der Fahrt nach oben, 1–10 s |

Eine Jalousie hat kein *Hitze: geschlossen bedeutet*, keinen Spalt und keine *Sturmposition*: Bei Sturm fährt
sie immer ganz hoch. Die Karte zeichnet die Jalousie mit offenen oder geschlossenen Lamellen.

Ist *Lamellen* eingeschaltet, fragt eine weitere Seite die Öffnung in den anderen Situationen ab, in %
Lamellenposition oder in Sekunden (0–10) der kurzen Fahrt, je nach *Lamellensteuerung*. 0 bedeutet geschlossen:
kein Lamellenschritt.

![Die Seite mit den Lamellenöffnungen](images/ha-config-blind-slats.png)

| Einstellung | Standard | Wann |
|---|---|---|
| Dunkler Morgen | 0 | ab der Morgenzeit, bis die [Helligkeitsgrenze](#daylight-gate) die Helligkeit *Öffnen ab* erreicht (oder bis zur spätesten Öffnungszeit) |
| Offen | 0 | tagsüber |
| Dämmerung | 0 | während der Dämmerungsphase |
| Nacht | 0 | nachts, beim nächtlichen Schließen im Winter und bei *Schließen unter* |

*Dunkler Morgen* braucht die Helligkeitsgrenze und einen Lichtsensor; ohne beides hat es keine Wirkung.
Manuelle Bedienung, eine Sperre, Sturm, Frost und die Fensterkontakte lösen nie einen Lamellenschritt aus.

*Beispiel mit kurzer Fahrt:* Hitzeschutz-Position 30 %, *Kurze Fahrt nach Sonnenschutz* 2,5 s. Die Sonne kommt
auf das Fenster: Die Jalousie fährt auf 30 %, dann 2,5 s hoch und hält bei etwa 33 %. Die Lamellen sind offen.
Das zählt nicht als manuelle Bedienung, und die Jalousie wird nicht auf 30 % zurückgefahren. Öffnen sich die
Lamellen nicht weit genug, verlängern Sie die Dauer; fährt die Jalousie zu weit hoch, verkürzen Sie sie.

*Beispiel für einen dunklen Morgen:* Morgenzeit 07:00, *Öffnen ab* 400 lx, *Dunkler Morgen*
1,5 s. Um 07:00 ist es noch dunkel: Die Jalousie bleibt unten und fährt 1,5 s hoch, sodass die Lamellen ein
wenig offen sind. Um 07:45 ist die Helligkeit erreicht, und die Jalousie fährt wie gewohnt hoch.

Bei kurzer Fahrt:

- ist die Jalousie **hochgefahren**, hat die Fahrt die Lamellen schon geöffnet: es folgt kein Schritt;
- verlangt eine Situation an derselben Position eine **größere** Öffnung, fährt die Jalousie um die Differenz
  hoch;
- verlangt sie eine **kleinere**, wird die Position erneut gesendet, was die Lamellen schließt, und danach folgt
  der Schritt.

Die Standardwerte sind ein Ausgangspunkt: Probieren Sie sie an Ihrer Jalousie aus. Eine Kalibrierung misst den
gesamten Fahrweg (ein Abhebepunkt oder Spalt ist nicht zu finden).

### Fenster- und Türkontakte {#window-and-door-contacts}

Alle Felder sind optional. Die Kontakte halten den Rollladen von einer offenen Tür fern oder lassen bei einem gekippten Fenster einen Spalt.

![A shutter's Window and door contacts](images/ha-config-contacts.png)

| Einstellung | Standard | Auswirkung |
|---|---|---|
| Kontakt „geöffnet“ | – | Binärsensor; an bedeutet, dass die Tür oder das Fenster geöffnet ist |
| Kontakt „gekippt“ | – | Binärsensor; an bedeutet, dass das Fenster gekippt ist |
| Aussperrschutz-Position | 100 % | solange geöffnet, hält die automatische Steuerung den Rollladen mindestens so hoch |
| Lüftungsposition | der Spalt | solange gekippt, hält die automatische Steuerung den Rollladen mindestens so hoch (%) |

Stellen Sie bei einer Jalousie die *Lüftungsposition* selbst ein: Bleibt sie leer, gilt der Spalt, den eine Jalousie
nicht hat.

Wie sich die Positionen verhalten, mit einer Zeitleiste, steht unter [Aussperrschutz und Lüftung](how-it-works.md#lockout-and-ventilation).

### Horizont {#horizon}

![A shutter's Horizon table](images/ha-config-horizon.png)

Eine Tabelle mit einer Zeile pro Punkt: *Sonnenrichtung (°)* (0 bis 360) und *Niedrigster Sonnenstand (°)* (0 bis 60). Die Schaltfläche
*Sonne hat das Fenster verlassen* fügt Punkte hinzu; hier kannst du sie korrigieren, hinzufügen oder entfernen. Eine Richtung darf nur
einmal vorkommen. Lass die Tabelle leer, wenn es kein Horizontprofil geben soll. Siehe [Sonne am Fenster](how-it-works.md#sun-on-the-window) und das
[Beispiel](#horizon-profile).

### Zeitplan-Überschreibungen {#schedule-overrides}

Dieselben Felder wie beim [Basis-Zeitplan](#schedule). Jedes Feld ist standardmäßig leer oder steht auf *Erben*: Der Rollladen
folgt dann dem Basis-Zeitplan, dessen Wert unter dem Feld angezeigt wird. Trage einen Wert ein, um diese eine
Einstellung zu überschreiben. *Auf den Basis-Zeitplan zurücksetzen* löscht alle Überschreibungen des Rollladens.

Der Sensor *Nächste Aktion* besitzt ein Attribut `overrides`, das auflistet, was der Rollladen überschreibt.

### Tageslicht-Überschreibungen {#daylight-overrides}

![A shutter's daylight overrides](images/ha-config-shutter-daylight.png)

Die [Helligkeitsgrenze](#daylight-gate) pro Rollladen, auf zwei Seiten. **Lichtsensor**: ein eigener Sensor für diesen
Rollladen (zum Beispiel an seinem eigenen Fenster); leer bedeutet der Basis-Sensor. Ohne Lichtsensor wird die
zweite Seite nicht angeboten. **Tageslicht-Überschreibungen**: *Tageslicht verwenden* (Erben, An oder Aus) und jedes Niveau der
Basisseite. Leer oder *Erben* folgt den Basiseinstellungen, deren Wert unter dem Feld angezeigt wird.

## Beispiele {#examples}

Ausführliche Beispiele für die Einstellungen, die am schwierigsten richtig einzustellen sind. Die Rollläden sind frei erfunden:
`cover.living_room`, `cover.bedroom`.

### Fensterrichtung, Neigung und Sonnenstände {#window-direction-tilt-and-sun-elevations}

Die **Fensterrichtung** ist die Richtung, in die das Glas zeigt: Blicke aus dem Fenster; der Kompasswert direkt
vor dir ist die Richtung. Lege eine Kompass-App flach an die Glasscheibe, mit der Oberkante nach außen zeigend.

| Das Fenster von `cover.living_room` zeigt nach | Fensterrichtung |
|---|---|
| Nordosten | 45° |
| Süden | 180° |
| etwas westlich von Süden (20°) | 200° |
| Südwesten | 225° |

Die Sonne gilt als **am Fenster**, wenn ihr Einfallswinkel kleiner ist als der *Größte Einfallswinkel*
(85°). Für ein Südfenster (180°) mit vertikalem Glas:

| Sonnenazimut | Sonnenstand | Einfallswinkel | Am Fenster? |
|---|---|---|---|
| 150° | 30° | 41° | ja |
| 255° | 20° | 76° | ja |
| 265° | 20° | 85.3° | nein, knapp über der Grenze |
| 270° (genau Westen) | 10° | 90° | nein: die Sonne steht in der Ebene des Glases |

Ein **Dachfenster** auf einer Südschräge mit 40° Neigung hat *Fensterrichtung* 180° und *Fensterneigung* 40°. Die
Sonne bei Azimut 180° und Sonnenstand 50° scheint dann senkrecht auf das Glas (0°). (Ein Fenster mit einer anderen Neigung als 90°
verwendet die festen Hitzeschutz- und Blendschutzpositionen: Die unten stehende Raumgeometrie funktioniert nur bei vertikalem Glas.)

*Niedrigster Sonnenstand* und *Höchster Sonnenstand* schirmen die Sonne nach Höhe ab:

- Das Dach des Nachbarhauses reicht vom Fenster aus gesehen bis 12° über den Horizont: Stelle *Niedrigster Sonnenstand*
  auf 12. Eine Sonne unter 12° scheint nicht auf das Fenster, daher startet der Hitzeschutz dafür nicht.
- Der Balkon über dem Fenster hält die Sonne vom Glas fern, sobald sie höher als 55° steht: Stelle *Höchster Sonnenstand*
  auf 55.

Für ein Hindernis, das in einer Richtung hoch und in einer anderen niedrig ist, nutze das [Horizontprofil](#horizon-profile).

### Maximale Position {#maximum-position}

`cover.bedroom` hat eine *Maximale Position* von 80 %, weil der Rollladen beim vollständigen Öffnen an einer Pflanze auf
der Fensterbank anstößt. Dann gilt:

| Was fordert eine Position an | Ergebnis |
|---|---|
| der Zeitplan, *Offen-Position* 100 % | 80 % |
| Hitzeschutz, *Hitzeschutzposition* 30 % | 30 % (das Maximum begrenzt nur nach oben) |
| der Zeitplan schließt den Rollladen (Nacht, 0 %) | 0 %: Schließen wird nie begrenzt |
| du ziehst an der Karte oder drückst Öffnen an der Cover-Entität | 100 %: von Hand kann er weiter fahren |
| die Aktion `set_lock` mit `force_open` | 100 %: ein ausdrücklicher Befehl |
| ein geöffneter Türkontakt mit *Aussperrschutz-Position* 100 % | 100 %: Sicherheit geht vor |
| ein gekippter Fensterkontakt mit *Lüftungsposition* 90 % | 80 %: Komfort bleibt innerhalb des Maximums |
| Sturm | 0 %: unter 100 % schließt der Rollladen bei Sturm, da es keinen sicheren offenen Endpunkt gibt |

### Minimale Position, Nachtposition und Spalt bei Hitze {#minimum-position-night-position-and-the-slit-in-the-heat}

Drei Wege, damit ein Rollladen nicht ganz schließt. Home Assistant zeigt eine Abdeckung nur bei 0 % als
*geschlossen* an, ein Rollladen mit einem Minimum ist also nie *geschlossen* (siehe [FAQ](faq.md#why-does-the-shutter-never-show-closed)).

**Minimale Position.** `cover.bedroom` hat eine *Minimale Position* von 25 %: Ein Spalt bleibt offen, für etwas
Licht und für die Katze auf der Fensterbank.

| Was eine Position anfordert | Ergebnis |
|---|---|
| der Zeitplan, Nacht (0 %) | 25 % |
| *Schließen über* erreicht oder Hitzeschutz mit 0 % | 25 % |
| der Morgenspalt | 25 %: Das Minimum ist der echte Spalt, statt des Spalts des Moduls |
| Hitzeschutz, *Hitzeschutzposition* 30 % | 30 %: Das Minimum begrenzt nur nach unten |
| ein Türkontakt mit *Aussperrschutz-Position* 100 % | 100 %: Sicherheit geht vor |
| Sie ziehen in der Karte oder drücken Schließen | 0 %: Von Hand geht es weiter |
| die Aktion `set_lock` mit `force_closed` | 0 %: ein ausdrücklicher Befehl |
| Sturm | 0 % oder 100 %: Bei Sturm sind nur die Endpunkte sicher, das Minimum gilt nicht |
| Frost | wird nicht bewegt |

Bei einer *Maximalen Position* von 20 % und einer *Minimalen Position* von 25 % gewinnt das Maximum (20 %). Das
Formular lehnt diese Kombination ab; das Maximum über seine Entität unter das Minimum zu senken, wird akzeptiert
und ergibt dasselbe.

**Nachtposition.** Der Zeitplan fährt nachts auf eine Position, statt zu schließen: *Nachtposition* 25 % (oder
*Nacht-Spalt* an, dann zählt der Prozentwert nicht). Der Hitzeschutz darf tagsüber weiterhin ganz schließen. Der
Wintermodus (*den ganzen Tag zu*) und *Schließen unter* bleiben geschlossen. Mit einer *Minimalen Position* fährt
die Nacht auf den höheren der beiden Werte.

| Einstellungen | Nacht | Hitzeschutz am Tag |
|---|---|---|
| Standard | geschlossen | wie eingestellt |
| *Nachtposition* 25 % | zuerst ganz zu, dann 25 % | wie eingestellt, darf ganz schließen |
| *Nacht-Spalt* an | zuerst ganz zu, dann Spalt | wie eingestellt |
| *Minimale Position* 25 % | zuerst ganz zu, dann 25 % | ebenfalls nicht unter 25 % |

*Zuerst ganz zu:* Fährt die Nachtphase auf eine Position über 0 %, schließt der Rollladen zuerst ganz, wartet, bis
die Abdeckung angekommen ist, und fährt dann an seine Position. So korrigiert das Modul jede Nacht am unteren
Endpunkt seine Positionsschätzung. Der Rollladen fährt direkt an seine Position, wenn ein Tür- oder Fensterkontakt
ihn oben hält (Aussperrschutz, Lüftung), wenn er schon dort ist, sowie bei Frost, einer manuellen Pause oder einer
Sperre.

**Spalt bei Hitze.** *Hitze: geschlossen bedeutet* = *Spalt* schickt *Schließen über* und eine
*Hitzeschutzposition* von 0 % in die Spaltstellung (Endleiste auf der Fensterbank, Schlitze offen). Eine
*Hitzeschutzposition* über 0 %, die Kältegrenze, der Wintermodus, die Nacht und der Blendschutz ändern sich nicht.
Mit einer *Minimalen Position* über 0 wird aus dem Spalt das Minimum.

### Beschattungstiefe und Raumgeometrie {#shading-depth-and-room-geometry}

Hitze- und Blendschutz fahren normalerweise auf eine feste Position (*Hitzeschutzposition*, *Blendschutzposition*).
Mit drei Raummaßen fahren sie nur so weit herunter wie nötig. Das Wohnzimmer: Das Glas beginnt 90 cm über dem Boden
(*Fensterunterkante über dem Boden* 90), ist 150 cm hoch (*Fensterhöhe* 150), und direkte Sonne darf 2 m in den Raum
scheinen (*Sonne in den Raum* 2), zum Beispiel bis zum Sofa. Die *Hitzeschutzposition* beträgt 30 %. Für ein Südfenster
mit der Sonne direkt davor:

| Sonnenstand | Position, die die Sonne innerhalb von 2 m hält | Verwendet (abgerundet auf 10 %, mindestens 30 %) |
|---|---|---|
| 25° | 2 % | 30 % |
| 30° | 17 % | 30 % |
| 40° | 52 % | 50 % |
| 45° | 73 % | 70 % |
| 50° | 99 % | 90 % |
| 55° | 100 % | 100 % (der Rollladen bleibt offen) |

Sonne, die schräg einfällt, legt einen längeren Weg zum Boden zurück: Bei einem Sonnenstand von 40° mit der Sonne 45° seitlich
beträgt die Position 98 %, verwendet 90 %. Die Position ändert sich höchstens einmal alle 15 Minuten. Die Formel steht unter
[Funktionsweise](how-it-works.md#heat-protection).

### Horizontprofil {#horizon-profile}

Gebäude und Bäume blockieren eine tief stehende Sonne in unterschiedlichen Höhen je Richtung. Drücke an einem klaren Abend, wenn die Sonne
hinter einem Hindernis verschwindet, während Hitze- oder Blendschutz den Rollladen unten hält, die Schaltfläche *Sonne
hat das Fenster verlassen*. Die Sonnenrichtung und ihr Sonnenstand (plus 0,1°) werden als Punkt gespeichert. Angenommen, du nimmst
an zwei Abenden zwei Punkte auf: Richtung 200° bei einem Sonnenstand von 25,0° (ein hoher Baum) und Richtung 230° bei 12,0° (ein
niedrigeres Dach). *Niedrigster Sonnenstand* ist 0°:

| Sonnenrichtung | Verwendeter Horizont | Warum |
|---|---|---|
| 184° | keiner (0°) | mehr als 15° vor dem ersten Punkt |
| 185° | 25,0° | der erste Punkt gilt 15° vor sich selbst |
| 200° | 25,0° | der Punkt selbst |
| 215° | 18,5° | auf halbem Weg zwischen den zwei Punkten: 25 − (25 − 12) × 15 / 30 |
| 230° bis 245° | 12,0° | der letzte Punkt gilt 15° weiter |
| 246° | keiner (0°) | mehr als 15° nach dem letzten Punkt |

Der jeweils höhere Wert von Horizont und *Niedrigster Sonnenstand* zählt: Bei einem *Niedrigsten Sonnenstand* von 15° muss die Sonne in
Richtung 235° über 15° stehen, nicht 12°. Ein neuer Punkt innerhalb von 3° Richtung zu einem bestehenden Punkt ersetzt
diesen. *Neu konfigurieren → Horizont* zeigt die Tabelle, um dies anzupassen.
