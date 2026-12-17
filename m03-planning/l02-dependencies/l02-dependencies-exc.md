# Lab 3.2 – Übung: Terminkette, die sich selbst verschiebt

**Ändert die Nordwind-Projektbasis?** Ja — Kette und neue Termine bleiben; Lab 3.3 plant die Personen auf dieser Grundlage.

## Ausgangslage

Der Lieferant meldet: Die Server-Hardware kommt fünf Arbeitstage später. Im Teilprojekt „Infrastruktur“ stehen die vier Aufgaben und der Meilenstein mit Terminen aus Lab 3.1, alle noch in manueller Terminplanung und ohne Beziehungen.

| Nr. | Arbeitspaket | Start | Ende | bekommt als Vorgänger |
| --- | --- | --- | --- | --- |
| I1 | Server-Hardware bestellen | 11.01.2027 | 13.01.2027 | – (Anfang der Kette) |
| I2 | Racks und Netzwerk installieren | 14.01.2027 | 27.01.2027 | I1 |
| I3 | Virtualisierung einrichten | 28.01.2027 | 08.02.2027 | I2 |
| I4 | Sicherheitsabnahme | 09.02.2027 | 11.02.2027 | I3 |
| I5 | Go-Live Infrastruktur (Meilenstein) | 12.02.2027 | 12.02.2027 | I4 |

Nummern und Termine: [szenario-plattform-2027.md](../../project/szenario-plattform-2027.md). Alle Termine in dieser Übung zählen Arbeitstage Montag bis Freitag.

## Aufgaben

### Aufgabe 1: Vorgänger für „Racks und Netzwerk installieren“ (I2) setzen

1. Öffne das Arbeitspaket „Racks und Netzwerk installieren“ (I2).
2. Öffne den Reiter **Beziehungen** (Relations).
3. Klicke **+ Beziehung** (+ Relation) → **Vorgänger** (Predecessor (before)).
4. Suche „Server-Hardware bestellen“ (I1) und wähle den Treffer.
5. Klicke **Speichern**.

![Reiter Beziehungen mit der Schaltfläche zum Hinzufügen einer Beziehung](https://www.openproject.org/docs/user-guide/work-packages/work-package-relations-hierarchies/openproject_user_guide_wp_add_relations_button-070c19b1.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-relations-hierarchies/), abgerufen am 16.12.2026 · englische Oberfläche._

![Auswahl der Beziehungsart, darunter Predecessor (before) und Successor (after)](https://www.openproject.org/docs/user-guide/work-packages/work-package-relations-hierarchies/openproject_user_guide_wp_add_relations_form-09d530d9.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-relations-hierarchies/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Die Beziehung entsteht immer im späteren Paket: I2 bekommt I1 als Vorgänger, nicht umgekehrt.

### Aufgabe 2: Kette bis „Go-Live Infrastruktur“ (I5) verlängern

1. Gib „Virtualisierung einrichten“ (I3) den Vorgänger I2 (Schritte wie in Aufgabe 1).
2. Gib „Sicherheitsabnahme“ (I4) den Vorgänger I3.
3. Gib „Go-Live Infrastruktur“ (I5) den Vorgänger I4.

Ergebnis: Im Gantt erscheinen Pfeile zwischen den Balken; noch verschiebt sich nichts, weil alle Pakete manuell geplant sind.

### Aufgabe 3: I2 bis I5 auf automatische Terminplanung stellen

1. Öffne „Racks und Netzwerk installieren“ (I2).
2. Klicke auf das Feld **Datum**.
3. Stelle den Schalter **Terminplanung** (Scheduling mode) auf **Automatisch** (Automatic).
4. Klicke **Speichern**.
5. Wiederhole die Schritte 1 bis 4 für I3, I4 und I5.

![Datumsauswahl mit Umschalter zwischen manueller und automatischer Planung](https://www.openproject.org/docs/user-guide/gantt-chart/scheduling/openproject_user_guide_gantt_chart_scheduling_mode_switch-04dd26c6.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/gantt-chart/scheduling/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Die Termine bleiben gleich, weil jede Aufgabe schon am Arbeitstag nach ihrem Vorgänger beginnt.

Hinweis: I1 bleibt manuell, es hat keinen Vorgänger.

### Aufgabe 4: „Server-Hardware bestellen“ (I1) um fünf Arbeitstage verlängern

1. Öffne „Server-Hardware bestellen“ (I1).
2. Klicke auf das Feld **Datum**.
3. Lass den Schalter **Nur Arbeitstage** (Working days only) eingeschaltet.
4. Setze die Dauer von 3 auf 8 Tage.
5. Klicke **Speichern**.

![Datumsauswahl mit Schalter „Working days only“](https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/openproject_user_guide_date_picker_working_days_only-dd218c26.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Statt der Dauer lässt sich auch das Ende neu wählen.

### Aufgabe 5: Neuen Go-Live im Gantt prüfen

1. Klicke im Projektmenü auf **Gantt-Diagramme**.
2. Wähle links die Ansicht „Zeitplan Infrastruktur“.
3. Suche die Raute „Go-Live Infrastruktur“.

![Gantt-Diagramm mit Pfeilen zwischen abhängigen Balken](https://www.openproject.org/docs/user-guide/gantt-chart/gantt-chart-a9fd5943.gif)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/gantt-chart/), abgerufen am 16.12.2026 · englische Oberfläche, Animation, älterer Oberflächenstand._

Ergebnis (ohne Feiertage): „Go-Live Infrastruktur“ steht jetzt am **Fr 19.02.2027** statt am 12.02.2027.

## Checkpoint

- Vier Pfeile verbinden die Kette I1 → I2 → I3 → I4 → I5.
- I1 endet eine Woche später als in Lab 3.1.
- I2 bis I4 und die Raute „Go-Live Infrastruktur“ sind um denselben Abstand nach rechts gerückt, ohne dass ihre Termine von Hand geändert wurden.
- Der Sammelbalken der Phase „Aufbau Rechenzentrum“ ist mitgewachsen (jetzt 11.01. bis 18.02.2027).
- „Go-Live Infrastruktur“ steht am Fr 19.02.2027.

## Abschlusskriterien

- Jedes Paket von I2 bis I5 hat genau einen Vorgänger und steht auf „Automatisch“.
- Der Go-Live ist ohne Handänderung auf Fr 19.02.2027 gerutscht.
- Gerechnet ohne Feiertage; trägt die Instanz arbeitsfreie Tage im Zeitraum, liegt der Go-Live entsprechend später.

## Fallback

Fehlt der Stand aus Lab 3.1, lässt er sich per Skript nachziehen: `python3 stand.py … --kuerzel <neues Kürzel> --nach 3.1` (Startstand dieses Labs). `--nach 3.2` legt zusätzlich Kette und automatische Planung an, aber nicht die Verlängerung: Aufgaben 4 und 5 danach von Hand ausführen. Das Skript legt ein neues Programm unter einem neuen Kürzel an und braucht ein API-Token (persönlicher Zugangsschlüssel für die API, die Programmierschnittstelle der Instanz). Anleitung: [stand/README.md](../../project/stand/README.md).

## Wenn etwas fehlt

| Problem | Lösung |
| --- | --- |
| Falsche Beziehung angelegt | Im Reiter **Beziehungen** über das Menü der Beziehung löschen und neu anlegen |
| Zurück zum Stand vor der Verlängerung | Dauer von I1 wieder auf 3 Tage setzen; die Kette rutscht zurück |
