<!-- source: 6161fc708e6a -->
# Lovelace-Karte {#lovelace-card}

Die Integration bringt eine Karte mit und fügt sie jedem Dashboard hinzu: Es muss keine Ressource hinzugefügt werden. Wähle **Smart Shutter** in der Kartenauswahl oder füge sie in YAML hinzu.

![Ein Rollladen](images/card-light.png)

## Ein Rollladen {#one-shutter}

```yaml
type: custom:smart-shutter-card
device_id: <das Gerät des Rollladens>
```

Um die Karte in YAML zu verwenden, kopiere das *Gerät* des Rollladens aus der Adresse der Geräteseite oder wähle es im Karten-Editor aus.

- **Zeichnung:** der Rollladen an seiner realen (kalibrierten) Position. Ziehe den blauen Griff an der Endleiste nach oben oder unten: Eine Schattenleiste zeigt das Ziel an, Loslassen fährt den Rollladen dorthin. Nur der Griff bewegt den Rollladen, sodass das Scrollen über die Zeichnung auf einem Smartphone nichts bewirkt. Dies zählt als manuelle Aktion, sodass die automatische Steuerung pausiert (siehe *Manuelle Bedienung*). Bei Sturm springt das Ziel auf ganz offen oder ganz geschlossen.
- **Tastatur:** Zeichnung fokussieren; ↑/↓ 5 %, Bild auf/ab 25 %, Pos 1 offen, Ende geschlossen, Eingabetaste zum Fahren, Esc zum Abbrechen.
- **Lamellen:** Zwischen den Lamellen scheint Licht durch, solange der Rollladen nicht ganz geschlossen ist, auch in der Spaltstellung (Endleiste auf der Fensterbank, Schlitze offen); erst bei ganz geschlossen werden sie zusammengepresst.

    ![Die Spaltstellung](images/card-slit.png)

- **Der Blick durch das Fenster:** eine gezeichnete Landschaft hinter dem Rollladen mit dem realen Licht (Nacht mit Sternen, Dämmerung, Tag), dem Wetter (Wolken, Regen, Schnee, Nebel, Blitz), der Sonne und dem Mond (mit seiner Mondphase) an ihrer Position, wie durch dieses Fenster gesehen, dem Laub der Jahreszeit und Bäumen, die sich im Wind wiegen (stärker bei Sturm). Ganz geschlossen sieht man nichts; sonst ist der Blick durch die Schlitze und unter der Endleiste sichtbar. Bei reduzierter Bewegung (Reduced Motion) steht alles still.
    - **Pro Fenster:** Jede Fensterrichtung hat eine eigene Landschaft, der Himmel ist auf der Sonnenseite heller und wärmer, und ein gepunkteter Bogen zeigt die heutige Sonnenbahn von Ost nach West, soweit dieses Fenster sie sieht (ein Nordfenster sieht im Winter keine).
    - **Wolken passend zum Licht:** Die Wolkenmenge folgt dem Bewölkungsgrad. Tagsüber zählt das gemessene Licht (PV-Leistung oder Lichtsensoren oder der eigene Fassaden-Lichtsensor des Fensters) dreimal so viel wie die Wetter-Entität, die für ein großes Gebiet meldet. Eine sichtbare Sonne, die nicht hell ist, hat eine graue Wolke vor sich; wenn die Sonne kurz durchbricht, schiebt sich die Wolke zur Seite.

| Sommertag | Herbststurm | Vollmond | Schnee |
|---|---|---|---|
| ![Sommer](images/card-view-summer.png) | ![Sturm](images/card-view-storm.png) | ![Nacht](images/card-view-night.png) | ![Schnee](images/card-view-snow.png) |

- **Maximale Position:** eine orangefarbene Markierung links am Fenster, wenn sie unter 100 % liegt.
- **Minimale Position:** eine orangefarbene Markierung links am Fenster, wenn sie über 0 % liegt.

    ![Die minimale Position](images/card-minimum.png)

- **Tasten:** Auf, Stopp, Zu.
- **Status:** Position, warum der Rollladen dort steht, wo er steht (Sonne, Zeitplan, Ausschlafen, manuell bis …, Sturm, Frost, Winter, Tür offen, Fenster gekippt) und die nächsten beiden Aktionen des Zeitplans. **Warum?** klappt auf, was jede Regel vorschlug, wobei die entscheidende Regel fett gedruckt ist: *Blendschutz: höchstens 40 % (Sonnenfaktor 100 % ≥ 55 %)*, *Hitzeschutz: nicht warm (9,5 °C < 22 °C)* (Temperaturen in deinem Einheitensystem, z. B. *49.1 °F < 71.6 °F*), *Fenster- und Türkontakte: mindestens 100 % (offen)*.
- **Schalter und Tasten:** *Automatisch* und *Ausschlafen*; *Fortsetzen* während einer manuellen Pause; *Die Sonne hat das Fenster verlassen*, solange die Sonne den Rollladen durch Hitze- oder Blendschutz abgesenkt hat (erfasst einen Punkt des Fensterhorizonts).

Unter 360 px Breite wandert der Status unter die Zeichnung.

![Ziehen](images/card-drag.png) ![Schmal, auf Niederländisch](images/card-narrow.png)

## Jalousien {#venetian-blinds}

Eine Jalousie (experimentell) wird mit einzelnen Lamellen gezeichnet, offen oder geschlossen: aus der Lamellenposition,
wenn die Abdeckung eine hat, sonst offen nach der kurzen Fahrt, die sie öffnet. Die Karte zeigt die Lamellen; sie bedient
sie nicht.

| Lamellen offen | Lamellen geschlossen |
|---|---|
| ![Offene Lamellen](images/card-blind-open.png) | ![Geschlossene Lamellen](images/card-blind-closed.png) |

## Alle Rollläden {#all-shutters}

Wähle den **Basis-Controller** als Gerät: eine Kachel pro Rollladen mit einer kleinen Zeichnung, seiner Position und dem Grund sowie Auf/Stopp/Zu. Antippen einer Kachel öffnet den Dialog des Rollladens. *Ausschlafen (alle)* und die Sturm- und Frostwarnungen stehen oben.

```yaml
type: custom:smart-shutter-card
device_id: <das Gerät des Basis-Controllers>
```

![Alle Rollläden](images/card-overview.png)

## Sprache {#language}

| Option | Bedeutung |
|---|---|
| Karte `language: en`, `nl`, `de`, `fr`, `es`, `pt`, `it`, `zh-Hans`, `ko`, `ja` oder `th` | diese Karte in dieser Sprache |
| keine | *Konfigurieren → Sprache* der Integration; bei *Systemsprache* die Sprache deines Profils |

```yaml
type: custom:smart-shutter-card
device_id: <das Gerät des Rollladens>
language: de
```

Eine Regionsvariante verwendet den nächstgelegenen Satz (`pt-BR` → Portugiesisch, `zh-Hant` → Vereinfachtes Chinesisch, `de-CH` → Deutsch); jede andere Sprache zeigt Englisch.

Die Spracheinstellung der Integration bestimmt auch die Namen ihrer Entitäten. Einstellungsseiten und Zustandswerte in den Standardkarten von Home Assistant folgen immer der Sprache deines Profils.

## Dunkles Design {#dark-theme}

![Dunkel](images/card-dark.png)
