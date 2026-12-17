# Lab 5.2: Stunden auswerten

**Leitfragen:**

<details>
<summary>Welche Auswertung wird heute am Monatsende von Hand in Excel gebaut?</summary>

Meist Stunden je Projekt, Person und Leistungsart, für Abrechnung und Steuerung. In OpenProject entsteht diese Tabelle als gespeicherter Bericht im Modul Zeit und Kosten.

</details>

<details>
<summary>Was fehlt in den Zahlen, wenn Stunden auf der falschen Ebene gebucht werden?</summary>

Die Zuordnung zu Aufgabe, Phase oder Teilprojekt. Der Bericht ist nur so gut wie die Struktur und die Buchungen darunter.

</details>

- Ein Bericht in Zeit und Kosten fasst Zeitbuchungen nach Filtern zusammen und gruppiert sie in Zeilen und Spalten.
- Im Programm ausgeführt, umfasst er alle Teilprojekte: Hier zahlt sich die Struktur aus Lab 1.3 aus.

## Steckbrief Bericht „Zeit und Kosten“

| Frage | Antwort |
| --- | --- |
| Was ist es? | Gespeicherte Auswertung der Zeitbuchungen im Modul Zeit und Kosten: Filter wählen die Buchungen, Zeilen und Spalten summieren sie wie eine Pivot-Tabelle in Excel. Enthalten in der Community-Edition. |
| Wann einsetzen? | Für Monatsbericht, Abrechnung und Programmsteuerung. Nicht für Aufgabenstand oder Termine, dafür sind Arbeitspaketliste und Gantt da. |
| Typische Einsätze | Stunden je Teilprojekt und Aktivität, je Person oder je Monat; Stundenzettel als PDF-Nachweis; Rohdaten als Excel-Datei. |
| So funktioniert es | `Projektmenü → Zeit und Kosten` → Filter mit Unterprojekten → Zeilen und Spalten wählen → Anwenden → öffentlich oder privat speichern. |
| Alternativen | Tempo-Berichte in Jira, Pivot-Tabelle in Excel aus einem Export (jeden Monat Handarbeit), Power BI von Microsoft über Export oder API (eigener Aufbau nötig). |
| Best Practices | Den Bericht im Programm öffnen, damit alle Teilprojekte zählen. Einmal bauen und speichern, monatlich nur den Zeitraum ändern; der Excel-Export übernimmt die Gruppierung nicht. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Bericht (cost report) | Gespeicherte Auswertung im Modul Zeit und Kosten: Filter, Gruppierung und Einheit, jederzeit neu berechnet. |
| Filter | Bedingung, welche Buchungen zählen, z. B. Projekt, Zeitraum, Person, Aktivität. |
| Gruppierung (Group by) | Merkmal, nach dem summiert wird; in Zeilen (Rows) oder Spalten (Columns), wie bei einer Pivot-Tabelle in Excel (Funktion, die Zeilen nach Merkmalen gruppiert und summiert). |
| Einheit (Units) | Was summiert wird: Stunden (Labor), Geldwert (Cash value) oder einzelne Kostenarten. |
| Kostenart | Sachkosten, die neben Stunden gebucht werden, z. B. Reisekosten oder Material; legt die Administration an. |
| Öffentlicher Bericht | Für alle im Projekt sichtbar; ein privater Bericht nur für die Person, die ihn gespeichert hat. |
| XLS | Excel-Dateiformat; Ziel des Exports. |
| Stundenzettel (Timesheet) | Liste der gebuchten Stunden je Tag, z. B. als Nachweis für die Abrechnung. |

## Aufbau eines Berichts in Zeit und Kosten

Aufruf: Projektmenü → Zeit und Kosten. Die Seite hat drei Bereiche und mehrere Schaltflächen. Englische Beschriftungen stehen in Klammern (deutsche Beschriftung in der Instanz prüfen).

| Bereich | Inhalt |
| --- | --- |
| Filter (Filter) | Projekt, Datum (Date (Spent)), Person, Aktivität, Arbeitspaket u. a.; weitere über „Add filter“ |
| Gruppierung (Group by) | Spalten (Columns) und Zeilen (Rows), je über „Add Group-by Attribute“; Reihenfolge per Ziehen |
| Einheiten (Units) | Labor = Stunden, Cash value = Geldwert (Stunden × Stundensatz plus Sachkosten); ohne hinterlegten Stundensatz ist der Geldwert 0 |
| Schaltflächen | Anwenden (Apply), Speichern (Save), Zurücksetzen (Clear); oben Export XLS und Export PDF timesheet |

