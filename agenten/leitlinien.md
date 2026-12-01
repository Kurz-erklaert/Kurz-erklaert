# Leitlinien aus Fachskills (Stand 27.11.2026)
Gilt für Skript-Autor, Faktenprüfer, Manager, Analyst. Verdichtet aus den Skills instagram-seo, hook-writer und experimentation-and-ab-testing. Wo das mit `skript-regeln.md` kollidiert, gewinnt `skript-regeln.md`.

## 1. Caption als Suchtext (Instagram-SEO)
- Instagram sortiert Suchergebnisse nach Stichwörtern; Hashtags sind nur noch 3 bis 5 Themenlabel (bei uns genau 5).
- Der erste Satz der Caption (ca. die ersten 125 Zeichen) enthält das Hauptstichwort des Themas als natürliche Suchphrase (z. B. „Apfel wird braun", „Heizung entlüften", „Wasserkocher entkalken"). Zusätzlich 2 bis 3 verwandte Wörter im Fließtext. Kein Stichwort-Stopfen, keine Wiederholung.
- Das gesprochene Stichwort kommt in den ersten drei Sekunden vor und steht als Untertitel im Bild. Caption, Bild und Ton müssen dasselbe Thema zeigen (sonst Abwertung).
- Hashtags: 1 breites (z. B. #alltagswissen), 2 themenspezifische, 2 Nischenlabel; keine fremden oder irrelevanten Tags.
- Keine Suchvolumen oder Rankings erfinden. Wirkung zeigt sich langsam (4 bis 12 Wochen).

## 2. Hook (erste 1 bis 3 Sekunden)
- Der Hook öffnet eine Lücke, die der Zuschauer schließen will, und muss im Video eingelöst werden. Wahr bleiben: lieber etwas weniger spektakulär als Bait.
- Hook aus dem überraschendsten, konkretesten oder folgenreichsten Teil des Inhalts ableiten (Zahl, Kosten, Fehler), nicht darüber legen.
- Vor dem Festlegen 5 Kandidaten mit verschiedenen Mechanismen (Fehler, Versprechen, Zahl, Mythos, Frage) schreiben, den stärksten wählen. Es muss ohne Ton funktionieren: erste Bildschirmzeile trägt den Hook allein.
- Variante A (Fehler-Hook) und B (Versprechen-Hook) bleiben unser laufender Test.

## 3. Experimente (Manager, Analyst)
- Ein Test, eine Variable, alles andere gleich. Entscheidungsregel steht vor der Veröffentlichung in plan/auftrag.json (Hauptkennzahl, Schwelle, Gegenkennzahl).
- Als echter Unterschied zählt ein konsistenter Effekt von mindestens ca. 20 Prozent; kleinere Unterschiede sind Rauschen („unentschieden" ist ein gültiges Ergebnis).
- Mindestens 3 bis 5 Wiederholungen je Gruppe, bevor etwas „Standard" wird. Ein viraler Ausreißer ist keine Strategie.
- Nachträglich keine Kennzahl wechseln, keine Gruppen umdefinieren, keine Ergebnisse aussuchen.
- Gewinner in strategie.md festhalten und über Recycling weiterverwenden; Verlierer streichen.

## Konkurrenz-Muster (plan/konkurrenz_ergebnis.json)
Wöchentlicher Scan (Mo) öffentlicher Konten. Nur zum Lernen von Themen- und Hook-Mustern, nie Texte oder Ideen 1:1 kopieren (Originalität, Urheberrecht).
- Relevanz: deutschsprachige Konten und kleine/mittlere Größe zählen am meisten; englische/große Kanäle nur für Muster.
- Kennzahl: engagement_je_1000_follower (Likes + 3×Kommentare je 1000 Follower). Views sind über die API nicht verfügbar.
- Bewährtes Muster (wiesowerk): "Wer X macht, glaubt Y. Aber …" (Mythos-vs-Fakt) zu Haushaltsthemen (Spülmaschine vs. Handspülen, Strom sparen, Heizung). Als Hook-Kandidat in den 5 Varianten verwenden, wenn der Fakt stimmt.
- Kommentar-Köder ("Kommentiere X") nicht übernehmen.

## Themen-Priorität (Stand 30.11.2026, Entscheidung mit dem Kanalinhaber)
Erste Daten: Das Thema entscheidet über die Reichweite, nicht der Stil. Heizung (flat und 3D) 1.200–1.660 Aufrufe, alle übrigen Themen 110–300, unabhängig vom Stil. Wasserkocher (3D) vs. Heizung (3D): ca. 5× Unterschied.
- Priorität 1: Energie/Geld sparen im Haushalt und Winter-Themen (Heizung, Strom, Standby, Waschmaschine, Spülmaschine, Lüften/Schimmel, Fenster).
- Priorität 2: Mythos-vs-Fakt-Hooks ("Wer X macht, glaubt Y. Aber …") aus den Konkurrenzdaten (plan/konkurrenz_ergebnis.json: wiesowerk, nowyouknow_1t, so.thats.how) – nur Muster und Themenfelder übernehmen, nie Texte. Themen aus den Konkurrenzkonten gezielt mit einbeziehen, eigene Formulierung und eigener Fakt.
- Priorität 3: allgemeines Alltagswissen (Körper, Essen) nur noch als Beimischung.
- Der Stil-Test läuft nebenher weiter; die Auswertung bewertet zuerst das Thema (gleiche Themen über Stile vergleichen), erst danach den Stil.
- Saison-Planer und Skript-Autor: neue Themen vorrangig aus Priorität 1/2, je Lauf mind. 2 von 3 Themen.

## Retention-Regeln für Kurzvideos (angepasst aus iart-ai/tiktok-video-skills und rediumvex/viral-hooks-skill, beide MIT-Lizenz)
- Eine Idee pro Video. Wer den einen Kernsatz nicht in einem Satz nennen kann, hat noch kein Reel.
- Hook in den ersten 1–3 Sekunden: Der Hooktext steht ab Bild 1 als Schrift im Video (viele schauen ohne Ton). Kein Einblenden aus Schwarz, kein "Hallo, in diesem Video".
- Die Lücke aus dem Hook wird erst am Ende geschlossen, nie früh. Hook-Versprechen immer einlösen (wahr bleiben).
- Alle 2–4 Sekunden eine sichtbare Änderung (neue Szene, Zoom, Einblendung). Keine flache Mitte.
- Ende: Kernsatz wiederholen oder zum Anfangsbild zurückführen (Loop), höchstens eine klare Aufforderung (Speichern/Teilen).
- Hook-Kategorien zum Variieren (je Reel eine wählen, 5 Kandidaten aus mindestens 3 Kategorien): Neugier-Lücke, Gegenthese/Mythos, Beleg/Zahl, Gefühl, Liste, Frage, Geschichte, Verneinung ("Hör auf …"), Konkretheit/Zahl, Eingeständnis ("Ich habe … jahrelang falsch gemacht").
- Nicht übernehmen: Formeln, die Falsches versprechen ("Das will dir keiner sagen", "Die Industrie verschweigt …"). Das verstößt gegen unsere Wahrheitsregel.
