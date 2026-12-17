# Lab 3.1: Zeitplan und Meilensteine im Gantt

**Leitfragen:**

<details>
<summary>Was zeigt ein Balkenplan, was eine Liste nicht zeigt?</summary>

Dauer, Überschneidungen, Reihenfolge und Lücken: Die Liste nennt Termine, der Balkenplan macht sie als Länge und Lage auf einer Zeitachse sichtbar.

</details>

<details>
<summary>Woran erkennt eine Leitung auf einen Blick, ob ein Termin wackelt?</summary>

Der Meilenstein rückt nach hinten, oder ein Balken ragt über das Ende seiner Phase hinaus.

</details>

- Das Gantt-Diagramm (Balkenplan mit Zeitachse) zeigt die Arbeitspakete aus Lab 2.1 als Balken: links die Liste, rechts die Zeitachse.
- Der Plan ist keine eigene Datei wie in Microsoft Project (MS Project, Planungsprogramm von Microsoft), sondern eine gefilterte Arbeitspaketliste mit Balken. Wer im Gantt ein Datum ändert, ändert das Arbeitspaket.

## Steckbrief Gantt-Diagramm

| Frage | Antwort |
| --- | --- |
| Was ist es? | Balkenplan: Arbeitspakete als Balken auf einer Zeitachse. Benannt nach Henry Gantt, US-Ingenieur, der diese Darstellung in den 1910er-Jahren bekannt machte (Quelle: Wikipedia, abgerufen am 16.12.2026). |
| Wann einsetzen? | Sobald Termine, Reihenfolge und Stichtage zählen. Nicht für reine Aufgabenlisten ohne Datum. |
| Typische Einsätze | Projektplan, Meilensteine für das Steuerungsgremium, Verschiebungen sichtbar machen, Übersicht über ein Programm. |
| So funktioniert es | Modul „Gantt-Diagramme“: Balken ziehen ändert Start und Ende im Arbeitspaket. Eine Phase folgt automatisch ihren Aufgaben. |
| Alternativen | Microsoft Project (eigene Datei, eine Person plant), Excel (kein Live-Stand), Jira Timeline und Plans (projektübergreifend erst ab Jira Premium). |
| Best Practices | Meilensteine für Stichtage setzen, Aufwand nur auf Aufgaben, Zeitplan als Ansicht speichern, arbeitsfreie Tage vorab von der Administration festlegen lassen. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Gantt-Diagramm | Ansicht, die jedes Arbeitspaket als Balken zwischen Start und Ende auf einer Zeitachse zeigt, wie ein Wandkalender mit Klebestreifen; benannt nach Henry Gantt (US-Ingenieur, 1910er, Wikipedia). |
| Balken | Arbeitspaket mit Start und Ende, z. B. eine Aufgabe oder eine Phase. |
| Sammelbalken | Balken einer Phase, der die Spanne aller Kind-Arbeitspakete umfasst (in MS Project: Sammelvorgang). |
| Meilenstein | Arbeitspaket vom Typ Meilenstein mit genau einem Datum, im Gantt als Raute; markiert einen Termin, keine Arbeit. |
| Dauer | Anzahl der Arbeitstage zwischen Start und Ende, beide Tage mitgezählt. |
| Arbeitstag / arbeitsfreier Tag | Arbeitstage zählen für die Dauer; an arbeitsfreien Tagen (z. B. Samstag, Sonntag, Feiertag) beginnt und endet nichts. Legt die Administration für die ganze Instanz fest. |
| KW | Kalenderwoche nach ISO-Zählung (Woche beginnt montags); KW 2 im Jahr 2027 = 11.–17.01.2027. |
| Zoom | Maßstab der Zeitachse, von Tagen bis Jahren. |

## Gantt-Diagramm in OpenProject

Das Modul heißt im Projektmenü „Gantt-Diagramme“ (Gantt charts). Es zeigt dieselben Arbeitspakete wie das Modul Arbeitspakete, nur mit Zeitachse.

