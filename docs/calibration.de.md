<!-- source: 45b718bea4ad -->
# Kalibrieren {#calibration}

## Warum {#why}

Die meisten Rollladenmodule kennen nur die Laufzeit zwischen den Endpunkten. Bei „50 %“ sind sie die Hälfte dieser Zeit gelaufen, aber der Rollladen steht dann aus drei Gründen **tiefer** als auf halber Höhe:

1. **Die Rolle wächst.** Mit jeder Umdrehung wickelt sich mehr Lamellenhöhe auf, da die Rolle dicker wird. Daher bewegt sich der Rollladen anfangs langsam und später schneller.
2. **Lamellenspalten.** Aus der geschlossenen Position zieht der erste Teil der Fahrt nur die Lamellen auseinander (Licht durch die Spalten), bevor sich die Endleiste von der Fensterbank löst.
3. **Richtung.** Wenn der Motor aufwärts langsamer ist als abwärts, befindet sich dieselbe Modulposition in jeder Richtung auf einer anderen Höhe.

Nach der Kalibrierung zeigen die Cover-Entität und die Karte der Integration die **tatsächliche** Position (die Höhe der Öffnung unter der Endleiste, als Anteil des Fensters), und eine Zielposition von 50 % endet aus beiden Richtungen auf halber Höhe. Ganz geöffnet und ganz geschlossen nutzen immer die eigenen Endpunkte des Moduls (seine Endschalter): Die Integration sendet den Öffnen- oder Schließen-Befehl des Moduls (die Pfeile), nicht Position 100 oder 0, sodass das Modul läuft, bis es an seinem Endpunkt stoppt, selbst wenn seine eigene Laufzeitschätzung abgewichen ist.

## Zwei Wege {#two-ways}

*Neu konfigurieren → Kalibrieren* beim Rollladen bietet:

