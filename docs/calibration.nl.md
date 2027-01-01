<!-- source: 45b718bea4ad -->
# Kalibreren {#calibration}

## Waarom {#why}

De meeste rolluikmodules kennen alleen de looptijd tussen de eindpunten. Bij "50 %" hebben ze de helft van die tijd gedraaid, maar het rolluik hangt dan **lager** dan halverwege, om drie redenen:

1. **De rol groeit.** Elke omwenteling wikkelt meer lamelhoogte op naarmate de rol dikker wordt, waardoor het rolluik eerst langzaam beweegt en later sneller.
2. **Spleten tussen de lamellen.** Vanuit dicht trekt het eerste deel van de beweging alleen de lamellen uit elkaar (licht door de spleten) voordat de onderlat loskomt van de vensterbank.
3. **Richting.** Als de motor omhoog langzamer is dan omlaag, bevindt dezelfde modulestand zich in elke richting op een andere hoogte.

Na kalibratie tonen de cover en de kaart van de integratie de **werkelijke** stand (de hoogte van de opening onder de onderlat, als deel van het raam), en eindigt een doelstand van 50 % halverwege, vanuit beide richtingen. Helemaal open en helemaal dicht gebruiken altijd de eigen eindpunten van de module (zijn eindschakelaars): de integratie stuurt het open- of dichtcommando van de module (de pijlen), niet stand 100 of 0, zodat de module doorloopt tot hij stopt bij zijn eindpunt, zelfs als zijn eigen looptijdschatting is verlopen.

## Twee manieren {#two-ways}

*Opnieuw configureren → Kalibreren* bij het rolluik biedt:

