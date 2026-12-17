# Lab 5.2 – Übung: Stunden je Teilprojekt und Aktivität

**Ändert das Programm „Plattform <Kürzel>“?** Ja — im Programm liegt danach der gespeicherte Bericht; dazu entsteht eine Excel-Datei.

## Ausgangslage

Die Programmleitung braucht für den Monatsbericht die Stunden je Teilprojekt und Leistungsart. Grundlage sind die drei Buchungen aus Lab 5.1 im eigenen Programm „Plattform <Kürzel>“:

| Arbeitspaket | Teilprojekt | Stunden |
| --- | --- | --- |
| I2 Racks und Netzwerk installieren | Infrastruktur | 3,5 h (Stunden) |
| I3 Virtualisierung einrichten | Infrastruktur | 2 h |
| P1 Anforderungen aufnehmen | Self-Service-Portal | 1,5 h |

Die Screenshots zeigen die englische Oberfläche; englische Beschriftungen stehen in Klammern (deutsche Beschriftung in der Instanz prüfen).

## Aufgaben

### Aufgabe 1: Zeit und Kosten im Programm öffnen

1. Öffne über die Projektauswahl das Programm „Plattform <Kürzel>“, nicht ein Teilprojekt.
2. Klicke im Projektmenü **Zeit und Kosten** (Time and costs).

![Neuer Bericht in Zeit und Kosten mit den Bereichen Filter, Group by, Units und den Schaltflächen Apply, Save, Clear](https://www.openproject.org/docs/user-guide/time-and-costs/reporting/openproject_userguide_timeandcosts_module-83c6689e.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/reporting/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Ein neuer Bericht (New cost report) zeigt die Bereiche **Filter**, **Gruppierung** (Group by) und **Einheiten** (Units).

### Aufgabe 2: Filter auf das Programm im laufenden Monat setzen

1. Klappe den Bereich **Filter** auf.
2. Wähle bei **Projekt** (Project) den Wert „Plattform <Kürzel>“.
3. Wähle beim Projektfilter einen Operator mit Unterprojekten.
4. Wähle bei **Datum** (Date (Spent)) den Operator `>=`.
5. Trage als Datum den 1. Tag des laufenden Monats ein.
6. Entferne weitere Filter (z. B. Activity) mit **×**.

![Filterbereich mit Project, Date (Spent) und Activity](https://www.openproject.org/docs/user-guide/time-and-costs/reporting/openproject_userguide_timeandcosts_module_filter-ded49a48.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/reporting/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Kein Operator mit Unterprojekten: „Infrastruktur“ und „Self-Service-Portal“ zusätzlich als Werte aufnehmen.

Hinweis: Die Buchungen aus Lab 5.1 tragen das heutige Datum und liegen damit im Zeitraum.

### Aufgabe 3: Zeilen nach Projekt und Spalten nach Aktivität gruppieren

1. Klappe den Bereich **Gruppierung** (Group by) auf.
2. Entferne vorhandene Einträge mit **×**.
3. Wähle bei **Zeilen** (Rows) → **Add Group-by Attribute** → **Projekt** (Project).
4. Wähle bei **Spalten** (Columns) → **Add Group-by Attribute** → **Aktivität** (Activity).
5. Wähle bei **Einheiten** (Units) **Stunden** (Labor).
6. Klicke **Anwenden** (Apply).

![Gruppierung mit Columns und Rows und der Liste Add Group-by Attribute](https://www.openproject.org/docs/user-guide/time-and-costs/reporting/openproject_userguide_timeandcosts_groupby-20b257eb.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/reporting/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Ohne **Anwenden** (Apply) bleibt die alte Ansicht stehen.

### Aufgabe 4: Bericht als „Stunden je Teilprojekt und Aktivität“ speichern

1. Klicke **Speichern** (Save) bzw. **Bericht speichern unter** (Save report as…).
2. Gib den Namen `Stunden je Teilprojekt und Aktivität` ein.
3. Wähle **Öffentlich** (Public), damit das Team den Bericht sieht.
4. Bestätige den Dialog.

![Gespeicherter Bericht mit Gruppierung in Zeilen und Spalten und den Schaltflächen Save und Save report as](https://www.openproject.org/docs/user-guide/time-and-costs/reporting/Time-costs-reports-columns-rows-d9f5146c.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/reporting/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Der Bericht steht links in der Seitenleiste.

### Aufgabe 5: Bericht als Excel-Datei exportieren

1. Klicke oben rechts **Export XLS** (XLS = Excel-Dateiformat).
2. Speichere die Datei.
3. Öffne die Datei in Excel.

![Schaltfläche Export XLS im Bericht](https://www.openproject.org/docs/user-guide/time-and-costs/reporting/openproject_userguide_timeandcosts_export_excel_button-de5043bd.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/reporting/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Die Datei zeigt eine Zeile je Buchung, nicht die Gruppierung des Berichts.

## Checkpoint

- Der Bericht zeigt zwei Zeilen, „Infrastruktur“ mit 5,5 h und „Self-Service-Portal“ mit 1,5 h, und eine Spalte je verwendeter Aktivität.
- Die Gesamtsumme unten rechts lautet 7 h. Steht dort 5,02 h, ist die Stoppuhr-Buchung aus Lab 5.1 nicht auf 2 h korrigiert.
- „Stunden je Teilprojekt und Aktivität“ steht in der Seitenleiste von Zeit und Kosten.

## Abschlusskriterien

- Gespeicherter, öffentlicher Bericht im Programm „Plattform <Kürzel>“ mit Filter Programm inkl. Unterprojekte und laufendem Monat.
- Excel-Datei mit den drei Buchungen, eine Zeile je Buchung (3,5 h, 2 h, 1,5 h).

## Fallback

- Buchungen aus Lab 5.1 fehlen: Stand nach Lab 5.1 per Skript nachziehen, `python3 stand.py … --kuerzel <Kürzel> --nach 5.1` aus `output/project/stand/`. Anleitung und API-Token (Zugangsschlüssel für die Programmierschnittstelle API, über die das Skript arbeitet): [Projektstand per Skript nachziehen](../../project/stand/README.md). Das Skript bucht alle drei Einträge mit der Standard-Aktivität der Instanz; der Bericht zeigt dann eine Aktivitätsspalte.
- Excel-Export blockiert (z. B. Download gesperrt): Export PDF timesheet nutzen oder den Bericht im Browser zeigen. Einschränkung: Der PDF-Stundenzettel enthält nur Zeitbuchungen und keine Gruppierung.