- **Assistent:** bewegt den Rollladen und fragt nach Messwerten (siehe unten).
- **Tabelle bearbeiten:** bearbeite die gemessenen Punkte selbst (siehe [Tabelle bearbeiten](#edit-the-table)).

![Calibrate menu with Assistant and Edit table](images/ha-cal-menu.png)

## Der Assistent {#the-assistant}

Für eine [Jalousie](configuration.md#venetian-blinds) überspringt der Assistent Schritt 3: Es gibt weder Anhebepunkt
noch Spalt, und die Tabelle hat keine Spaltfelder.

*Neu konfigurieren → Kalibrieren → Assistent* beim Rollladen. Halte ein Maßband bereit. Die automatische Steuerung dieses Rollladens ist pausiert, während der Assistent läuft. Bei Sturm läuft er nicht.

![Assistant start asking for the window height](images/ha-cal-start.png)

1. **Fensterhöhe** in cm oder in Zoll bei US-amerikanischen Einheiten (oder lass das Feld leer und gib Öffnungen in % des Fensters an). Die Öffnungen werden anschließend in derselben Einheit gemessen, bei Zoll auf einen viertel Zoll genau.
2. Der Rollladen **schließt**.
3. **Anhebepunkt:** Der Rollladen fährt in Schritten von 2 % nach oben und fragt *Hat sich die Endleiste von der Fensterbank gelöst?*, bis du mit Ja bestätigst. Der Schritt davor ist der **Spalt**: alle Spalten offen, Endleiste liegt noch auf der Fensterbank.

    ![Confirming that the bottom bar has lifted](images/ha-cal-lift.png)

4. **Vier Punkte aufwärts**, verteilt über den Verfahrweg oberhalb des Anhebepunkts. Miss bei jedem Punkt die Öffnung unter der Endleiste.

    ![Measuring an opening at a calibration point](images/ha-cal-measure.png)

5. Der Rollladen **öffnet ganz**, danach werden dieselben Punkte **abwärts** gemessen.
6. **Ergebnis:** die Modulposition für 50 % in jeder Richtung und wie gut das Modell passt. Ein Unterschied von mehr als etwa 5 % zwischen den Richtungen bedeutet, dass der Motor in einer Richtung schneller ist.

Mit einem **Motorleistungssensor** erkennt der Assistent, wann der Motor stoppt; ohne Sensor misst er zuerst die **Laufzeit** (ganz öffnen, dann ganz schließen) und wartet bei jeder Fahrt die erwartete Zeit ab. Während des Wartens fragt er das Modul zudem alle 5 Sekunden nach seiner Position, sodass auch bei einem Modul, das sich nicht von selbst meldet, das Erreichen der Position erkannt wird und der Assistent fortfährt, sobald die Position vorliegt.

### Rechenbeispiel {#worked-example}

Das Fenster von `cover.living_room` ist 150 cm hoch. Der Assistent schließt den Rollladen und hebt ihn in Schritten von 2 % an. Bei 34 % hat sich die Endleiste von der Fensterbank gelöst, der Anhebepunkt liegt also bei 34 % und der **Spalt** ist der Schritt davor: 32 %. Die vier Punkte aufwärts sind über den Verfahrweg oberhalb des Anhebepunkts (66 %) verteilt, bei 15, 40, 65 und 90 % davon: Modulpositionen 44, 60, 77 und 93. An jedem Punkt misst du die Öffnung unter der Endleiste, zum Beispiel 18 cm bei 44 %, was du als 18 (cm) eingibst, etwa 12 % des Fensters. Abwärts werden dieselben Positionen erneut gemessen. Das Ergebnis könnte beispielsweise lauten: *50 % wird auf Modulposition 66 aufwärts und 71 abwärts erreicht*. Eine Zielposition von 50 % sendet dann 66, wenn der Rollladen von unten kommt, und 71, wenn er von oben kommt.

**Das Ergebnis interpretieren.** Ein Unterschied von etwa 2 % oder weniger zwischen den Richtungen: gleich schnell. Mehr als 5 %: Der Motor ist in einer Richtung langsamer, und das Modell gleicht das aus; prüfe die angezeigte Anpassung pro Richtung. Die Anpassung ist gut, wenn sie innerhalb von 3 % des Fensters bleibt.

**Kalibrierungspunkt hinzufügen** fährt den Rollladen von geschlossen (↑) oder von offen (↓) zu einer frei gewählten Modulposition und fragt nach der Öffnung. Nutze dies, um eine Kurve zu verbessern, ohne alles erneut zu messen.

## Tabelle bearbeiten {#edit-the-table}

*Neu konfigurieren → Kalibrieren → Tabelle bearbeiten* zeigt die gespeicherten Punkte als Liste von Zeilen, bereit zum Bearbeiten, Erweitern oder Entfernen. Nutze dies, um einen einzelnen Wert zu korrigieren, zuvor gemessene Werte einzugeben oder einem identischen Fenster dieselbe Kalibrierung zuzuweisen.

![Calibration points in the table](images/ha-cal-table.png)

| Modulposition (%) | Aufwärts: Öffnung (%) | Abwärts: Öffnung (%) |
|---|---|---|
| 34 | 9 | 1 |
| 53 | 30 | 22 |
| 73 | 60 | 53 |
| 92 | 90 | 86 |

- **Modulposition:** die vom Modul gemeldete Position (sie folgt der Laufzeit).
- **Aufwärts / abwärts:** die Öffnung unter der Endleiste in % des Fensters, gemessen wenn der Rollladen von unten (aufwärts) oder von oben (abwärts) kam. Eine Zelle darf leer bleiben.
- **Spalt aufwärts / Spalt abwärts:** die Modulposition bei geöffneten Lamellenspalten und noch auf der Fensterbank liegender Endleiste (optional).

Werte werden beim *Absenden* geprüft:

| Meldung | Bedeutung |
|---|---|
| Modulposition außerhalb des Bereichs / doppelt | Eine Modulposition muss zwischen 1 und 99 liegen und darf nur einmal vorkommen |
| Öffnung außerhalb des Bereichs | Eine Öffnung muss zwischen 0 und 100 (%) liegen |
| Zu wenige Punkte | Mindestens eine Richtung benötigt zwei Punkte |
| Öffnung sinkt | In einer Richtung darf die Öffnung nicht abnehmen, während die Modulposition steigt |

Mindestens eine Richtung benötigt zwei Punkte; eine Richtung mit weniger Punkten verwendet die andere. Pro Richtung darf die Öffnung nicht sinken, während die Modulposition steigt. Nach dem *Absenden* siehst du das Ergebnis (die Modulposition für 50 % und die Anpassung pro Richtung); ein erneutes *Absenden* speichert die Kalibrierung.

## Rollläden, die nie einen Endpunkt erreichen {#shutters-that-never-reach-an-end}

Das Modul korrigiert seine Positionsschätzung nur an einem Endschalter, und die Kalibrierung bildet reale
Positionen auf Modulpositionen ab: Ein Fehler in der Schätzung verschiebt den Rollladen um denselben Betrag. Ein
Rollladen, der jeden Tag einen Endpunkt anfährt (nachts geschlossen, tagsüber offen), bleibt genau. Eine *Minimale
Position* und eine *Maximale Position* zusammen können beide Besuche verhindern, zum Beispiel 25 % und 80 %. Wie
schnell ein Modul abweicht, hängt vom Modul ab; das wird hier nicht gemessen.

Die Integration zählt deshalb pro Rollladen die Fahrten ohne Endpunkt (`moves_since_end` in den Attributen des
Sensors *Grund*). Nach *Referenzfahrt nach* Fahrten (Standard 4, 0 = nie) fährt die nächste Fahrt zuerst zu einem
Endpunkt und dann an ihre Position:

| Einstellungen | Was passiert |
|---|---|
| Minimum 0 %, Maximum 100 % | nichts: nachts wird jeden Tag ganz geschlossen, die Zählung beginnt täglich neu |
| Minimum 25 %, Maximum 100 % | nachts zuerst ganz zu, morgens ganz offen; jeden Tag beide Endpunkte. An einem Tag mit vielen Hitzeschutzfahrten geht die fünfte Fahrt zuerst über den nächsten Endpunkt |
| Minimum 25 %, Maximum 80 % | jede Nacht 80 → 0 → 25 % (zuerst ganz zu), die Zählung beginnt also täglich neu; der offene Endpunkt wird nie benutzt |
| Minimum 25 %, Maximum 80 %, Türkontakt offen | der geschlossene Endpunkt ist nicht erlaubt und der offene ist ausgeschlossen: kein Umweg, bis die Tür zu ist |

Eine Abdeckung ohne Öffnen und Schließen macht denselben Umweg mit `set_cover_position` 0 oder 100; das kann
nicht belegen, dass der Endschalter erreicht wurde. Eine Abdeckung, die schon den anzufahrenden Endpunkt meldet,
wird nicht erneut dorthin geschickt.

## Das Modell {#the-model}

Pro Richtung ergibt sich die tatsächliche Öffnung `o` aus der Modulposition `m` als begrenzte quadratische Funktion, `o = a·m + b·m² − c`, angepasst an deine Punkte (die Rolle wächst mit jeder Umdrehung linear; `c` ist der Spaltenbereich). Wenn dies nicht innerhalb von 3 % des Fensters passt, wird stattdessen eine glatte monotone Kurve durch die Punkte verwendet. Der Sensor *Kalibrierung* zeigt das Modell und die Anpassung pro Richtung an.

Um eine tatsächliche Position anzufahren, invertiert die Integration die Kurve der Richtung, in die sich der Rollladen bewegen wird, und wählt die nächste ganzzahlige Modulposition. Sie merkt sich diesen Befehl: Solange das Modul auf dieser Position bleibt (innerhalb von 1), zeigt der Rollladen die gesendete tatsächliche Position an, auch nach einem Neustart. Wird der Rollladen an eine andere Position gefahren, folgt die tatsächliche Position der Kurve der Bewegungsrichtung; eine Bewegung von weniger als 3 Modulpunkten ändert die Richtung nicht.