- **Assistent:** beweegt het rolluik en vraagt om metingen (hieronder).
- **Tabel bewerken:** bewerk de gemeten punten zelf (zie [Tabel bewerken](#edit-the-table)).

![Menu Kalibreren met Assistent en Tabel bewerken](images/ha-cal-menu.png)

## De assistent {#the-assistant}

Voor een [jaloezie](configuration.md#venetian-blinds) slaat de assistent stap 3 over: er is geen punt van loskomen of
spleetstand, en de tabel heeft geen spleetvelden.

*Opnieuw configureren → Kalibreren → Assistent* bij het rolluik. Houd een rolmaat bij de hand. De automatische sturing voor dat rolluik staat op pauze zolang de assistent actief is. Hij werkt niet tijdens storm.

![Start van de assistent vraagt om de raamhoogte](images/ha-cal-start.png)

1. **Raamhoogte** in cm, of in inches bij Amerikaanse eenheden (of laat dit leeg en geef openingen in % van het raam op). De openingen worden daarna in dezelfde eenheid gemeten, bij inches tot op een kwart inch nauwkeurig.
2. Het rolluik gaat **dicht**.
3. **Punt van loskomen:** het rolluik gaat in stappen van 2 % omhoog en vraagt *Is de onderlat los van de vensterbank?* tot je ja kiest. De stap ervoor is de **spleetstand**: alle spleten open, onderlat nog op de vensterbank.

    ![Bevestigen dat de onderlat los is](images/ha-cal-lift.png)

4. **Vier punten omhoog**, verdeeld over het traject boven het punt van loskomen. Meet bij elk punt de opening onder de onderlat.

    ![Een opening meten bij een kalibratiepunt](images/ha-cal-measure.png)

5. Het rolluik gaat **helemaal open**, en meet daarna dezelfde punten **omlaag**.
6. **Resultaat:** de modulestand voor 50 % in elke richting, en hoe goed het model aansluit. Een verschil van meer dan ongeveer 5 % tussen de richtingen betekent dat de motor in één richting sneller is.

Met een **motorvermogensensor** ziet de assistent wanneer de motor stopt; zonder meet hij eerst de **looptijd** (helemaal open, daarna helemaal dicht) en wacht hij bij elke beweging de verwachte tijd af. Terwijl hij wacht, vraagt hij de module ook elke 5 seconden om zijn stand, zodat ook van een module die dit niet uit zichzelf meldt wordt gezien dat hij aankomt, en de assistent doorgaat zodra de stand binnen is.

### Rekenvoorbeeld {#worked-example}

Het raam van `cover.living_room` is 150 cm hoog. De assistent sluit het rolluik en tilt het op in stappen van 2 %. Bij 34 % is de onderlat los van de vensterbank, dus het punt van loskomen is 34 % en de **spleetstand** is de stap ervoor: 32 %. De vier punten omhoog zijn verdeeld over het traject boven het punt van loskomen (66 %), op 15, 40, 65 en 90 % daarvan: modulestanden 44, 60, 77 en 93. Bij elk punt meet je de opening onder de onderlat, bijvoorbeeld 18 cm bij 44 %, wat je invult als 18 (cm), ongeveer 12 % van het raam. Omlaag worden dezelfde posities opnieuw gemeten. Het resultaat kan bijvoorbeeld luiden: *50 % wordt bereikt op modulestand 66 omhoog en 71 omlaag*. Een doelstand van 50 % stuurt dan 66 wanneer het rolluik van onderen komt en 71 wanneer het van boven komt.

**Het resultaat interpreteren.** Een verschil van ongeveer 2 % of minder tussen de richtingen: even snel. Meer dan 5 %: de motor is langzamer in één richting, en het model corrigeert dat; controleer de weergegeven aansluiting per richting. De aansluiting is goed als deze binnen 3 % van het raam blijft.

**Kalibratiepunt toevoegen** beweegt het rolluik vanuit dicht (↑) of vanuit open (↓) naar een door jou gekozen modulestand en vraagt om de opening. Gebruik dit om een kromme te verbeteren zonder alles opnieuw te meten.

## Tabel bewerken {#edit-the-table}

*Opnieuw configureren → Kalibreren → Tabel bewerken* toont de opgeslagen punten als een lijst met rijen, klaar om aan te passen, uit te breiden of te verwijderen. Gebruik dit om één waarde te corrigeren, eerder gedane metingen in te voeren, of een identiek raam dezelfde kalibratie te geven.

![Kalibratiepunten in de tabel](images/ha-cal-table.png)

| Modulestand (%) | Omhoog: opening (%) | Omlaag: opening (%) |
|---|---|---|
| 34 | 9 | 1 |
| 53 | 30 | 22 |
| 73 | 60 | 53 |
| 92 | 90 | 86 |

- **Modulestand:** de stand die de module meldt (deze volgt de looptijd).
- **Omhoog / omlaag:** de opening onder de onderlat in % van het raam, gemeten wanneer het rolluik van onderen kwam (omhoog) of van boven (omlaag). Een cel mag leeg blijven.
- **Spleet omhoog / spleet omlaag:** de modulestand met de spleten tussen de lamellen open en de onderlat nog op de vensterbank (optioneel).

Waarden worden gecontroleerd bij *Opslaan*:

| Melding | Betekenis |
|---|---|
| modulestand buiten bereik / twee keer | een modulestand moet tussen 1 en 99 liggen en één keer voorkomen |
| opening buiten bereik | een opening moet tussen 0 en 100 (%) liggen |
| te weinig punten | in minstens één richting zijn twee punten nodig |
| opening neemt af | in één richting mag de opening niet afnemen terwijl de modulestand stijgt |

In minstens één richting zijn twee punten nodig; een richting met minder punten gebruikt de andere. Per richting mag de opening niet afnemen terwijl de modulestand stijgt. Na *Opslaan* zie je het resultaat (de modulestand voor 50 % en de aansluiting per richting); nogmaals *Opslaan* slaat het op.

## Rolluiken die nooit een eindpunt halen {#shutters-that-never-reach-an-end}

De module corrigeert haar positieschatting alleen aan een eindschakelaar, en de kalibratie koppelt echte standen aan
module-standen: een fout in de schatting verplaatst het rolluik evenveel. Een rolluik dat elke dag een eindpunt bezoekt
(dicht 's nachts, open overdag) blijft op de maat. Een *Minimale stand* en een *Maximale stand* samen kunnen beide
bezoeken laten vervallen, bijvoorbeeld 25 % en 80 %. Hoe snel een module afdrijft hangt van de module af; dat is hier
niet gemeten.

De integratie telt daarom per rolluik de bewegingen zonder eindpunt (*Moves since an end* in de attributen van de sensor
*Reden*). Na *Referentierit na* bewegingen (standaard 4, 0 = nooit) gaat de volgende beweging eerst naar een eindpunt
en dan naar de stand:

| Instellingen | Wat er gebeurt |
|---|---|
| minimum 0 %, maximum 100 % | niets: de nacht sluit elke dag helemaal, de teller begint dagelijks opnieuw |
| minimum 25 %, maximum 100 % | nacht: eerst dicht, ochtend: helemaal open; elke dag beide eindpunten. Op een dag met veel hitteweringsbewegingen gaat de vijfde beweging eerst via het dichtstbijzijnde eindpunt |
| minimum 25 %, maximum 80 % | elke nacht 80 → 0 → 25 % (eerst dicht), dus de teller begint dagelijks opnieuw; het open eindpunt wordt nooit gebruikt |
| minimum 25 %, maximum 80 %, deurcontact open | het dichte eindpunt mag niet en het open eindpunt valt af: geen omweg tot de deur dicht is |

Een cover zonder open- en sluitondersteuning krijgt dezelfde omweg met `set_cover_position` 0 of 100; dat bewijst niet
dat de eindschakelaar is gehaald. Een cover die al meldt op het eindpunt te staan dat bezocht moet worden, wordt er niet
nog eens heen gestuurd.

## Het model {#the-model}

Per richting volgt de werkelijke opening `o` uit de modulestand `m` als een begrensde tweedegraadsfunctie, `o = a·m + b·m² − c`, gefit op je punten (de rol groeit lineair met elke omwenteling; `c` is de spletenzone). Wanneer dat niet binnen 3 % van het raam past, wordt in plaats daarvan een vloeiende monotone kromme door de punten gebruikt. De sensor *Kalibratie* toont het model en de aansluiting per richting.

Om een werkelijke stand te sturen, inverteert de integratie de kromme van de richting waarin het rolluik zal gaan bewegen, en kiest de dichtstbijzijnde gehele modulestand. Hij onthoudt dat commando: zolang de module daarop blijft staan (binnen 1), toont het rolluik de werkelijke stand die werd gestuurd, ook na een herstart. Wanneer het rolluik elders naartoe wordt bewogen, volgt de werkelijke stand de kromme van de richting van die beweging; een beweging van minder dan 3 modulepunten verandert de richting niet.