![Neuer Bericht in Zeit und Kosten mit Filter, Gruppierung, Einheiten und den Schaltflächen Apply, Save, Clear](https://www.openproject.org/docs/user-guide/time-and-costs/reporting/openproject_userguide_timeandcosts_module-83c6689e.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/reporting/), abgerufen am 16.12.2026 · englische Oberfläche._

Gespeicherte Berichte stehen links in der Seitenleiste, getrennt nach öffentlichen (Public cost reports) und privaten Berichten (Private cost reports).

## Programmsicht über alle Teilprojekte

Der Projektfilter kann Unterprojekte ein- oder ausschließen und mehrere Projekte gleichzeitig enthalten. Damit wird aus einem Bericht im Programm „Plattform <Kürzel>“ die Summe über „Infrastruktur“ und „Self-Service-Portal“.

| Frage der Leitung | Filter | Zeilen | Spalten |
| --- | --- | --- | --- |
| Stunden je Teilprojekt und Leistungsart | Programm inkl. Unterprojekte, Monat | Projekt | Aktivität |
| Wer hat wie viel gebucht? | Programm inkl. Unterprojekte, Monat | Person | Projekt |
| Wie verteilen sich die Stunden über die Monate? | ein Teilprojekt, Quartal | Arbeitspaket | Monat (Month (Spent)) |

![Bericht mit Stunden gruppiert in Zeilen und Spalten mit Summen](https://www.openproject.org/docs/user-guide/time-and-costs/reporting/Time-costs-reports-columns-rows-d9f5146c.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/reporting/), abgerufen am 16.12.2026 · englische Oberfläche._

## Export nach Excel und als Stundenzettel

| Export | Inhalt | Grenze |
| --- | --- | --- |
| Export XLS | Buchungen nach den gesetzten Filtern, in der gewählten Einheit | Gruppierung wird nicht übernommen; in Excel neu aufbauen, z. B. als Pivot-Tabelle |
| Export PDF timesheet | Stundenzettel als PDF, nur Zeitbuchungen | keine Kosten, keine Gruppierung; Buchungen desselben Tages stehen zusammengefasst in einer Zeile |

Quelle: [Time and cost reporting](https://www.openproject.org/docs/user-guide/time-and-costs/reporting/), abgerufen am 16.12.2026.

Die Excel-Datei enthält eine Zeile je Buchung mit Datum, Person, Aktivität, Arbeitspaket, Kommentar, Projekt und Stunden. Diese Rohdaten eignen sich für eigene Auswertungen, z. B. eine Pivot-Tabelle mit Zeilen Projekt und Spalten Aktivität.

Power BI, das Auswertungs- und Dashboard-Werkzeug von Microsoft, ist nicht Teil dieser Schulung. Die Daten dafür kommen aus dem Export oder über die Programmierschnittstelle (API, Schnittstelle für andere Programme, Modul 6).

## Stunden in der Arbeitspaketliste

Auch die Arbeitspaketliste summiert, ohne eigenen Bericht:

- Im Programm die Liste öffnen, Projekte einbeziehen (Include projects) → alle Unterprojekte (Include all sub-projects).
- Ansicht konfigurieren (Configure view) → Spalte „Gebuchte Zeit“ (Spent time) ergänzen, Summen anzeigen (Display sums).
- Eltern-Arbeitspakete wie Phasen zeigen die Summe ihrer Kinder; als Ansicht speichern wie in Lab 2.1.

Der Bericht eignet sich für Leistungsarten und Zeiträume, die Liste für den Blick auf einzelne Aufgaben.

## Checkliste für die Leistungserfassung

- **Programm** als oberstes Projekt, **Teilprojekte** für getrennte Zahlen und Rechte (Lab 1.3).
- **Phasen** als Eltern-Arbeitspakete, **Stunden** nur auf Aufgaben (Lab 2.1, Lab 5.1).
- **Aktivitäten** (Leistungsarten) einheitlich festlegen, durch die Administration.
- **Bericht** einmal bauen, speichern, monatlich nur den Zeitraum ändern.
- **Vorlage** für wiederkehrende Projekte (Lab 5.3).

> **Merksatz:** Die Auswertung stimmt nur so gut wie die Struktur: Struktur zuerst, dann Plan, dann Zahlen.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Bericht zeigt nur 0 h (Stunden) oder ist leer | Zeitraum passt nicht zu den Buchungen, oder Bericht im falschen Projekt geöffnet | Filter Datum prüfen; Bericht im Programm „Plattform <Kürzel>“ öffnen |
| Nur ein Teilprojekt erscheint | Projektfilter ohne Unterprojekte | Unterprojekte einschließen oder beide Teilprojekte in den Filter aufnehmen |
| Änderungen an Filter oder Gruppierung wirken nicht | Anwenden (Apply) nicht geklickt | nach jeder Änderung Apply |
| Excel-Datei ohne Zeilen und Spalten wie im Bericht | Export übernimmt die Gruppierung nicht | in Excel als Pivot-Tabelle gruppieren |
| Gespeicherter Bericht für das Team unsichtbar | privat gespeichert | beim Speichern öffentlich wählen |
| Geldwert (Cash value) zeigt 0 | kein Stundensatz hinterlegt | Einheit Labor (Stunden) wählen; Stundensätze pflegt die Administration |
| Zeit und Kosten fehlt im Projektmenü | Modul im Programm nicht aktiviert | `Projekteinstellungen → Module → Zeit und Kosten` (Lab 1.3) |

## Fazit

- Ein Bericht im Programm wertet alle Teilprojekte gemeinsam aus.
- Filter bestimmen, was zählt; Zeilen und Spalten, wie summiert wird.
- Einmal speichern, monatlich wiederverwenden, bei Bedarf nach Excel exportieren.

In der Übung entsteht der Bericht „Stunden je Teilprojekt und Aktivität“ über das eigene Programm.
