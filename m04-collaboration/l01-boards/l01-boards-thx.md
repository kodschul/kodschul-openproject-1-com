# Lab 4.1: Board-Typen im Vergleich

**Leitfragen:**

<details>
<summary>Welche Frage beantwortet das Team im täglichen Stand-up?</summary>

Im Stand-up (kurzes tägliches Treffen des Teams, meist 15 Minuten im Stehen) geht es um: Was ist erledigt, was läuft, was hängt. Dafür passt ein Board mit einer Spalte je Status.

</details>

<details>
<summary>Soll das Verschieben einer Karte etwas am Projekt ändern oder nur sortieren?</summary>

Beides ist möglich: Ein Aktions-Board ändert beim Verschieben ein Feld im Arbeitspaket, ein Basis-Board sortiert nur.

</details>

- Ein Board zeigt Arbeitspakete als Karten in Spalten; es ist eine weitere Ansicht auf dieselben Arbeitspakete wie Liste und Gantt.
- Der Board-Typ entscheidet, ob das Verschieben einer Karte das Arbeitspaket ändert.

## Steckbrief Boards

| Frage | Antwort |
| --- | --- |
| Was ist es? | Eine Tafel mit Spalten und Karten; jede Karte ist ein Arbeitspaket. Boards sind eine weitere Ansicht auf dieselben Arbeitspakete wie Liste und Gantt; Aktions-Boards gehören seit Version 17.3 zur kostenlosen Community-Edition. |
| Wann einsetzen? | Für das Stand-up, den Arbeitsstand auf einen Blick und die Programmsicht. Nicht für Termine und Abhängigkeiten, dafür ist das Gantt-Diagramm da (Lab 3.1). |
| Typische Einsätze | Status-Board für das Stand-up, Board je Person, Lieferstufen mit Versionen, Ideensammlung im Workshop mit einem Basis-Board. |
| So funktioniert es | `Projektmenü → Boards → + Board`, dann den Board-Typ wählen. Im Aktions-Board ändert das Ziehen einer Karte ein Feld im Arbeitspaket, im Basis-Board wird nur sortiert. |
| Alternativen | Jira-Board (Spalte = Status, eigenes System), Trello (eigenständiges Board-Werkzeug, Daten getrennt vom Projektplan), Microsoft Planner (Aufgaben-Boards in Microsoft 365). |
| Best Practices | Den Board-Typ nach der Frage wählen, die das Board beantworten soll. Im Unterprojekt-Board nicht zwischen Spalten ziehen, sonst wechselt das Arbeitspaket das Teilprojekt; erlaubte Statuswechsel (Workflow) vorab mit der Administration klären. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Board | Tafel mit Spalten und Karten, wie eine Pinnwand mit Haftnotizen; Modul „Boards“ im Projektmenü |
| Karte | ein Arbeitspaket auf dem Board; Klick öffnet die Details |
| Spalte (Liste) | senkrechte Liste auf dem Board; in der englischen Oberfläche „list“ |
| Basis-Board (Basic) | Board mit frei benannten Spalten; Verschieben ändert nichts am Arbeitspaket |
| Aktions-Board | Board, bei dem jede Spalte für einen Feldwert steht; Verschieben ändert dieses Feld |
| Kanban | Arbeitsweise aus der Produktion bei Toyota (japanisch für „Karte“), bei der Aufgaben als Karten durch Spalten wie „zu erledigen, in Arbeit, erledigt“ wandern; in OpenProject heißt das Status-Board „Kanban“ |
| Stand-up | kurzes tägliches Treffen des Teams, meist 15 Minuten: Was ist erledigt, was läuft, was hängt? |
| Version | geplanter Liefer- oder Release-Stand (Release = ausgelieferte Fassung), dem Arbeitspakete zugeordnet werden |
| Workflow | von der Administration festgelegte Regel, welche Rolle von welchem Status in welchen wechseln darf |
| Reiter „Aktivität“ | Verlauf eines Arbeitspakets: wer hat wann welches Feld geändert; nicht zu verwechseln mit der Aktivität einer Zeitbuchung (Lab 5.1) |

## Basis-Board und Aktions-Board

