# Strategie (Stand 21.12.2026, Manager aktualisiert wöchentlich)

Ziel: Reichweite (Aufrufe, Wiedergabezeit) auf Instagram, danach Monetarisierung. 2 Reels täglich, 8:00 und 18:30 Uhr, vollautomatisch.

## Aktueller Standard
- Stil: **text** (Textvideos mit Illustrationen), seit 6.12. der einzige produzierte Stil, seit 16.12. offiziell Standard. Stil-Test (flat, flat-dunkel, 3d) am 16.12. beendet ohne Ergebnis (letzter Stand flat 12, flat-dunkel 4, 3d 2). Aktuell läuft kein Experiment.
- Stil text gegen ältere Stile (Analyst 21.12., ab 72 h, text n=24, ältere n=18): Median Aufrufe 126,5 gegen 133,5, Wiedergabe 6,5 s / 26,0 % gegen 5,7 s / 19,9 %, aber mindestens eine Speicherung oder ein Share bei 7 von 24 gegen 14 von 18. Nur Beobachtung; Thema, Jahreszeit und Alter sind nicht getrennt.
- Hook: abwechselnd A (Fehler) und B (Versprechen). Stand 21.12. (ab 48 h): A 17, B 15, kein klarer Gewinner. B hält anteilig etwas länger (27,0 gegen 21,8 %), bringt aber keine höheren Aufrufe und nicht mehr Speicherungen.
- Länge/Regel: Nutzerregel vom 7.12. (Hook in 1,5 s, Ziel 15 bis 20 s, höchstens 45 gesprochene Wörter, Bild vor Text). In der Produktion gilt tatsächlich noch 55 bis 80 Wörter (skript-regeln.md, pruefe_skript.py); die Videos sind meist 24 bis 28 s lang. Haltedauer im Median 6,5 s, kein Reel erreicht 15 bis 20 s. Caption: genau 5 Hashtags.
- Themen: Alltagswissen (Küche, Haushalt, Technik, Energie, Wohnen), per Firecrawl recherchiert; keine Medizin. Kategorien alle gleich (keine belastbare Datenlage). Vermutung des Analysten: konkrete Probleme mit möglichem Schaden oder Ärger (Schimmel, Feuchte) laufen besser als Spartipps zu Geräten; kleine Stichprobe, nur 4 von 42 wertbaren Reels über 240 Aufrufe.
- Aufrufe insgesamt flach: Median etwa 130 je Reel. Referenz: Heizung entlüften 1.215 (3d), Bananen 425 (flat), bestes Text-Reel Schimmel hinter dem Schrank 244.
- Bedarf (Nutzerregel 11.12.): Vorrat nur für 2 Tage, automatische Produktion 3 Mal täglich, höchstens 4 geprüfte Skripte auf Halde, 2 Skripte je Lauf. Stand 21.12.: 3 offene Videos (1,5 Tage), 1 geprüftes Skript, Ampel grün.
- Konto: 28 Follower (21.12.), 105 Medien. Meta-Token: Warnung ab 3.1.2027, Ablauf rechnerisch ca. 10.1.2027.

## Offene Fragen
- Längen-Test (Analyst-Empfehlung): Skripte auf höchstens 45 Wörter umstellen und die nächsten 10 Text-Reels mit den 14 langen (24,5 s und länger) vergleichen. Dafür müssten skript-regeln.md und pruefe_skript.py angepasst werden, was der Manager nicht darf. Entscheidung des Nutzers nötig. Der erste, unkontrollierte kurze Block (n=8) zeigte keinen Vorteil für kurz.
- Liegen die selteneren Speicherungen und Shares am Stil text oder am Thema und Alter? Noch nicht trennbar.
- Welche Themenkategorie wirkt am besten? Noch nicht beurteilt (je Kategorie zu wenige vergleichbare Reels).
- Uhrzeit: morgens (n=12) Median 134 Aufrufe, abends 121,5; Abstand klein, nicht parallel zu anderen Tests prüfen.
- Die ältesten Reels fallen aus insights.json (nur die letzten 50 Medien); ihre Werte stehen in der Git-Historie und in den Analystenberichten.

## Protokoll des Managers (neueste oben)
- 21.12.2026: Analystenbericht vom 21.12. aktuell. stil text, stil_test beendet, experiment leer (Längen-Test nicht umsetzbar, braucht Änderung von skript-regeln.md und pruefe_skript.py durch den Nutzer). Hook-Test A 17 / B 15 ohne Sieger → hook_mix abwechselnd. Kategorien gleich, Themenhinweis als Vermutung. skripte_pro_lauf 2, Halde 4. Saisonthemen aktuell, Recycling leer (zu früh). Queue 3 offen, Ampel grün, keine Produktionsaufforderung.
- 16.12.2026: Auf Nutzerhinweis (3d wird nicht produziert) Stil-Test beendet, stil = text, experiment leer, stil_test = beendet.
- 14.12.2026: Analyst „unentschieden“ (flat 12, flat-dunkel 4, 3d 2) → stil flat und stil_test unverändert; Test ruht, Frage an den Nutzer. Hook abwechselnd, Themen gleich. Halde-Ziel -4 → 4 korrigiert, 2 Skripte je Lauf. Keine Produktionsaufforderung (Automatik). Ampel rot (Stand 13.12., Queue unter 6).
- 07.12.2026: Analyst „unentschieden“ (flat 10, flat-dunkel 3, 3d 2) → stil flat bleibt, stil_test = weitere_3d_testen (bis zu 4 von 8 Skripten je Lauf in 3d, nach Kurzregel). Hook abwechselnd, Themen gleich. Vorrat 21 (7 Videos, 14 Skripte), 8 Skripte je Lauf. Produktionsaufforderung an den Nutzer (14 geprüfte, nur 7 Videos offen, Queue reicht bis 10.12. 18:30). Ampel gelb (Stand 6.12.).
- 30.11.2026: Stil bleibt flat, stil_test unverändert (noch keine wertbaren Reels; Analyst: unentschieden). Stil-Test mit drei Gruppen als aktives Experiment eingetragen (Tendenz ab 6, Entscheidung ab 10 je Gruppe). Hook abwechselnd, Themen gleich, 8 Skripte je Lauf (Vorrat 19, Ziel 20). Produktionsaufforderung an den Nutzer (8 geprüfte Skripte; Queue mit 11 Videos reicht bis 5.12. 18:30). Ampel grün (Stand 29.11.).
- 27.11.2026: Kein Analystenbericht (claude/auswertung.md fehlt). Stil bleibt flat (Stil-Test läuft), Hook abwechselnd A und B, Themen gleich gewichtet. Skripte je Lauf 7 → 8 (Vorrat 17, Ziel 20), Halde-Ziel 10. Keine Produktionsaufforderung (0 geprüfte Skripte, 17 Videos offen), Ampel grün.
- 27.11.2026: Startzustand angelegt.
