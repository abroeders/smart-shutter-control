<!-- source: a0b4bfb5f3ce -->
# Installation {#installation}

## Voraussetzungen {#requirements}

- Home Assistant 2026.3 oder neuer.
- Rollläden als `cover`-Entitäten, die **auf eine Position gesetzt werden können** (zum Beispiel Z-Wave-, Zigbee- oder Shelly-Rollladenmodule). Die Integration kommuniziert nicht selbst mit der Hardware; sie bewegt diese Covers.
- Ein Außentemperatursensor.
- Empfohlen: ein oder mehrere PV-Leistungssensoren oder Außenlichtsensoren (Lux), um zu erkennen, ob die Sonne wirklich scheint (eine Art, nicht beides; siehe [Einstellungen](configuration.md)), ein Windgeschwindigkeits- oder Windböensensor (Sturm) und ein Leistungssensor an jedem Rollladenmodul (Kalibrierung und Erkennung manueller Bedienung). Optional ein Lichtsensor an einem Fenster, der allein für diesen Rollladen bestimmt, ob es sonnig ist.

## Über den Marketplace installieren (Home Assistant 2026.11 und neuer) {#install-from-the-marketplace-home-assistant-202611-and-later}

Smart Shutter Control ist im eigenen Katalog des Marketplace enthalten.

1. *Einstellungen → Marketplace*, nach **Smart Shutter Control** suchen.
2. Öffnen und **Installieren** wählen, die Version prüfen, **Installieren**.
3. Home Assistant neu starten.

Der Marketplace erfordert ein verknüpftes GitHub-Konto (beim ersten Mal wird danach gefragt).

## Mit HACS installieren (Home Assistant 2026.3 bis 2026.10) {#install-with-hacs-home-assistant-20263-to-202610}

1. HACS → nach **Smart Shutter Control** suchen (Kategorie *Integration*), *Herunterladen*.
2. Home Assistant neu starten.

Manuelle Installation: Kopiere `custom_components/smart_shutter_control` in dein Verzeichnis `config/custom_components/` und starte neu.

## Basis-Controller hinzufügen {#add-the-base-controller}

*Einstellungen → Geräte & Dienste → Integration hinzufügen → Smart Shutter Control.*

![Smart Shutter Control in der Suche bei Integration hinzufügen](images/ha-install-search.png)

1. **Name**, zum Beispiel *Haus*.

    ![Den Basis-Controller benennen](images/ha-install-name.png)

2. **Quellen** (siehe [Einstellungen](configuration.md#sources)): Außentemperatur (erforderlich), Wetter, Windgeschwindigkeits- und Windböensensor sowie die Sonnenquelle: *PV-Leistung* (PV-Leistungssensoren, PV-Spitzenleistung), *Lichtsensoren (Lux)* (Lichtsensoren, der Grenzwert „Sonnig ab“) oder *Keine*. Eine zweite Seite zeigt nur die Felder der gewählten Sonnenquelle.

    ![Quellen-Formular des Basis-Controllers](images/ha-install-sources.png)

Der Basis-Controller ist ein eigenes Gerät. Er enthält die Einstellungen, die für alle Rollläden gemeinsam gelten.

## Rollläden hinzufügen {#add-the-shutters}

Auf der Seite der Integration: **Rollladen oder Jalousie hinzufügen** (einmal pro Rollladen).

![Formular Rollladen oder Jalousie hinzufügen](images/ha-install-shutter.png)

1. **Rollladen**: die bestehende Cover-Entität; sie muss das Einstellen einer Position unterstützen. Jedes Cover kann einen Controller haben.
2. **Fensterrichtung** in Grad: 0 = Norden, 90 = Osten, 180 = Süden, 270 = Westen. Eine flach an die Scheibe gehaltene Kompass-App, nach außen gerichtet, liefert diesen Wert auf wenige Grad genau. Ein Fenster nach Südwesten hat 225°, eines etwas westlich von Süden 200° (weitere Beispiele unter [Einstellungen](configuration.md#window-direction-tilt-and-sun-elevations)).
3. Die übrigen Felder haben sinnvolle Standardwerte; siehe [Einstellungen](configuration.md#a-shutter).

Jeder Rollladen wird zu einem Gerät unter dem Basis-Controller mit eigenen Entitäten, darunter eine neue Cover-Entität. Verwende diese in Dashboards und Automationen: Sie zeigt und akzeptiert reale (kalibrierte) Positionen, und Befehle an sie gelten sofort als manuell. Fahrten über einen Wandschalter oder die eigene App des Moduls werden ebenfalls erkannt.

## Danach {#then}

- [Kalibriere](calibration.md) jeden Rollladen, damit Positionen reale Positionen sind.
- Überprüfe den [Basis-Zeitplan](configuration.md#schedule) (Morgen- und Abendzeiten).
- Füge die [Karte](card.md) einem Dashboard hinzu.
- Schalte Automationen ab, die diese Rollläden bereits steuern, da sie sonst gegeneinander arbeiten. Stellst du schrittweise einen Rollladen nach dem anderen um? Schalte den Schalter *Automatische Steuerung* für die Rollläden aus, die deine Automationen noch steuern.
- Rechne mit einer **Lernphase**: In den ersten Wochen lernt die Integration, wie viel Sonne deine PV-Module oder Lichtsensoren bei klarem Himmel sehen (siehe [Lernen](how-it-works.md#learning-the-first-weeks)). Bis dahin schätzt sie anhand der *PV-Spitzenleistung* und des Wetters; trage die Spitzenleistung der Module daher korrekt ein.

## Aktualisieren und entfernen {#update-and-remove}

- Aktualisieren: Der Marketplace (oder HACS) zeigt die neue Version unter *Einstellungen → Updates*; installiere sie und starte neu. Lade nach einem Update den Browser neu, damit die neue Karte verwendet wird.
- Entfernen: *Einstellungen → Geräte & Dienste → Smart Shutter Control → ⋮ → Löschen*. Deine Covers bleiben unverändert.
