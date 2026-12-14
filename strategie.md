# Strategie (Stand 14.12.2026, Manager aktualisiert wöchentlich)

Ziel: Reichweite (Aufrufe, Wiedergabezeit) auf Instagram, danach Monetarisierung. 2 Reels täglich, 8:00 und 18:30 Uhr, vollautomatisch.

## Aktueller Standard
- Stil laut Auftrag: **flat** (helles Flat, bis zur Entscheidung). Tatsächlich produziert seit dem 6.12. alles im Stil **text** (Textvideos mit Illustrationen).
- Aktives Experiment: Stil-Test (flat, flat-dunkel, 3d), stil_test = „weitere_3d_testen“, ruht mangels neuer Videos. Gewertet ab 72 Stunden; Tendenz ab 6 je Gruppe, Entscheidung ab 10 je Gruppe. Stand 14.12. (Analyst): flat n=12, flat-dunkel n=4, 3d n=2; „unentschieden“. Median Aufrufe: flat 127, flat-dunkel 142,5, 3d 718 (Einzelwerte 1.215 und 221). Anteil Wiedergabe: 19,4 %, 23,6 %, 29,0 %.
- Stil text (11 wertbare Reels): Median 137 Aufrufe, Anteil 25,7 %, Speicherungen oder Shares nur bei 2 von 11 (flat 9 von 12). Beobachtung, Thema und Alter nicht getrennt.
- Hook: abwechselnd A (Fehler) und B (Versprechen). Stand 14.12.: A 10, B 9 ab 48 Stunden, kein erkennbarer Unterschied.
- Länge/Regel: Nutzerregel vom 7.12. (Hook in 1,5 s, Ziel 15 bis 20 s, höchstens 45 gesprochene Wörter, Bild vor Text). Caption: genau 5 Hashtags.
- Themen: Alltagswissen (Küche, Haushalt, Technik, Energie, Wohnen), per Firecrawl recherchiert; keine Medizin. Kategorien alle gleich.
- Referenz: zwei realistische Heizung-Reels (21./22.11.) 1.369 und 1.670 Aufrufe (Stand 10.12.); Ausreißer Heizung entlüften 1.215 (3d), Bananen 425 (flat).
- Bedarf (Nutzerregel 11.12.): Vorrat nur für 2 Tage (4 Reels), automatische Produktion 3 Mal täglich, höchstens 4 geprüfte Skripte auf Halde, 2 Skripte je Lauf. Stand 14.12.: 3 offene Videos, 3 geprüfte Skripte.
- Konto: 29 Follower (14.12.).

## Offene Fragen
- Stil-Test: beenden (text bleibt) oder 4 Reels in 3d und 2 in flat-dunkel produzieren? produziere.py rendert derzeit nur text. Entscheidung beim Nutzer.
- Die ersten Serien-Reels (auch die zwei in 3d) fallen voraussichtlich in wenigen Tagen aus insights.json (Abruf nur 50 Medien); die Werte bleiben in der Git-Historie.
- Liegen höhere Aufrufe am Stil oder am Thema? Der 3d-Vorsprung kommt fast nur von „Heizung entlüften“.
- Halten die kürzeren Videos (seit 11.12., etwa 20 s) länger? Werten ab mindestens 5 Reels mit 72 Stunden, voraussichtlich 17.12.
- Welche Themenkategorie wirkt am besten? Noch nicht beurteilt.
- Wächter-Schwelle (unter 6 offen = rot) passt nicht zum Vorrat von 4; die Ampel steht dadurch regelmäßig auf rot.

## Protokoll des Managers (neueste oben)
- 14.12.2026: Analyst „unentschieden“ (flat 12, flat-dunkel 4, 3d 2) → stil flat und stil_test unverändert; Test ruht, Frage an den Nutzer. Hook abwechselnd, Themen gleich. Halde-Ziel -4 → 4 korrigiert, 2 Skripte je Lauf. Keine Produktionsaufforderung (Automatik). Ampel rot (Stand 13.12., Queue unter 6).
- 07.12.2026: Analyst „unentschieden“ (flat 10, flat-dunkel 3, 3d 2) → stil flat bleibt, stil_test = weitere_3d_testen (bis zu 4 von 8 Skripten je Lauf in 3d, nach Kurzregel). Hook abwechselnd, Themen gleich. Vorrat 21 (7 Videos, 14 Skripte), 8 Skripte je Lauf. Produktionsaufforderung an den Nutzer (14 geprüfte, nur 7 Videos offen, Queue reicht bis 10.12. 18:30). Ampel gelb (Stand 6.12.).
- 30.11.2026: Stil bleibt flat, stil_test unverändert (noch keine wertbaren Reels; Analyst: unentschieden). Stil-Test mit drei Gruppen als aktives Experiment eingetragen (Tendenz ab 6, Entscheidung ab 10 je Gruppe). Hook abwechselnd, Themen gleich, 8 Skripte je Lauf (Vorrat 19, Ziel 20). Produktionsaufforderung an den Nutzer (8 geprüfte Skripte; Queue mit 11 Videos reicht bis 5.12. 18:30). Ampel grün (Stand 29.11.).
- 27.11.2026: Kein Analystenbericht (claude/auswertung.md fehlt). Stil bleibt flat (Stil-Test läuft), Hook abwechselnd A und B, Themen gleich gewichtet. Skripte je Lauf 7 → 8 (Vorrat 17, Ziel 20), Halde-Ziel 10. Keine Produktionsaufforderung (0 geprüfte Skripte, 17 Videos offen), Ampel grün.
- 27.11.2026: Startzustand angelegt.
