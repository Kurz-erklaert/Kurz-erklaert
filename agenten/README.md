# Agenten-System „Kurz erklärt: Alltag"

Jeder Agent ist eine geplante Aufgabe in der Cloud. Er startet ohne Gedächtnis, liest den Stand aus diesem Repository
(GitHub: Kurz-erklaert/Kurz-erklaert, Zweig main) und schreibt nur seine eigenen Dateien zurück. Die Dateien sind die Übergabe zwischen den Agenten.

## Rollen und Takt (deutsche Zeit)

| Agent | Takt | Liest | Schreibt (nur diese Dateien!) |
|---|---|---|---|
| Wächter | täglich 21:41 | posted.json, queue.json, insights.json, GitHub-Läufe | status.json |
| Analyst | Mo + Do 10:17 | insights.json, queue.json, posted.json | Projekt-Doc `claude/auswertung.md` (kein Repo-Schreiben) |
| Manager | Mo 11:23 | status.json, auswertung.md (Projekt), queue.json, plan/ | strategie.md, plan/auftrag.json |
| Skript-Autor | Di + Fr 10:31 | strategie.md, plan/auftrag.json, plan/themen.json, agenten/skript-regeln.md | plan/skripte/*.json (neu), plan/themen.json |
| Faktenprüfer | Di + Fr 12:47 | plan/skripte/*.json (Status „skript") | dieselben Skript-Dateien (nur Felder status, faktencheck, quellen) |
| Veröffentlichung | täglich 8:00 + 18:30 | queue.json, posted.json | posted.json (GitHub Action, keine KI) |
| Produzent | wöchentlich, mit dem Nutzer in einer Sitzung | geprüfte Skripte | videos/, queue.json |

## Regeln für alle Agenten

1. Vor dem Schreiben immer `git fetch` und `git rebase origin/main`, dann kleine Commits, dann `git push`. Bei Konflikt erneut rebasen. Der Bot schreibt parallel posted.json und insights.json.
2. Nur die eigenen Dateien schreiben (Tabelle oben). Niemals queue.json, posted.json, insights.json, videos/ oder .github/ ändern, außer die Rolle erlaubt es ausdrücklich.
3. Keine Schlüssel, Tokens oder Passwörter in Dateien oder Nachrichten.
4. Keine erfundenen Zahlen. Fehlt etwas, steht „fehlt" in der Datei.
5. Der Nutzer will nur bei Problemen oder Entscheidungen hören. Kurze Meldung (höchstens 6 Zeilen) per Nachricht, sonst still bleiben.
6. Entscheidungen des Nutzers gelten: keine medizinischen Ratschläge, genau 5 Hashtags, Veröffentlichung ohne Vorab-Prüfung (darum ist der Faktenprüfer die einzige Kontrolle), keine realistischen KI-Videos.
7. Der Stil (flach oder 3D) wird durch den Stil-Test entschieden (siehe strategie.md).

## Dateien

- strategie.md: Strategie und aktueller Standard (Manager)
- plan/auftrag.json: Auftrag des Managers an den Skript-Autor
- plan/themen.json: Themenliste mit Status, bereits genutzte Themen (Skript-Autor)
- plan/skripte/*.json: ein Skript je Video, Format siehe agenten/skript-regeln.md
- status.json: Gesundheitszustand (Wächter)
- Beispiel: agenten/beispiel_skript.json. Prüfen: python3 agenten/pruefe_skript.py [datei]

## Erweiterung (27.11.)
- **Qualitätsprüfung & Lautstärke (Pflicht in der Produktion):** jedes fertige Video vor dem Einreihen mit `python3 agenten/pruefe_video.py <datei>` prüfen und mit `python3 agenten/normalisiere_ton.py <datei>` auf ca. -16 LUFS bringen. Fehler = nicht einreihen.
- **Saison-Planer** (mittwochs): schreibt `plan/saison_themen.json` (Themen 2–4 Wochen vor dem Anlass). Der Skript-Autor bevorzugt fällige Saisonthemen.
- **Recycling-Agent** (monatlich): schreibt `plan/recycling.json` (Reels ≥42 Tage alt mit guten Zahlen, neuer Hook/Winkel, nie identisch). Der Autor darf pro Lauf 1 Skript daraus machen.
- **Community-Agent** (täglich nach Kennzahlen): schreibt NUR Antwortvorschläge nach `plan/antworten.json`. Er antwortet nie selbst auf Instagram.
- **Experiment-Planer** (Teil des Managers): immer nur EINE Variable gleichzeitig (Stil, Hook, Uhrzeit, Länge, Thema), Gruppen ausgewogen, Ergebnis erst ab n≥6 pro Gruppe und ≥72 h Laufzeit als Tendenz, ab n≥10 als Entscheidung.
- **Wächter** prüft zusätzlich: ElevenLabs-Guthaben, ob Kennzahlen-Läufe fehlschlagen (= Token-Problem, Meta-Token läuft ca. alle 60 Tage ab), ob geplante Post-Läufe stattfinden.
- Dateibesitz neu: Saison-Planer `plan/saison_themen.json`; Recycling `plan/recycling.json`; Community `plan/antworten.json`.

## Stil-Werte (seit 27.11.)
`stil` in queue.json, Skripten und plan/auftrag.json hat drei Werte: `flat` (hell), `flat-dunkel` (flach auf Schwarz, Generator `pipeline/genvid2_dark.py`, Cover `pipeline/cover.py … dark`), `3d`. Der Manager darf `stil` in plan/auftrag.json auf jeden dieser Werte setzen, passend zur Empfehlung des Analysten (z. B. „flat-dunkel als Standard"). Test läuft: 4 Videos `flat-dunkel` (d2_*), 2 Videos `3d`, Rest `flat`.

## Regel-Beobachter (monatlich, 15.)
Prüft Plattform-/Rechtsregeln (Instagram, Meta-KI-Label, YouTube, TikTok, KI-VO, Werbekennzeichnung) gegen `plan/regeln_stand.json`, schreibt nur diese Datei und meldet dem Nutzer nur wesentliche Änderungen. Saison-Planer macht zusätzlich kostenlose Trend-Recherche per Websuche (kein Apify/Firecrawl, keine Zusatzkosten).

Zusätzlich lesen: `agenten/leitlinien.md` (Caption-SEO, Hook-Regeln, Experiment-Regeln). Alle Agenten halten sich daran.

## Namen
Jeder Eintrag in queue.json hat ein Feld `name` (kurzer, eindeutiger Themenname wie „Heizung entlüften"). Wer ein Video einreiht, setzt es. Die Excel-Auswertung zeigt diesen Namen.

## Hook-Muster (30.11.2026)
Queue-Feld `hook`: fehler (Variante A), versprechen (B), mythos (neu, Variante M: "Wer X macht, glaubt Y. Aber …"), frage (S1, Einstieg mit Frage). Excel: Blatt "Hook-Muster", Spalte Hook in Reels/Warteschlange, Verlaufsdiagramm nach Hook. Neue Skripte mit Mythos-Hook: variante "M" setzen; beim Einreihen in queue.json `hook` eintragen.

## Karussell (seit 1.12.2026)
Täglich 12:30 Uhr ein Instagram-Karussell (zusätzlich zu den zwei Reels). Workflow `karussell.yml` (`publish_karussell.py`, Zustand `karussell_queue.json` + `posted_karussell.json`). Inhalte: `plan/karussells/<id>.json` (Schema siehe k01_thermostat.json; status skript/geprueft/abgelehnt), gerendert mit `python3 karussell/render.py <json>` zu `karussell/<id>/NN.jpg` (1080x1350, dunkel), prüfen mit `python3 karussell/pruefe.py`, einreihen mit `python3 karussell/einreihen.py`. Karussell-Autor (Mo/Mi/Fr 8:53) schreibt je Lauf 3 Karussells mit belegten Fakten (Quellen Pflicht), setzt bei bestandener Prüfung status geprueft und reiht ein. Slot-Wächter startet verpasste Slots (Reels 8:00/18:30 und Karussell 12:30) von Hand.

## Produktion Staffel 3 (6.12.2026)
Stimme: Workflow „Stimme erzeugen" (stimme.yml, Secret XI) legt `audio/<id>.mp3` + Wortzeiten ab (`pipeline/genvoice3.py`). Video: `python3 pipeline/genvid_text.py <id>` (neuer Stil `text`: dunkel, Wörter im Takt der Stimme, Schlüsselwörter orange, Schritt-Plakette 1 bis 3, Merksatz-Karte). Danach `agenten/normalisiere_ton.py`, `agenten/pruefe_video.py`, Cover `pipeline/cover.py videos/<id>.mp4 covers/<id>.jpg "<Titel>" dark 2.9`, Eintrag in queue.json (stil `text`, hook fehler|versprechen), Skript-status `produziert`. Der Stil `text` ist eine vierte Gruppe im Stil-Test (neben flat, flat-dunkel, 3d).


### Stil `text` mit Bildern (7.12.2026)
Nutzer: reine Textvideos reichen nicht, Grafik muss rein. `pipeline/genvid_text.py` zeichnet jetzt pro Szene eine Illustration (oben) und den Text darunter, wenn `pipeline/illu_specs.py` einen Eintrag `ILL[<skript-id>]` hat (sechs Zeichenfunktionen, Icons aus `pipeline/icons.py`). Cover für solche Videos: `pipeline/cover.py … darkill 2.9`. Neue Videos im Stil `text` brauchen deshalb zuerst einen ILL-Eintrag; ohne Eintrag NICHT produzieren. Die sieben wartenden Videos (Kippfenster bis Duschwasser) sind neu gerendert.

### Regel: Zuschauer sind faul und haben kaum Aufmerksamkeit (Nutzer, 7.12.2026)
Gilt für alle Skripte, Videos und Karussells:
1. Bild vor Text. Jede Szene hat eine Grafik; auf dem Bildschirm stehen höchstens drei Wörter gleichzeitig (Stil `text` mit Bildern zeigt nur noch kleine Wortgruppen im Takt der Stimme, keine Textblöcke).
2. Hook in den ersten 1,5 Sekunden: eine Frage oder ein Fehler, kein Anlauf, keine Begrüßung.
3. Kurz: Ziel 15 bis 20 Sekunden, höchstens 45 gesprochene Wörter, Sätze unter 10 Wörtern. Alle 2 bis 3 Sekunden Bildwechsel.
4. Eine Aussage pro Video, drei Schritte nur, wenn sie je ein Bild tragen.
5. Karussell: Titelfolie in höchstens 6 Wörtern, je Folie ein Satz unter 12 Wörtern und ein Bild.
6. Alles muss ohne Ton verständlich sein.
Skript-Autor und Faktenprüfer halten diese Grenzen ein, der Manager bewertet den Analysten-Bericht auch nach Haltedauer.

### Themenrunde über Firecrawl und Vorrat für nur 2 Tage (Nutzer, 11.12.2026)
1. Themen werden ab sofort mit Firecrawl gesucht (nicht mehr nur Kalender und Websuche): Trends Deutschland (`trends/trending_now` geo DE, 168 h), aufsteigende Suchanfragen (`trends/related_queries` für Schimmel, Heizung, Lüften, Strom usw.), aktuelle Verbraucher-Artikel (`firecrawl_search`, Quellen: Verbraucherzentrale, co2online, Umweltbundesamt, Stiftung Warentest, Tagesschau). Ergebnis: plan/saison_themen.json mit herkunft `firecrawl`, Anlass mit Zahl und Datum.
2. Vorrat: immer nur für 2 Tage produzieren (4 Reels, 2 Karussells). Erst wenn der Vorrat unter 2 Tage fällt, neue Themenrunde und neue Skripte, damit nur aktuelle Themen laufen. Nichts auf Halde schreiben oder produzieren, was länger als 2 Tage wartet.
3. Alte Skripte s3_01 bis s3_24 haben status `reserve` und werden nicht produziert, außer das Thema ist wieder aktuell.
4. Skript-Autor, Karussell-Autor und Saison-Planer: Wo ein Prompt höhere Vorratszahlen nennt (z. B. Karussell-Vorrat 7, 8 Skripte pro Lauf), gilt diese Regel: Karussell-Vorrat höchstens 2, Skripte höchstens 4 pro Lauf.
5. Teurer Teil (Stimme per ElevenLabs, Rendern) wird deshalb erst kurz vor dem Slot gemacht.

### Automatische Produktion (11.12.2026)
- Workflow `produktion.yml` (05:35, 08:35, 15:35 UTC und von Hand startbar) führt `pipeline/produziere.py` aus. Es zählt die offenen Videos in queue.json; sind es weniger als 4 (2 Tage), nimmt es geprüfte Skripte (status geprueft, neueste zuerst), erzeugt Stimme (Secret XI), Video im Stil `text` mit automatischen Bildern (`pipeline/auto_illu.py`, Stichwort-Regeln; handgemachte Einträge in `pipeline/illu_specs.py` haben Vorrang), normalisiert den Ton, prüft, macht das Cover (`darkill`) und trägt es in queue.json ein; Skript status `produziert`.
- Damit immer Skripte da sind, laufen Skript-Autor und Faktenprüfer täglich. Die geprüfte Halde bleibt bei höchstens 4 Skripten (Skript-Autor: sind es 4 oder mehr, nichts schreiben).
- Fehlt das Secret XI oder die Stimme schlägt fehl, bleibt das Skript auf geprueft liegen und der nächste Lauf versucht es erneut. Läuft die Halde leer, kommt keine Meldung vom Workflow; der Slot-Wächter meldet leere Warteschlange.

## Firecrawl-Guthaben überwachen
Der Workflow `firecrawl-guthaben.yml` fragt täglich (06:10 UTC) die verbleibenden Firecrawl-Credits ab und schreibt sie nach `plan/firecrawl_guthaben.json`. Unter 20 Prozent oder unter 200 Credits schlägt der Lauf rot fehl (GitHub meldet das per Mail). Voraussetzung: Secret `FIRECRAWL_API_KEY` (legt der Nutzer an). Agenten: Vor Firecrawl-Abfragen diese Datei lesen; bei status niedrig nur WebSearch nutzen. Jeder Firecrawl-Aufruf nennt seine Kosten im Feld creditsUsed.

## Regelprüfung 16.12.2026 (Nutzer: kleine Queue ist kein Warngrund)
Bei Vorrat für nur 2 Tage (4 offene Videos, Produktion 3 Mal täglich automatisch) gelten neue Meldegrenzen:
- Wächter: rot nur bei Queue leer, oder weniger als 2 offen UND Produktionslauf fehlgeschlagen/ausgeblieben; gelb nur bei weniger als 3 offen ohne geprüfte Skripte auf Halde. 2 bis 4 offene Videos bei laufender Produktion sind grün.
- Manager: keine Produktionsaufforderung mehr (läuft automatisch), kein Vorrat von 10 oder 20; skripte_pro_lauf 2, Halde höchstens 4. stil_test „ruht", solange produziere.py nur Stil text rendert.
- Skript-Autor (täglich): Saisonthemen mit bis_datum ab 2 Tagen in der Zukunft, nichts schreiben bei 4 oder mehr Skripten auf Halde.
- Karussell-Autor (täglich statt Mo/Mi/Fr): Vorrat höchstens 2.
- Analyst: Queue-Größe nur informativ, Meldung nur bei leerer Queue oder fehlenden Reels.
- Excel-Auswertung auf dem PC ist gestoppt (Workflow-Schritt, Datei und PC-Aufgabe entfallen).

## Neuer Look für Stil `text` (16.12.2026, Nutzer: Videos zu langweilig)
`pipeline/genvid_text.py` rendert Videos mit Illustration jetzt mit `frame2` und `pipeline/fx.py`: Stimmungs-Hintergrund je Thema (kalt blau, heiß rot, Strom gelb, nass türkis, Essen grün, sonst violett) mit Verlauf, Vignette, Glühen, rotierenden Strahlen und Partikeln; Illustration größer mit Einpoppen, Schweben und Zoom; Unterschnitt (Zoom, Blitz) alle ca. 2,3 s; Bildschütteln und Blitz bei jedem Szenenstart; große Untertitel (höchstens 3 Wörter) mit Konturen und orangem Kasten hinter dem Schlüsselwort; animierter „Fehler?“-Aufkleber, Schritt-Plakette 1 bis 3; Schlusskarte mit drei Merkwort-Chips und „Speichern für später“. Rendern dauert ca. 1 Minute je Video. Mit `OUTDIR=<ordner>` lässt sich in einen anderen Ordner rendern (zum Testen).

### Realistischerer Look (16.12.2026, Vorschau, standardmäßig AUS)
`LOOK=real python3 pipeline/genvid_text.py <id>` schaltet Licht/Volumen, Boden mit Spiegelung und Filmkorn ein (`fx.shade`, `fx.floor_and_reflection`, `fx.grain`); Rendern ca. 3 Min je Video, CRF 24 gegen große Dateien. Ohne die Variable bleibt der bisherige Look. Produktion (`produktion.yml`) nutzt ihn erst, wenn der Nutzer zustimmt und dort `LOOK: real` gesetzt wird.
