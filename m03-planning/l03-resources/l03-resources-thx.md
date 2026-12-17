# Lab 3.3: Personen über mehrere Arbeitspakete planen

**Leitfragen:**

<details>
<summary>Woran merkt eine Projektleitung heute, dass jemand in drei Projekten gleichzeitig verplant ist?</summary>

Oft erst, wenn Termine platzen: Jedes Projekt plant für sich, eine gemeinsame Sicht über alle Projekte fehlt.

</details>

<details>
<summary>Wer entscheidet, wenn zwei Projekte dieselbe Person brauchen?</summary>

Die Programm- oder Linienleitung. Die Daten dafür liefert die Auslastung je Person über alle beteiligten Projekte.

</details>

- Grundlage jeder Auslastungssicht sind zwei Felder aus Lab 2.1 und 2.2: „Zugewiesen“ (wer arbeitet daran) und „Aufwand“ (geschätzte Stunden).
- Ohne Lizenz reicht die Arbeitspaketliste des Programms, gruppiert nach Person mit Summe. Die Enterprise-Edition zeigt Kapazität zusätzlich grafisch.

## Steckbrief Auslastung von Personen

| Frage | Antwort |
| --- | --- |
| Was ist es? | Der geplante Aufwand je Person in einem Zeitraum, über alle Teilprojekte hinweg. Grundlage sind die Felder „Zugewiesen“ und „Aufwand“. |
| Wann einsetzen? | Wenn eine Person in mehreren Projekten arbeitet und ein Engpass droht. Kein Nachweis geleisteter Stunden: dafür dient die Zeiterfassung aus Lab 5.1. |
| Typische Einsätze | Überlastung vor dem Monat finden, Aufgaben umverteilen, Personalbedarf mit der Linienleitung klären. |
| So funktioniert es | Arbeitspaketliste im Programm öffnen, alle Unterprojekte einbeziehen, nach „Zugewiesen“ gruppieren, Summe des Aufwands anzeigen und den Zeitraum filtern. |
| Alternativen | Teamplaner (Enterprise Basic), Ressourcenmanagement (Enterprise Premium), eine Excel-Matrix oder Jira Plans. |
| Best Practices | Aufwand nur auf Aufgaben, nie auf der Phase eintragen. Jede Aufgabe zuweisen. Überlappungen im Gantt prüfen. Urlaub und Abwesenheit fehlen in dieser Sicht. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Auslastung | geplanter Aufwand einer Person in einem Zeitraum, z. B. 116 Stunden im Januar und Februar. |
| Kapazität | Stunden, die eine Person in einem Zeitraum tatsächlich für Projekte zur Verfügung hat. |
| Gruppieren nach | ordnet die Liste in Blöcke mit gleichem Wert, z. B. ein Block je Person, wie eine Pivot-Zeile in Excel. |
| Summen | Zeile unter jeder Gruppe mit dem addierten Aufwand. |
| Unterprojekte einbeziehen | Die Liste im Programm zeigt auch die Arbeitspakete der Teilprojekte (aus Lab 1.3). |
| Teamplaner | Enterprise-Ansicht: eine Zeile je Person, Aufgaben als Karten im Kalender, per Ziehen umplanbar. |
| Ressourcenmanagement | Enterprise-Modul (Premium, seit Version 18.0), das verfügbare Stunden (Kapazität) gegen geplante Stunden (Bedarf) je Person stellt. |
| Linienleitung | Vorgesetzte Person in der Abteilung (Linie), der die Person fest angehört; im Unterschied zur Projektleitung, die nur für ein Projekt plant. |

## Auslastung mit der Arbeitspaketliste (Community)

Die Liste im Programm zeigt mit eingeschlossenen Unterprojekten alle Arbeitspakete aller Teilprojekte. Gruppiert nach „Zugewiesen“ und mit Summen zeigt sie die Stunden je Person über das ganze Programm.

| Schritt | Pfad (englische Oberfläche in Klammern) |
| --- | --- |
| Unterprojekte einbeziehen | Projekte einbeziehen → Alle Unterprojekte einbeziehen (Include projects → Include all sub-projects) |
| nach Person gruppieren | Anzeigeeinstellungen → Gruppieren nach → Zugewiesen (Configure view → Display settings → Group by) |
| Aufwand summieren | Anzeigeeinstellungen → Summen anzeigen (Display sums) |
| Zeitraum eingrenzen | Filter auf Start oder Ende, z. B. Januar bis Februar 2027 (Lab 2.1) |

