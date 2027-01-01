<!-- source: 56ddeee7bd0c -->
# Häufige Fragen und Fehlerbehebung {#faq-and-troubleshooting}

## Häufig gestellte Fragen {#faq}

**Ersetzt es die eigene Steuerung meiner Rollladenmodule?**
Nein. Es bewegt deine vorhandenen Cover-Entitäten. Wandschalter und Fernbedienungen funktionieren weiterhin; die Integration bemerkt dies und pausiert (siehe [manuelle Bedienung](how-it-works.md#manual-operation)).

**Brauche ich PV-Module?**
Nein. Wähle stattdessen Lichtsensoren (Lux) als Sonnenquelle oder Keine: Dann nutzt die Integration die Wetter-Entität und ansonsten nur die Geometrie (der Hitzeschutz wird dann aktiv, sobald die Sonne auf dem Fenster steht und es warm ist).

**Welcher Lichtsensor funktioniert gut?**
Einer, der direktes Sonnenlicht misst: 50 000–100 000 lx. Viele Bewegungsmelder stoppen bei wenigen tausend Lux; die Quellenseite zeigt den höchsten Wert jedes Sensors der letzten 30 Tage und warnt, wenn er wahrscheinlich sättigt.

**Muss ich kalibrieren?**
Nein, aber ohne Kalibrierung bedeutet 50 % die Hälfte der Fahrzeit, was meist deutlich unter der halben Fensterhöhe liegt, und der Spalt nutzt eine feste Modulposition (20 %).

**Kann ein einzelner Rollladen andere Zeiten haben?**
Ja: *Neu konfigurieren → Zeitplan-Überschreibungen*. Alles, was du auf *Erben* belässt, folgt dem Basis-Zeitplan.

**Wie verhindere ich, dass die Integration einen Rollladen bewegt?**
Schalte seinen Schalter *Automatische Steuerung* aus.

**Kann ich es in Automationen verwenden?**
Ja. Verwende die Cover-Entität des Rollladens der Integration (ihre Fahrten zählen als manuell), die Schalter *Automatische Steuerung* und *Ausschlafen* sowie die Taste *Automatische Steuerung fortsetzen*.

**Wie schließe ich alle Rollläden bei einer Hagelwarnung oder lasse sie in Ruhe, während ich Fenster putze?**
Sperre sie aus einer Automation mit der Aktion `smart_shutter_control.set_lock`: *Schließen erzwingen* für eine gewisse Zeit, *Öffnen erzwingen* oder *Halten*, um sie dort zu lassen, wo sie stehen. Sturm und Frost haben weiterhin Vorrang, und eine offene Tür hebt einen geschlossenen Rollladen weiterhin an. Siehe [Aktionen](actions.md).

**Wie ermittle ich meine Fensterrichtung?**
Halte eine Kompass-App flach an die Glasscheibe, mit der Oberkante nach außen aus dem Fenster gerichtet: Der abgelesene Wert ist die Richtung. Süden ist 180°, Westen 270°. Ein Fenster, das 20° westlich von Süden ausgerichtet ist, hat 200°. Bei einem falschen Wert steht die Sonne zur falschen Tageszeit am Fenster: Überprüfe den Binärsensor *Sonne am Fenster* am Mittag (Süden) oder am Abend (Westen). Mehr dazu unter [Einstellungen](configuration.md#window-direction-tilt-and-sun-elevations).

**Was ist der Unterschied zwischen *Maximale Position* und *Offen-Position*?**
*Offen-Position* ist das, was der Zeitplan in der Tagesphase anfordert. *Maximale Position* begrenzt jedes automatische Ziel (außer das Schließen). Bei einer *Offen-Position* von 100 % und einer *Maximale Position* von 80 % öffnet der Rollladen bis 80 %; bei einer *Offen-Position* von 60 % und einem Maximum von 80 % bis 60 %. Siehe [Maximale Position](configuration.md#maximum-position).

**Zwei Regeln widersprechen sich. Welche gewinnt?**
Diejenige mit der niedrigeren Prioritätsnummer, mit der Ausnahme, dass Hitze- und Blendschutz nur absenken und die niedrigste Position gewinnt. Sturm, Frost, Sperre, Temperaturgrenzen und manuelle Pause gehen vor. Siehe [Welche Regel gewinnt](how-it-works.md#which-rule-wins-examples).

**Ich habe einen Wert in den Einstellungen des Rollladens geändert, aber es tut sich nichts.**
Die maximale Position, die Positionen für Hitze- und Blendschutz, *Blendschutz ab* und die Schalter *Hitzeschutz* und *Blendschutz* sind ebenfalls Entitäten. Sobald du die Entität geändert hast, bleibt dieser Wert erhalten. Ändere ihn an der Entität (siehe [Entitäten](entities.md#each-shutter)).

**Ausschlafen: Was bewirkt das?**
Der Schalter *Ausschlafen* hält den Rollladen in den kommenden Phasen Spalt und Tag geschlossen, bis *Ausschlafen bis* (z. B. 09:00) oder bis zu einer manuellen Aktion. Wird er heute nach 09:00 eingeschaltet, gilt er für morgen früh.

**Warum öffnet der Rollladen nicht ganz?**
Überprüfe die *Maximale Position* und die *Offen-Position* des Zeitplans. Die automatische Steuerung fährt nie über die maximale Position hinaus; von Hand ist das möglich.

<a id="why-does-the-shutter-never-show-closed"></a>
**Warum zeigt der Rollladen nie *geschlossen* an?**
Mit einer *Minimalen Position* (oder einer *Nachtposition* über 0 % oder *Nacht-Spalt*) hält der Rollladen vor 0 %,
und Home Assistant zeigt eine Abdeckung nur bei 0 % als *geschlossen* an. Eine Automation, die auf *geschlossen*
wartet, löst nie aus; nutzen Sie stattdessen die Position, zum Beispiel *aktuelle Position höchstens 25*.

**Warum fährt der Rollladen zuerst ganz herunter und dann ein Stück hoch?**
Das ist *zuerst ganz zu*: Schickt die Nachtphase den Rollladen auf eine Position über 0 %, schließt er zuerst ganz,
damit das Modul seine Positionsschätzung korrigiert. Nach *Referenzfahrt nach* Fahrten ohne Endpunkt passiert
dasselbe bei jeder Fahrt. Mit 0 wird das Zählen abgeschaltet (nachts wird weiterhin zuerst geschlossen). Siehe
[Rollläden, die nie einen Endpunkt erreichen](calibration.md#shutters-that-never-reach-an-end).

**Meine Rollläden sind an einem grauen Morgen wegen Blendschutz heruntergefahren. Warum?**
In den ersten Wochen hat die Integration die PV-Leistung bei klarem Himmel noch nicht für jeden Sonnenstand gelernt (Attribut `learned_days` des Sonnenfaktors liegt unter `learned_days_needed`) und verwendet eine grobe Kurve anhand der PV-Spitzenleistung. Stelle *Modulneigung* und *Modulausrichtung* deiner Module ein (Basis-Controller neu konfigurieren), damit diese Kurve passt; anfangs verhindert eine Wetter-Entität, die Bewölkung meldet, ebenfalls die Annahme greller Sonne. Wenn keine Wetter-Entität vorhanden ist, füge eine hinzu oder erhöhe *Blendschutz ab* für die ersten Wochen.

**Ich habe den Rollladen während der Fahrt gestoppt oder die Richtung umgekehrt, und er fuhr zurück. Warum?**
Seit #108 wird eine Richtungsumkehr während einer automatischen Fahrt als manuelle Bedienung erkannt. Ein Stoppen auf halbem Weg wird nur mit einem Motorleistungssensor erkannt; ohne einen solchen Sensor kann die Integration einen Stopp nicht von einem langsamen Modul unterscheiden und sendet ihre Position noch einmal. Drücke den Schalter erneut oder verwende danach die Taste *Automatische Steuerung fortsetzen*.

**Warum öffnete mein Rollladen 20 Minuten zu früh?**
Wahrscheinlich Urlaubsmodus: Bei eingeschaltetem Schalter *Urlaub* (siehe Binärsensor *Abwesend* und Decision Trace des Zeitplans, `shift_morning` und `shift_evening`) verschiebt sich jede Zeitplanzeit um bis zu *Urlaub: Zeitverschiebung bis zu* Minuten (standardmäßig 30), jeden Tag anders, damit das Haus bewohnt wirkt. Schalte *Urlaub* aus oder setze die Verschiebung auf 0 für exakte Zeiten. Siehe [Abwesend und Urlaub](how-it-works.md#away-and-holiday).

**Lernt die Integration? Wie lange dauert das?**
Ja. Sie lernt den Wert deiner PV-Leistung oder Lichtsensoren bei klarem Himmel pro Sonnenstand: etwa eine Woche für die Stände, die die Sonne derzeit täglich durchläuft, und die Stände einer anderen Jahreszeit in der jeweiligen Jahreszeit. Bis dahin schätzt sie. Siehe [Lernen](how-it-works.md#learning-the-first-weeks).

**Welche PV-Spitzenleistung gebe ich ein: die Module oder den Wechselrichter?**
Die Module: die Summe ihrer Wp-Angaben (20 × 400 Wp = 8 kWp), auch wenn der Wechselrichter für weniger ausgelegt ist, und für alle Systeme, deren PV-Sensoren du hinzugefügt hast. Ein zu niedriger Wert führt dazu, dass der Sonnenfaktor in den ersten Wochen zu leicht 100 % erreicht. Ändere dies unter *Neu konfigurieren* des Basis-Controllers.

**Es ist sonnig und die Sonne steht am Fenster, aber der Rollladen fährt nicht herunter. Warum?**
Hitzeschutz erfordert auch Wärme: eine Außentemperatur ab 22 °C oder eine Raumtemperatur ab 24 °C (oder eine Vorhersage für einen heißen Tag; solange niemand zu Hause ist, liegen beide Grenzen 3 °C niedriger). An einem sonnigen, aber kühlen Tag bleibt der Rollladen bewusst offen. Schalte für die blendende tiefstehende Sonne im Herbst und Winter den *Blendschutz* ein. Das Entscheidungsprotokoll (*Warum?* in der Karte) zeigt `too_cold` mit den entsprechenden Werten.

**In den Feiertagen meines Kalenders stehen Tage wie Muttertag.**
Ein Kalender aus einer Online-Agenda enthält oft auch Gedenktage neben gesetzlichen Feiertagen. *Konfigurieren → Feiertage*, zweiter Schritt: Deaktiviere die Tage, die für dich reguläre Arbeitstage sind.

**Mein Lichtsensor scheint bei wenigen tausend Lux zu stoppen.**
Viele Bewegungsmelder messen Licht nur bis zu einigen tausend Lux: Sie sind bei normalem Tageslicht voll ausgesteuert. Wenn du Lichtsensoren wählst, zeigt das Formular den Höchstwert jedes Sensors der letzten 30 Tage an und warnt, wenn einer unter 10 000 lx bleibt. Verwende einen Außensensor, der 50 000 lx oder mehr erreicht, oder wähle PV-Leistung.

**Welchen Windsensor sollte ich verwenden?**
Ein windgeschützt angebrachter Windmesser misst zu niedrig. Die Sturmseite zeigt die Höchstwerte der letzten 30 Tage an; lege die Grenzen anhand dieser Werte fest. Ein Böenwert eines Wetterdienstes ist oft repräsentativer.

**Die Rollläden öffnen oder schließen später als im Zeitplan angegeben. Warum?**
Bei aktiver [Helligkeitsgrenze](configuration.md#daylight-gate) wartet eine Änderung auf den Helligkeitswert. Der Sensor *Nächste Aktion* zeigt `light_gate`: `waiting` bedeutet, dass der Wert noch nicht erreicht ist. Der Rollladen fährt auf jeden Fall bei *Öffnen nicht nach* oder *Schließen nicht nach*.

**Kann ich die Helligkeitsgrenze ohne Lichtsensor nutzen?**
Nein. Die Tageslichtseiten bieten ihre Einstellungen nur mit einem Lichtsensor an, entweder dem des Basis-Controllers oder einem des Rollladens. Ohne Lichtsensor arbeitet der Zeitplan nach Uhrzeit und Sonne.

### Die Jalousie fährt nach dem Sonnenschutz ein Stück hoch {#the-blind-goes-up-a-little-after-sun-protection}

Das ist *Kurz hochfahren*, das die Lamellen einer Jalousie öffnet. Schalten Sie *Lamellen* aus, wenn sie
geschlossen bleiben sollen, setzen Sie die Dauer dieser Situation auf 0 oder wählen Sie eine kürzere. Siehe
[Jalousien](configuration.md#venetian-blinds).

### Die Lamellen öffnen sich an einem dunklen Morgen nicht {#the-slats-do-not-open-on-a-dark-morning}

*Dunkler Morgen* braucht die Helligkeitsgrenze mit einem Lichtsensor, einen Wert über 0 und die Jalousie an der
Position der Nacht. Nach einer manuellen Bedienung pausiert die Automatik zuerst. Eine kurze Fahrt gibt keinen
Schritt, nachdem die Jalousie hochgefahren ist.

### Kann ich bei Sturm eine Benachrichtigung bekommen? {#can-i-get-a-notification-in-a-storm}

Die Integration verschickt selbst keine Nachrichten. Verwende den Sturmsensor des Basis-Controllers in einer
Automation (deine Entität und Benachrichtigungsaktion heißen eventuell anders):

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
      message: "{{ 'Sturm: Rollläden und Jalousien fahren hoch' if trigger.id == 'storm' else 'Der Sturm ist vorbei' }}"
```

## Fehlerbehebung {#troubleshooting}

| Problem | Prüfung |
|---|---|
| Der Rollladen bewegt sich nicht | Sensor *Grund*: Aus (Schalter *Automatische Steuerung*), manuell (Taste *Automatische Steuerung fortsetzen*), Frost oder der Rollladen steht bereits auf dem Ziel |
| Er fährt nach dem Verstellen wieder zurück | *Nach einer manuellen Aktion* steht auf *Ignorieren*, oder es ist ein Sturm aktiv, oder es gilt eine Temperaturgrenze (*Schließen über* / *Schließen unter*): Diese gehen der manuellen Pause vor |
| Er fährt bei Wolken auf und ab | *Öffnen nach* erhöhen oder *Sonnig ab* verringern |
| Die tiefe Wintersonne scheint in den Raum | *Blendschutz* für diesen Rollladen einschalten; *Blendschutzposition* und *Blendschutz ab* einstellen |
| Der Hitzeschutz wird nie aktiv | Binärsensor *Sonne am Fenster* (Fensterrichtung, Sonnenstände); Sensor *Sonnenfaktor*; die Hitzegrenzen |
| Feiertage fehlen | *Konfigurieren → Feiertage*: Kalender auswählen, danach listet der zweite Schritt seine Tage auf. Ein Kalender, der spät lädt, wird erneut eingelesen, sobald er verfügbar ist |
| Kalibrierung bricht vorzeitig ab oder wartet lange | *Motorleistungssensor* einstellen oder prüfen (muss in Ruhe etwa 0 W anzeigen) oder *Laufzeit* messen |
| Der Rollladen bleibt auf *öffnet* oder *schließt* | der *Motorleistungssensor* hängt über 5 W fest (die Meldung 0 W ging verloren). Er zählt nicht mehr, wenn er Laufzeit × 1,5 + 30 s nichts gemeldet hat (180 s ohne Laufzeit), spätestens eine Minute danach. Beispiel: Laufzeit 40 s, also 90 s nach der letzten Meldung |
| Die Karte ist nicht in der Kartenauswahl | Browser neu laden (nach einem Update kann die alte Karte im Zwischenspeicher liegen) |
| Das Einstellungsformular verweigert einen Wert | Die Meldung gibt an, welcher: Eine Richtung muss 0–360° sein, der niedrigste Sonnenstand unter dem höchsten, eine Kalibrierungsposition 1–99 ohne Duplikate, eine Feiertagszeile wie `2026-12-24 Name` oder `12-31 Name` |
| Entitätsnamen in der falschen Sprache | *Konfigurieren → Sprache*; selbst geänderte Namen bleiben erhalten |

**Protokolle:** In `configuration.yaml` einfügen und neu starten:

```yaml
logger:
  logs:
    custom_components.smart_shutter_control: debug
```

**Diagnoseinformationen:** *Einstellungen → Geräte & Dienste → Smart Shutter Control → ⋮ → Diagnoseinformationen herunterladen* liefert eine JSON-Datei für den Basis-Controller und jeden Rollladen: die Einstellungen, die Sonnen- und Wetterwerte sowie pro Rollladen seine Position, Phase, Grund, die Entscheidung jeder Regel, die nächste Aktion und den letzten Befehl. Koordinaten, der Standortname und Entitäten von Personen und Device-Trackern werden durch `**REDACTED**` ersetzt. Namen von Rollläden und die übrigen Entitäts-IDs bleiben in der Datei, öffne und prüfe sie daher, bevor du sie an ein Problem anhängst. Der Sensor *Kalibrierung* (Attribute) und der Verlauf von *Grund* zeigen ebenfalls, was die Integration entschieden hat und warum.