| | Basis-Board | Aktions-Board |
| --- | --- | --- |
| Spalten | frei benannt, z. B. „Ideen“, „Klären“ | je Spalte ein Wert: ein Status, eine Person, eine Version, ein Teilprojekt, ein Eltern-Arbeitspaket |
| Karte verschieben | nur Ablage, Arbeitspaket bleibt gleich | Feld im Arbeitspaket ändert sich, Eintrag im Verlauf |
| Karte entfernen | X an der Karte (beim Darüberfahren); Arbeitspaket bleibt erhalten | Karte verlässt die Spalte von selbst, sobald sich der Feldwert ändert |
| Geeignet für | Workshop, Ideen sammeln | Steuerung im Projektalltag |

Ein neues Board entsteht über `Projektmenü → Boards → + Board`. Im Dialog stehen Titel und Board-Typ; alle Typen außer „Basic“ sind Aktions-Boards.

![Dialog „Create new board“ mit den Board-Typen Basic, Kanban, Assignee, Version, Subproject und Parent-child](https://www.openproject.org/docs/user-guide/agile-boards/choose-board-type-a0fb43e9.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/agile-boards/), abgerufen am 16.12.2026 · englische Oberfläche._

So wirkt ein Aktions-Board:

```text
Aktions-Board „Status“
Spalte „Neu“  ── Karte ziehen ──▶  Spalte „In Bearbeitung“
                                        │
                                        ▼
Arbeitspaket: Status = In Bearbeitung, neuer Eintrag im Reiter „Aktivität“
```

## Welches Board für welche Frage

| Board-Typ (englisch) | Spalten | Beantwortet | Verschieben ändert |
| --- | --- | --- | --- |
| Basis (Basic) | frei benannt | Ideen sammeln, Workshop | nichts |
| Status (Kanban) | Neu, In Bearbeitung, Erledigt … | Wo steht was? Stand-up | Status |
| Zugewiesen (Assignee) | eine Spalte je Person | Wer hat wie viel? | Zugewiesen |
| Version (Version) | eine Spalte je Version | Was kommt wann? | Version |
| Unterprojekt (Subproject) | eine Spalte je Teilprojekt | Programmsicht | Projekt des Arbeitspakets |
| Eltern-Kind (Parent-child) | eine Spalte je Eltern-Arbeitspaket, z. B. Phase | Was gehört zu welcher Phase? | Eltern-Arbeitspaket |

Beim Status-Board legt OpenProject die Spalte für den Standardstatus (meist „Neu“) selbst an; weitere Spalten kommen über „+ Liste“ (Add list) dazu. Nicht jeder Statuswechsel ist erlaubt: Der Workflow der Administration kann einen Wechsel sperren, dann springt die Karte zurück.

![Status-Board (Kanban) mit den Spalten New, Specified, In progress und Scheduled](https://www.openproject.org/docs/user-guide/agile-boards/openproject_userguide_boards_kanban-5c74ecc4.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/agile-boards/), abgerufen am 16.12.2026 · englische Oberfläche._

## Unterprojekt-Board im Programm

- Im Programm „Plattform <Kürzel>“ zeigt ein Unterprojekt-Board je Teilprojekt eine Spalte, also „Infrastruktur“ und „Self-Service-Portal“ nebeneinander.
- Verschieben innerhalb einer Spalte sortiert nur. Verschieben in eine andere Spalte hängt das Arbeitspaket in das andere Teilprojekt um, mit Folgen für Rechte und Stundenauswertung.
- Beim Kopieren eines Projekts oder beim Anlegen aus einer Vorlage (Lab 5.3) werden Boards mitkopiert, die Teilprojekt-Spalten dieses Boards aber nicht.

## Boards in den Editionen

Stand 16.12.2026: Alle Aktions-Board-Typen sind seit Version 17.3 (15.04.2026) in der kostenlosen Community-Edition enthalten, vorher nur in der kostenpflichtigen Enterprise-Edition ([Release Notes 17.3.0](https://www.openproject.org/docs/release-notes/17-3-0/)). Eine Instanz mit älterer Version zeigt ohne Enterprise-Lizenz nur das Basis-Board. Die Version der eigenen Instanz steht unter `Administration → Information` (nur für die Administration sichtbar); sonst die IT fragen.

## Für Jira- und Confluence-Erfahrene

Jira und Confluence sind Werkzeuge des australischen Softwareherstellers Atlassian: Jira für Aufgaben (Issues, auch Tickets genannt), Confluence als Wiki.

| In Jira | In OpenProject |
| --- | --- |
| Kanban-Board, Spalte = Status | Aktions-Board „Status“ (Kanban) |
| Fix Version / Release | Aktions-Board „Version“ |
| Epic mit Unteraufgaben | Eltern-Arbeitspaket mit Kindern, Aktions-Board „Eltern-Kind“ |
| Scrum-Board, Backlog | Modul Backlogs (siehe unten) |
| Board-Konfiguration bei einer Migration | wird vom Jira Migrator (eingebautes Importwerkzeug für Jira, Modul 6) nicht übernommen, Boards neu anlegen |

## Backlogs und Sprints im Modul Backlogs

Ausblick ohne Übung, für Teams, die heute in Jira mit Sprints arbeiten. Scrum ist eine agile Arbeitsweise (agil = in kurzen Schritten planen und laufend nachsteuern statt alles vorab festzulegen) in festen, kurzen Zeitabschnitten, den Sprints, meist zwei Wochen. Das Backlog ist die sortierte Liste aller noch offenen Anforderungen; Story Points sind eine Schätzung des relativen Aufwands in Punkten statt Stunden, z. B. 1, 2, 3, 5, 8.

- Modul „Backlogs“: Backlog, Sprints, Story Points, Sprint-Board; wie Boards je Projekt aktivieren (`Projekteinstellungen → Module`).
- Sprints sind seit Version 17.3 eigene Objekte mit Name, Status und Datum; vorher dienten Versionen als Ersatz.
- Sprint-Bericht mit Burndown (verbleibende Arbeit über die Zeit) und Burnup (erledigte Arbeit über die Zeit) seit 18.0 in der Community-Edition; Velocity (erledigte Story Points je Sprint) nur Enterprise.

![Sprint-Board im Modul Backlogs](https://www.openproject.org/docs/user-guide/backlogs-scrum/openproject_user_guide_backlogs_sprint_board-7487e829.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/backlogs-scrum/), abgerufen am 16.12.2026 · englische Oberfläche._

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| „Boards“ fehlt im Projektmenü | Modul im Projekt nicht aktiviert | `Projekteinstellungen → Module → Boards` aktivieren (Lab 1.3) |
| Nur „Basic“ wählbar | Community-Edition vor 17.3 | Basis-Board nutzen oder Instanz aktualisieren lassen |
| Karte springt zurück | Workflow erlaubt diesen Statuswechsel für die eigene Rolle nicht | Status in kleineren Schritten ändern oder die Administration fragen |
| Arbeitspaket steht plötzlich im anderen Teilprojekt | Karte im Unterprojekt-Board in eine andere Spalte gezogen | Karte zurückziehen |
| Status ändert sich beim Ziehen nicht | Basis-Board statt Aktions-Board angelegt | neues Board mit Typ „Kanban“ anlegen |
| „+ Liste“ oder „+ Board“ fehlt | Rolle ohne Recht „Boards verwalten“ (Manage boards), z. B. Leser | Rolle prüfen lassen (Lab 2.2) |
| Board-Typ „Kanban“ fehlt in der Auswahl | deutsche Oberfläche nennt ihn anders, z. B. „Status“ | Typ mit der Spalte je Status wählen |
| Board falsch angelegt | falscher Typ oder falsches Projekt | Board über `⋯ oben rechts im Board → Löschen (Delete)` entfernen (prüfen), die Arbeitspakete bleiben erhalten |

## Fazit

- Basis-Board sortiert, Aktions-Board ändert das Arbeitspaket.
- Der Board-Typ folgt der Frage: Status für das Stand-up, Unterprojekt für die Programmsicht.
- Jede Änderung über ein Aktions-Board steht danach im Arbeitspaket und in dessen Verlauf.

In der Übung entstehen ein Unterprojekt-Board im Programm und ein Status-Board im Teilprojekt „Infrastruktur“.