Deutsche Beschriftung von „Projekte einbeziehen“ und „Summen anzeigen“ in der Instanz prüfen.

![Dialog der Anzeigeeinstellungen mit Gruppierung und Summen](https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/openproject_user_guide_wp_table_display_settings-c49ea5a6.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/), abgerufen am 16.12.2026 · englische Oberfläche._

![Arbeitspaketliste mit Summenzeile](https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/openproject_user_guide_wp_table_display_sums-28a52c63.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/), abgerufen am 16.12.2026 · englische Oberfläche, Oberflächenstand 2024/25._

Grenzen der Liste:

- Die Summe zeigt Stunden, nicht wann sie anfallen. Ob sich Aufgaben zeitlich überlappen, zeigt das Gantt-Diagramm (Lab 3.1) mit derselben Gruppierung.
- Die Liste kennt keine Kapazität: Urlaub, Teilzeit oder Arbeit außerhalb von OpenProject fehlen.

## Teamplaner und Ressourcenmanagement (Enterprise)

| Weg | Was es zeigt | Edition (Stand 16.12.2026) |
| --- | --- | --- |
| Liste im Programm, gruppiert nach Zugewiesen, Summe Aufwand | Stunden je Person über alle Teilprojekte | Community (kostenlos) |
| Teamplaner | Aufgaben je Person im Kalender, per Ziehen umplanen | Enterprise Basic |
| Ressourcenmanagement | Kapazität gegen Bedarf je Person; neu seit Version 18.0, mit Staffing-Ansicht (Besetzungsplanung: wer ist wann für welches Projekt eingeplant) | Enterprise Premium |

Enterprise Basic und Premium sind kostenpflichtige Stufen der Enterprise-Edition (Kosten in Lab 1.1). Der Teamplaner erspart das Hin- und Herspringen zwischen Liste und Gantt: Überschneidungen je Person sind im Kalender direkt sichtbar und per Ziehen lösbar. Ohne Lizenz zeigt die Instanz statt der Funktion einen Hinweis auf die Enterprise-Edition. Quellen: [Team planner](https://www.openproject.org/docs/user-guide/team-planner/), [Resource management](https://www.openproject.org/docs/user-guide/resource-management/), [Release 18.0.0](https://www.openproject.org/docs/release-notes/18-0-0/), abgerufen am 16.12.2026.

![Teamplaner: eine Zeile je Person, Aufgaben als Karten über mehrere Wochen](https://www.openproject.org/docs/user-guide/team-planner/openproject_user_guide_teamplanner_overview-b6366f6e.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/team-planner/), abgerufen am 16.12.2026 · englische Oberfläche, Enterprise Basic._

![Ressourcenmanagement: Zeitachse je Person mit Kapazität](https://www.openproject.org/docs/user-guide/resource-management/resource-management-users-timeline-5e00b850.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/resource-management/), abgerufen am 16.12.2026 · englische Oberfläche, Enterprise Premium._

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Liste zeigt nur die Pakete des Programms selbst | Unterprojekte nicht einbezogen | Projekte einbeziehen → Alle Unterprojekte einbeziehen |
| Keine Summenzeile | Summen nicht eingeschaltet | Anzeigeeinstellungen → Summen anzeigen |
| Person fehlt in der Auswahl „Zugewiesen“ | nicht Mitglied im Teilprojekt des Pakets | im Teilprojekt als Mitglied aufnehmen (Lab 2.2) |
| Summe einer Person zu hoch | Aufwand auch auf der Phase eingetragen, doppelt gezählt | Aufwand nur auf den Aufgaben pflegen |
| Gruppe „ohne Zuweisung“ | Phasen und Meilensteine haben keine Person | gewollt, keine Arbeit einer Person |
| Zuweisung lässt sich nicht ändern | Rolle Leser im Teilprojekt | Rolle Mitglied geben lassen (Lab 2.2) |

## Fazit

- Zugewiesen und Aufwand sind die Daten jeder Auslastungssicht; ohne sie bleibt jede Ansicht leer.
- Die gruppierte Liste mit Summe zeigt Stunden je Person über alle Teilprojekte, das Gantt zeigt, wann sie anfallen.
- Teamplaner und Ressourcenmanagement brauchen Enterprise.

In der Übung zeigt die Liste, wer im Programm überlastet ist, und ein Paket wechselt die Person.
