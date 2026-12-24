# IoT en mobiele toepassingen voor slimme gezondheidszorg

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

## Practicum voor de MIAS-masteropleiding aan Centrale Lille

**[Master Management de l’intelligence artificielle en santé (MIAS) — Centrale Lille](https://centralelille.fr/formation/masters/master-mias/)**  
Management van kunstmatige intelligentie in de gezondheidszorg

**[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran)** van **ENSAIT – Université de Lille · GEMTEX** ontwierp dit vak en verzorgt het onderwijs. Het practicum verbindt zijn onderzoek naar industriële AI, mensgericht leren, uitlegbaarheid, federatief leren en beslissingsondersteuning met vragen die studenten in de gezondheidszorg kunnen onderzoeken.

[Open het practicum in het Nederlands](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=nl) · [Officieel masterprogramma](https://centralelille.fr/formation/masters/master-mias/) · [Website van de docent](https://sites.google.com/view/kim-phuc-tran)

In vijf practica volg je de weg van signaal naar model, beslissing en uitvoering. Elk practicum bevat instelbare parameters, berekende resultaten, SVG-grafieken, uitleg van de methode, een interpretatievraag, een knop om de beginwaarden te herstellen en een export naar CSV of JSON.

**Alle gegevens zijn gesimuleerd of hypothetisch.** Je gebruikt ze om methoden te verkennen, scenario’s te vergelijken en aannames te bespreken.

## Taal kiezen

Het practicum opent standaard in het Engels. In het menu **Taal** kies je Engels, Frans, Nederlands of Vietnamees. Bij een taalwissel blijven de parameters en antwoorden van alle vijf de casussen, de actieve casus en de geopende hulprubrieken behouden. De labels, grafieken, methoden, toegankelijkheidsteksten en toelichtingen bij de export volgen je taalkeuze. De catalogi en notebooks zijn beschikbaar in het Engels en Frans.

[English](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=en) · [Français](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=fr) · [Nederlands](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=nl) · [Tiếng Việt](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=vi)

Deel een Nederlandstalig practicum met `?lang=nl#case-N`. Alleen de URL onthoudt de taal. Parameters en antwoorden blijven in het geheugen van het tabblad. Boektitels en openbare bronlinks behouden hun oorspronkelijke vorm.

## Vijf casussen

| Casus | Interactief practicum | Kernactiviteit | Zelfstandig Engelstalig notebook |
|---|---|---|---|
| 1 | [Van sensor naar bruikbare meting](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=nl#case-1) | 20 min | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/01_acquisition_iomt.ipynb) · [Bestand](notebooks/en/01_acquisition_iomt.ipynb) |
| 2 | [Prestaties hangen af van de populatie](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=nl#case-2) | 25 min | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/02_validation_ia.ipynb) · [Bestand](notebooks/en/02_validation_ia.ipynb) |
| 3 | [HCLM en de toelaatbaarheid van een actie](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=nl#case-3) | 20 min | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/03_hclm_decision.ipynb) · [Bestand](notebooks/en/03_hclm_decision.ipynb) |
| 4 | [Deel een model en behoud de betekenis van gegevens](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=nl#case-4) | 25 min | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/04_federation_fhir.ipynb) · [Bestand](notebooks/en/04_federation_fhir.ipynb) |
| 5 | [Een pilot vraagt om middelen en bewijs](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=nl#case-5) | 20 min | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/05_economie_evaluation.ipynb) · [Bestand](notebooks/en/05_economie_evaluation.ipynb) |

De notebooks bevatten vragen, beknopte uitklapbare oplossingen en een optionele verdieping. Ze werken onafhankelijk van elkaar en importeren geen bestanden van GitHub. De Franse originelen staan in `notebooks/`, de Engelse versies in `notebooks/en/`.

## Voor studenten

1. Open een practicum en bekijk de eerste uitkomst.
2. Verander één aanname, lees de uitleg en verklaar het verschil.
3. Open het notebook in Colab en kies **Runtime → Run all**. Wijzig daarna de cel met de parameters en voer alle volgende cellen opnieuw uit.

Voor de website heb je geen account of API-sleutel nodig. Colab kan voor het uitvoeren van een notebook een Google-account vragen. Je kunt hetzelfde bestand ook openen in Jupyter. De notebooks gebruiken NumPy, pandas, matplotlib en scikit-learn.

Notebook 2 traint een klein random forest op fictieve personen. Het vergelijkt een opsplitsing per tijdvenster met een opsplitsing per persoon en toont de verwarringsmatrix en kalibratie voor de gesimuleerde testpopulatie. De casus in de browser berekent verwachte aantallen en het effect van prevalentie zonder een model te trainen.

Elk Engels notebook schrijft de gegevens en resultaten naar `outputs_case_N`. De Franse versies gebruiken `sorties_cas_N`. Download de bestanden via **Files** in Colab. Je kunt de parameters aanpassen zonder de repository te importeren. De referentietests gebruiken afzonderlijke scenario’s of toetsen een structurele eigenschap, zodat ze geen vast antwoord voorschrijven.

## Referentiewaarden en beperkingen

| Casus | Standaardscenario |
|---|---|
| 1 | Bij 500 Hz gedurende 30 minuten met 16 bits krijg je 1,8 MB ruwe gegevens en 18.000 applicatiepakketten van 50 meetwaarden. De verwachte dekking is 95%. Het energiemodel omvat alleen de radio. |
| 2 | Bij 90% sensitiviteit, 95% specificiteit en 1% prevalentie is de positief voorspellende waarde (PPV) ongeveer 15,38%. Als er geen positieve uitslagen worden verwacht, is de PPV ongedefinieerd. |
| 3 | Er komen 200 aanvragen per dag binnen. Twee mensen werken elk 4 uur per dag met 3 minuten per beoordeling. Dat geeft een capaciteit van 160 per dag en een belastingsgraad van 1,25. Boven de oefengrens van 0,9 kun je een beslissing niet overdragen voor latere beoordeling. |
| 4 | Met aantallen 100/300/600 en updates van +0,02/+0,04/−0,01 is het gewogen gemiddelde 0,008. Zonder centrum C is het 0,035. Zonder deelnemers is er geen gemiddelde. |
| 5 | De vraag is 10 uur per dag bij 8 beschikbare uren. Het jaarlijkse tekort is 500 uur en de middelen voor het eerste jaar bedragen € 161.500. Bij drie gebeurtenissen per persoon per dag gaat het om € 217.750 en een tekort van 1.750 uur. |

De lokale FHIR-controle toetst vier voorwaarden. De reeks bevat 5.000 waarden, het interval is 2 ms, de eenheid is mV en `value[x]` mag niet in strijd zijn met `dataAbsentReason`. Voor een volledige validatie zijn ook FHIR R4, profielen, terminologie en de verwijzingen naar Patient en Device van belang. De export bewaart bewust de inconsistenties die je voor de oefening selecteert.

De drempels voor kwaliteit, actualiteit, werklast en audit zijn aannames van deze HCLM-oefening. Het model krijgt de grenzen voor fouten en vertraging als invoer. Om die te schatten is een afzonderlijk auditprotocol nodig. De professionele bevoegdheid is een expliciete voorwaarde. Alle voorwaarden moeten tegelijk gelden. Een hoge score compenseert geen verlopen bewijs of een onuitvoerbaar alternatief. HCLM verbindt zo bewijs, bevoegdheid en capaciteit.

## De site lokaal uitvoeren

Voer deze opdracht uit in de hoofdmap van de repository.

```bash
python -m http.server 8000
```

Open `http://localhost:8000/?lang=nl`. Via de HTTP-server kan de browser JSON-bestanden laden. Bij het rechtstreeks openen van `index.html` via `file://` kan hij die blokkeren.

De site gebruikt statische HTML, CSS en JavaScript zonder extra bouwstap, applicatieserver, CDN, trackers, externe lettertypen of AI-dienst. Automatische verzoeken laden alleen bestanden van deze site. Links naar Colab, GitHub en bronnen openen pas als je ze kiest.

## Bestanden en onderhoud

- `data/module_index.json` — Metadata, vijf vaste ankers, de twee notebookpaden, de repository en de tak **master**, plus links naar de opleiding en de docent.
- `assets/models.js` — Gedeelde rekenmodellen voor de vier talen.
- `assets/content.js` — Originele Franse lestekst.
- `assets/i18n.js` — Vertalingen en paginateksten in vier talen.
- `assets/lab.js` en `assets/lab.css` — Bediening, grafieken, taalkeuze en toegankelijkheid.
- `notebooks/` en `notebooks/en/` — Zelfstandige Franse en Engelse notebooks.
- `data/books_catalogue.json` — 26 openbare boekbeschrijvingen met publicatiestatus, Engelse toelichting en originele titels.
- `law/legal.json` — 30 gedateerde juridische bronnen en richtsnoeren met Engelse vertaling. Controleer ze vóór gebruik in de praktijk.
- `tools/build_notebooks.py` — Bron voor het samenstellen van de Franse notebooks.
- `tools/execute_notebooks.py` en `tools/execute_notebooks_en.py` — Lokale uitvoering van Pythoncellen met opslag van tekst, tabellen en figuren, zonder externe kernel.
- `tools/translate_notebooks_en.py` — Bron voor de Engelse notebooks en vertalingen met dezelfde berekeningen.
- `tests/` — Tests voor numerieke grensgevallen, talen en metadata.

Het materiaal bevat geen boekmanuscripten of privédocumenten. Het onderscheidt verschenen boeken, boeken in productie, aangekondigde uitgaven en manuscripten of voorstellen. De rechten en licenties van derden blijven van kracht.

## Controle

```bash
npm test
python -m pip install -r requirements.txt
python tools/execute_notebooks.py
python tools/execute_notebooks_en.py
```

De tests behandelen nulcapaciteit, afwezigheid van deelnemende centra, ongedefinieerde PPV, volledig pakketverlies, radioverzadiging, hernormalisatie, tegenstrijdige observaties en kosten. Lokale rapporten komen in `.validation/` en worden niet gepubliceerd.

Taaltests controleren invulvelden, vertaalde metadata en het behoud van parameters en antwoorden bij een taalwissel. Controleer in de browser ook de opmaak, focus, toetsenbordnavigatie en downloads in alle vier de talen.

## Gegevens en toegankelijkheid

De simulaties versturen geen parameters of notities. De huidige toestand blijft alleen in het geheugen van het tabblad. Het JSON-rapport bevat het vrije antwoord wanneer de student voor export kiest. CSV-bestanden bevatten resultaten uit de gesimuleerde gegevens van het scenario.

Gebruik de pijltjestoetsen, Home en End om tussen casussen te navigeren. Invoervelden hebben labels en SVG-grafieken hebben titels en beschrijvingen. Kernresultaten staan ook in tekst of tabellen. De status wordt met woorden en kleur aangegeven. De weergave past zich aan kleine schermen en voorkeuren voor minder beweging aan. De taalkeuze werkt door in de documenttaal en de toegankelijkheidsteksten.

## Bronnen, bronvermelding en licenties

De notebooks en de website verwijzen naar HL7 FHIR R4, McMahan e.a. (2017), scikit-learn, Guo e.a. (2017), IMDRF, DECIDE-AI en onderzoek van de docent. Gebruik `CITATION.cff` voor de vermelding van het practicum en citeer de oorspronkelijke publicaties als je hun methoden gebruikt.

- Python- en JavaScript-code vallen onder **MIT**. Zie [LICENSE](LICENSE).
- Oorspronkelijke lesteksten en afbeeldingen vallen onder **CC BY 4.0**. Zie [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
- Voor aangehaalde bronnen van derden gelden de rechten en licenties van hun auteurs en uitgevers.
