# Lab 5.2 – Lösung: Stunden je Teilprojekt und Aktivität

Annahme für die Aktivitäten wie in Lab 5.1: I2 und I3 mit „Umsetzung“, P1 mit „Beratung“. In anderen Instanzen heißen die Aktivitäten anders; Zeilen und Summen bleiben gleich.

## Aufgabe 1: Zeit und Kosten im Programm öffnen

Der Bericht wird im Programm „Plattform <Kürzel>“ geöffnet, nicht in einem Teilprojekt: Nur von dort aus lassen sich beide Teilprojekte in einen Bericht nehmen. Die Brotkrümelleiste (Pfadanzeige oben über dem Seitentitel) zeigt „Plattform <Kürzel> / Zeit und Kosten“.

## Aufgabe 2: Filter auf das Programm im laufenden Monat setzen

| Filter | Operator | Wert |
| --- | --- | --- |
| Projekt (Project) | mit Unterprojekten | Plattform <Kürzel> |
| Datum (Date (Spent)) | `>=` | 1. Tag des laufenden Monats |

Alternative mit gleichem Ergebnis: Projekt „ist“ (is) mit den drei Werten „Plattform <Kürzel>“, „Infrastruktur“, „Self-Service-Portal“.

## Aufgabe 3: Zeilen nach Projekt und Spalten nach Aktivität gruppieren

| Bereich | Einstellung |
| --- | --- |
| Zeilen (Rows) | Projekt (Project) |
| Spalten (Columns) | Aktivität (Activity) |
| Einheit (Units) | Labor (Stunden) |

Erwartetes Ergebnis nach Anwenden (Apply):

| Projekt | Umsetzung | Beratung | Summe |
| --- | --- | --- | --- |
| Infrastruktur | 5,5 h (Stunden) | – | 5,5 h |
| Self-Service-Portal | – | 1,5 h | 1,5 h |
| **Summe** | **5,5 h** | **1,5 h** | **7,0 h** |

Das Programm selbst erscheint nicht als Zeile, weil darauf nichts gebucht ist. Genau so soll es sein: Stunden liegen auf den Aufgaben der Teilprojekte.

## Aufgabe 4: Bericht als „Stunden je Teilprojekt und Aktivität“ speichern

- Name: „Stunden je Teilprojekt und Aktivität“, öffentlich.
- Platz: Seitenleiste von Zeit und Kosten, unter den öffentlichen Berichten (Public cost reports).
- Der Bericht rechnet bei jedem Öffnen neu.
- Nächster Monat: nur den Datumsfilter ändern.

![Gespeicherter Bericht der Dokumentation mit Gruppierung in Zeilen und Spalten und Gesamtsumme](https://www.openproject.org/docs/user-guide/time-and-costs/reporting/Time-costs-reports-columns-rows-d9f5146c.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/reporting/), abgerufen am 16.12.2026 · englische Oberfläche. Das Bild zeigt einen Beispielbericht der Dokumentation mit anderen Gruppierungen, nicht die Nordwind-Zahlen._

## Aufgabe 5: Bericht als Excel-Datei exportieren

Die Datei enthält eine Zeile je Buchung, ohne die Gruppierung des Berichts:

| Datum (Date (Spent)) | Aktivität (Activity) | Gebucht auf (Logged for) | Kommentar (Comment) | Projekt (Project) | Stunden (Units) |
| --- | --- | --- | --- | --- | --- |
| heute | Umsetzung | Task #…: Racks und Netzwerk installieren | Racks aufgebaut | Infrastruktur | 3,5 |
| heute | Umsetzung | Task #…: Virtualisierung einrichten | Cluster eingerichtet | Infrastruktur | 2,0 |
| heute | Beratung | Task #…: Anforderungen aufnehmen | Workshop Fachbereich | Self-Service-Portal | 1,5 |

„Task“ ist der Typ Aufgabe in englischer Oberfläche, `#…` die Nummer des Arbeitspakets. Dazu kommen die Spalten Person (User), Kostenart (Cost type) und Kosten (Costs); die Kosten sind 0, solange kein Stundensatz hinterlegt ist. Die Summe je Teilprojekt entsteht in Excel mit einer Pivot-Tabelle (Zeilen Projekt, Spalten Aktivität, Werte Summe der Stunden).

![Exportierte Excel-Datei der Dokumentation mit einer Zeile je Buchung](https://www.openproject.org/docs/user-guide/time-and-costs/reporting/openproject_userguide_timeandcosts_module_xls_report-51dd467a.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/reporting/), abgerufen am 16.12.2026 · englische Oberfläche._

## Häufige Abweichungen

| Abweichung | Ursache | Korrektur |
| --- | --- | --- |
| Nur eine Spalte für alle Stunden | alle Buchungen mit derselben Aktivität, z. B. nach dem Skript-Fallback | kein Fehler; Zeilen und Summe 7 h stimmen |
| Nur „Infrastruktur“ oder nur „Self-Service-Portal“ als Zeile | Bericht im Teilprojekt statt im Programm geöffnet, oder Filter ohne Unterprojekte | Programm öffnen, Projektfilter wie in Aufgabe 2 |
| Summe 5,02 h statt 7 h | Stoppuhr-Buchung aus Lab 5.1 nicht auf 2 h korrigiert | Buchung an I3 korrigieren (Lab 5.1, Häufige Abweichungen) |
| Zusätzliche Zeile „Plattform <Kürzel>“ | Stunden direkt auf ein Arbeitspaket im Programm gebucht | Buchung auf die Aufgabe im Teilprojekt verschieben (Lab 5.1) |
| Bericht nach dem Neuladen weg | nicht gespeichert | Aufgabe 4 wiederholen |