![Projektmenü mit dem Modul Gantt-Diagramme, rechts Arbeitspakete als Balken](https://www.openproject.org/docs/getting-started/gantt-chart-introduction/openproject-user-guide-select-gantt-charts-module-9823132f.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/gantt-chart-introduction/), abgerufen am 16.12.2026 · englische Oberfläche._

- Filter, Gruppierung und gespeicherte Ansichten funktionieren wie in der Arbeitspaketliste aus Lab 2.1.
- Ein gespeicherter Zeitplan ist eine gespeicherte Ansicht: Filter, Spalten und Zoom unter einem Namen.
- Über das Modul „Gantt-Diagramme“ im globalen Menü (Lab 1.2) lassen sich mehrere Projekte in einem Plan zeigen.

## Balken, Sammelbalken und Raute

| Symbol im Gantt | Typ | Was es zeigt |
| --- | --- | --- |
| Balken | Aufgabe | Start bis Ende einer Arbeit |
| Sammelbalken (Klammer) | Phase mit Kindern | früheste Kind-Aufgabe bis späteste Kind-Aufgabe |
| Raute | Meilenstein | ein einziger Termin, z. B. „Go-Live Infrastruktur“ |

Ein Arbeitspaket mit Kindern, z. B. eine Phase, steht standardmäßig auf automatischer Terminplanung: Seine Termine ergeben sich aus dem frühesten Start und dem spätesten Ende der Kinder und wandern mit, wenn sich eine Aufgabe verschiebt ([Set and change dates](https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/), abgerufen am 16.12.2026). Wird die Phase auf manuell gestellt, behält sie ihre eigenen Termine; ihre Klammer färbt sich dann rot, wenn Kinder außerhalb dieser Termine liegen. Manuelle und automatische Planung im Detail: Lab 3.2.

![Datumsauswahl eines Meilensteins mit einem einzigen Datum](https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/openproject_user_guide_date_picker_milestone-dcee5e55.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/), abgerufen am 16.12.2026 · englische Oberfläche._

Ein Meilenstein hat in der Datumsauswahl nur ein Datum. Bei einer Aufgabe ergibt zweimal derselbe Tag ebenfalls einen eintägigen Termin.

## Termine im Gantt setzen und ändern

| Aktion | Wirkung |
| --- | --- |
| Datum anklicken, Start und Ende wählen | Termin genau setzen, z. B. aus einer Aufgabenliste |
| Balken in der Mitte ziehen | ganzen Termin verschieben, Dauer bleibt |
| Pfeil an einem Balkenende ziehen | Start oder Ende ändern, Dauer ändert sich |
| Zoom mit + und − über dem Gantt | Maßstab von Tagen bis Jahren |
| Auto-Zoom (Auto zoom) | Maßstab passt sich der Fensterbreite an |

![Gantt-Diagramm mit Zoom-Schaltflächen über der Zeitachse](https://www.openproject.org/docs/user-guide/gantt-chart/openproject-user-guide-gantt-charts-zoom-8ce2ddb8.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/gantt-chart/), abgerufen am 16.12.2026 · englische Oberfläche, älterer Oberflächenstand (2024)._

## Arbeitstage und arbeitsfreie Tage

- Standard: Montag bis Freitag sind Arbeitstage. Feiertage trägt die Administration instanzweit ein (Administration → Calendars and dates; deutsche Beschriftung in der Instanz prüfen).
- Die Dauer zählt nur Arbeitstage: Donnerstag bis Montag sind 3 Tage.
- Ein Balken kann an einem arbeitsfreien Tag weder beginnen noch enden. In der Tagesansicht sind diese Tage dunkler hinterlegt.
- Der Schalter „Nur Arbeitstage“ (Working days only) in der Datumsauswahl ist standardmäßig an. Ausgeschaltet zählen Wochenenden für dieses eine Arbeitspaket mit, etwa für einen Umzug am Samstag.

![Datumsauswahl mit Schalter „Working days only“ und gesperrten Wochenendtagen](https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/openproject_user_guide_date_picker_working_days_only-dd218c26.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/), abgerufen am 16.12.2026 · englische Oberfläche._

## Für Jira- und MS-Project-Erfahrene

| Bisher | In OpenProject |
| --- | --- |
| MS-Project-Vorgang, Jira-Issue (Aufgabe in Jira, der Aufgabenverwaltung von Atlassian) | Arbeitspaket |
| Sammelvorgang (MS Project), Epic (Jira) | Eltern-Arbeitspaket, z. B. Phase, mit Kind-Arbeitspaketen |
| Meilenstein | Arbeitspaket vom Typ Meilenstein |
| Plan als eigene Datei (MS Project) | gespeicherte Gantt-Ansicht über die Arbeitspakete im Projekt |
| Jira Timeline / Plans (Zeitleiste, projektübergreifend nur mit Plans) | Gantt-Diagramm, projektübergreifend über das globale Menü |

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Gantt-Diagramme fehlt im Projektmenü | Modul im Teilprojekt nicht aktiviert | Projekteinstellungen → Module → Gantt-Diagramme anhaken (Lab 1.3) |
| Balken lässt sich nicht auf einen Samstag legen | arbeitsfreier Tag | Arbeitstag wählen; „Nur Arbeitstage“ nur in begründeten Ausnahmen ausschalten |
| Phasenbalken lässt sich nicht ziehen | Phase plant automatisch aus ihren Kindern | Aufgaben verschieben, die Phase folgt |
| Meilenstein erscheint als Balken | falscher Typ gewählt | Typ im Arbeitspaket auf Meilenstein ändern |
| Zoom oder Filter beim nächsten Öffnen weg | Ansicht nicht gespeichert | ⋯ → Speichern unter …, spätere Änderungen mit dem Speichern-Symbol |
| Falsches Datum gesetzt | Tippfehler oder Balken verrutscht | Datum anklicken und neu wählen; der Reiter „Aktivität“ im Arbeitspaket zeigt die alten Werte |
| Datum lässt sich nicht ändern | Rolle ohne Recht zum Bearbeiten, z. B. Leser (Lab 2.2) | Projektadmin um die Rolle Mitglied bitten |

## Fazit

- Gantt ist eine Ansicht auf Arbeitspakete, kein separater Plan: Datum im Balken = Datum im Arbeitspaket.
- Aufgaben sind Balken, Phasen Sammelbalken aus ihren Kindern, Meilensteine Rauten mit einem Datum.
- Dauer zählt Arbeitstage; arbeitsfreie Tage legt die Administration fest.

In der Übung entsteht der Zeitplan des Teilprojekts „Infrastruktur“ mit dem Meilenstein „Go-Live Infrastruktur“.
