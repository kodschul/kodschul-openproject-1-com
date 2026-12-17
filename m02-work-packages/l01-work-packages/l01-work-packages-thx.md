# Lab 2.1: Arbeitspakete anlegen und filtern

**Leitfragen:**

<details>
<summary>Was gehört mindestens auf eine Aufgabe, damit jemand anders sie übernehmen kann?</summary>

Titel, Beschreibung, verantwortliche Person, Termin, geschätzter Aufwand und Status. In OpenProject sind das die Felder eines Arbeitspakets.

</details>

<details>
<summary>Wie behält eine Projektleitung bei 200 Zeilen den Überblick?</summary>

Gliedern (Phasen mit Aufgaben darunter), filtern, gruppieren und die fertige Einstellung als Ansicht unter einem Namen speichern.

</details>

- Jede Zeile eines Plans ist in OpenProject ein **Arbeitspaket**: Aufgabe, Phase, Meilenstein und Epic sind nur verschiedene Typen davon.
- Eine Phase ist ein Arbeitspaket mit Kindern; Aufwand der Kinder summiert sich auf der Phase.
- Die Liste der Arbeitspakete lässt sich filtern, gliedern, summieren und als Ansicht speichern.

## Steckbrief Arbeitspakete

| Frage | Antwort |
| --- | --- |
| Was ist es? | Jede Zeile im Projekt: Aufgabe, Phase, Meilenstein, Epic und weitere. Der Typ bestimmt die Art; in Jira heißt das Gegenstück Issue. |
| Wann einsetzen? | Für alles mit Verantwortung, Termin oder Stunden. Nicht für reine Notizen ohne Aufgabe; dafür dient das Wiki. |
| Typische Einsätze | Aufgabenlisten, Phasen mit Unteraufgaben, Meilensteine, Fehlermeldungen (Bugs); Grundlage für Gantt-Diagramm, Board und Zeitbuchung. |
| So funktioniert es | **+ Erstellen** → Typ und Titel wählen. „Kind hinzufügen“ gliedert unter eine Phase, der Aufwand summiert sich nach oben (Σ); Filter und Darstellung lassen sich als Ansicht speichern. |
| Alternativen | Jira-Issue (Abfragen per JQL, eigener Abfragesprache), Excel-Zeile (kein gemeinsamer Live-Stand), Vorgang in Microsoft Project, Microsoft Planner (einfache Aufgabenlisten). |
| Best Practices | Wenige Typen und Status verwenden, Aufwand nur auf Aufgaben eintragen, Erledigtes schließen statt löschen, häufige Filter als Ansicht speichern. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Arbeitspaket | Eine Zeile im Projekt mit Titel, Typ, Status, Personen, Aufwand und Terminen; entspricht der Excel-Zeile, dem Vorgang in Microsoft Project (Planungssoftware von Microsoft) oder dem Issue (Vorgang) in Jira (Aufgabenverwaltung des Herstellers Atlassian). |
| Typ | Art des Arbeitspakets, z. B. Aufgabe, Phase, Meilenstein, Epic (großes Vorhaben, das mehrere Aufgaben bündelt), User Story (Anforderung aus Sicht der Nutzenden), Bug (Fehler). |
| Status | Bearbeitungsstand, z. B. Neu, In Bearbeitung, Erledigt. |
| Eltern-Arbeitspaket / Kind | Übergeordnetes Arbeitspaket (z. B. Phase) und die Arbeitspakete darunter; wie ein Sammelvorgang mit Teilvorgängen in Microsoft Project. |
| Aufwand (engl. Work) | Geschätzte Stunden für ein Arbeitspaket; Grundlage für Auslastung und Summen. |
| Ansicht | Gespeicherte Kombination aus Filtern, Spalten, Sortierung und Darstellung unter einem Namen, wie ein gespeicherter Filter in Jira. |
| Σ | Summenzeichen: Wert, der aus den Kind-Arbeitspaketen addiert ist. |
| Geteilte Ansicht (Split-Screen) | Liste links, Details des gewählten Arbeitspakets rechts. |

## Felder eines Arbeitspakets

| Feld | Bedeutung |
| --- | --- |
| **Typ** | Aufgabe, Phase, Meilenstein, Epic, User Story, Bug … |
| **Status** | z. B. Neu, In Bearbeitung, Erledigt; erlaubte Wechsel: Workflow (festgelegte Statusfolge) je Typ und Rolle, legt die Administration fest |
| **Zugewiesen** / **Verantwortlich** | wer daran arbeitet / wer dafür geradesteht (engl. Assignee / Accountable) |
| **Aufwand** | geschätzte Stunden, Grundlage für Auslastung |
| **Start / Ende** | Termine, im Gantt-Diagramm (Balkenplan) als Balken |
| **Eltern-Arbeitspaket** | ordnet die Aufgabe einer Phase zu |

Ein neues Arbeitspaket entsteht über **+ Erstellen** (engl. Create) in der Arbeitspaketliste: Typ wählen, Titel eingeben, speichern. Das Formular öffnet sich rechts neben der Liste.

![Formular für ein neues Arbeitspaket in der geteilten Ansicht](https://www.openproject.org/docs/getting-started/work-packages-introduction/openproject_getting_started_work_packages_create_new_work_package_form-22bbdb84.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/work-packages-introduction/), abgerufen am 16.12.2026 · englische Oberfläche._

Tastenkürzel: `n w p` legt ein neues Arbeitspaket an, `g w p` öffnet die Arbeitspaketliste (Quelle: [Keyboard shortcuts](https://www.openproject.org/docs/user-guide/keyboard-shortcuts-access-keys/), abgerufen am 16.12.2026).

## Typen und Status aus der Administration

- Welche Typen und Status es gibt, legt die Administration der Instanz fest; im Projekt werden sie nur ausgewählt.
- Je Projekt lassen sich die vorhandenen Typen ein- und ausschalten: `Projekteinstellungen → Arbeitspakete → Typen`.
- Der Typ für Phasen heißt auf neuen deutschen Instanzen **Sammelvorgang** (Testinstanz 18.0.2, 17.12.2026), auf älteren **Phase**. Fehlt beides, ist der Typ im Projekt nicht eingeschaltet.
- Weniger Typen, Status und Felder bedeuten weniger Pflege; der Hersteller rät beim Umstieg von Jira ausdrücklich zur Vereinfachung ([Jira migration FAQ](https://www.openproject.org/docs/installation-and-operations/jira-migration/faq/), abgerufen am 16.12.2026).

![Projekteinstellungen mit der Liste der Typen, die im Projekt aktiv sind](https://www.openproject.org/docs/user-guide/projects/project-settings/work-packages/openproject_user_guide_project_settings_work_packages_types-353a6d96.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/projects/project-settings/work-packages/), abgerufen am 16.12.2026 · englische Oberfläche._

## Phasen mit Kind-Arbeitspaketen

Eine Phase gliedert die Aufgaben innerhalb eines Teilprojekts. Für Nordwind sieht das im Teilprojekt „Infrastruktur“ so aus:

```text
Aufbau Rechenzentrum            Phase (Eltern)      Σ 88 h
├── Server-Hardware bestellen   Aufgabe (Kind)        4 h
├── Racks und Netzwerk ...      Aufgabe (Kind)       40 h
├── Virtualisierung einrichten  Aufgabe (Kind)       32 h
└── Sicherheitsabnahme          Aufgabe (Kind)       12 h
```

- Kind anlegen: in der Liste Rechtsklick auf die Phase → **Kind hinzufügen** (engl. Create new child).
- Der Aufwand der Kinder erscheint auf der Phase als Summe mit dem Zeichen Σ (Summe).
- Aufwand nur auf den Aufgaben eintragen, nicht zusätzlich auf der Phase: Σ kombiniert eigene Werte der Phase mit denen der Kinder ([Progress tracking](https://www.openproject.org/docs/user-guide/time-and-costs/progress-tracking/), abgerufen am 16.12.2026).
- Phase oder Teilprojekt? Faustregel aus Lab 1.3: Teilprojekt, wenn Zahlen oder Rechte getrennt sein sollen, sonst Eltern-Arbeitspaket.

## Arbeitspaketliste filtern, gliedern, summieren

Die Einstellungen der Liste liegen im Dialog **Ansicht konfigurieren** (Configure view, Titel „Work package table configuration“), erreichbar über das Menü ⋯ oben rechts. Die Bilder der Dokumentation zeigen die englische Oberfläche; Beschriftungen, die hier nur englisch stehen, heißen in der deutschen Oberfläche ähnlich (deutsche Beschriftung in der Instanz prüfen).

| Werkzeug | Wirkung | Beispiel |
| --- | --- | --- |
| Filter (Filter) | blendet Zeilen aus, die nicht passen | Status offen, Typ Aufgabe, Zugewiesen |
| Spalten (Columns) | wählt, welche Felder sichtbar sind | Aufwand, Projekt, Zugewiesen ergänzen |
| Hierarchie (Hierarchy) | zeigt Eltern mit eingerückten Kindern; gefilterte Zeilen kommen mit ihren Eltern | Phase mit ihren Aufgaben |
| Gruppieren (Group by) | fasst Zeilen nach einem Feld zusammen, mit Summe je Gruppe | nach Projekt, Typ, Zugewiesen |
| Summen (Display sums) | Summenzeile für Aufwand (Work), verbleibenden Aufwand (Remaining work) und % Fertig (% Complete, Fortschritt in Prozent) | Gesamtaufwand des Programms |
| Teilprojekte einbeziehen (Include projects) | holt Arbeitspakete der Teilprojekte in die Liste des Programms | Include projects → Include all sub-projects |
| Speichern unter … (Save as …) | legt alles als benannte Ansicht ab, optional für alle im Projekt (Public) und als Favorit (Favorited) | „Offene Aufgaben nach Phase“ |

- Hierarchie, flache Liste und Gruppierung sind drei Darstellungen zur Auswahl, keine Kombination.
- Ein Eltern-Arbeitspaket als Gruppierungsmerkmal nennt die Dokumentation nicht (Stand 16.12.2026); die Gliederung nach Phase leistet die Hierarchie.
- Export für alle ohne Zugang: `⋯ → Exportieren` (Export) liefert die aktuelle Ansicht als PDF, Excel oder CSV (Tabelle als Textdatei) ([Exporting](https://www.openproject.org/docs/user-guide/work-packages/exporting/), abgerufen am 16.12.2026).

![Dialog Ansicht konfigurieren, Reiter Anzeigeeinstellungen mit Hierarchie, Gruppieren nach und Summen](https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/openproject_user_guide_wp_table_display_settings-c49ea5a6.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/), abgerufen am 16.12.2026 · englische Oberfläche._

## Arbeitspakete für Jira-Erfahrene

| Jira | OpenProject |
| --- | --- |
| Issue | Arbeitspaket |
| Issue-Typ (Epic, Story, Task, Bug, Sub-task) | Typ (Epic, User Story, Aufgabe, Bug, Phase, Meilenstein …), von der Administration angelegt |
| Sub-task, Epic Link | Kind-Arbeitspaket unter einem Eltern-Arbeitspaket |
| JQL (Jira Query Language, Abfragesprache von Jira) | keine Abfragesprache: Filter kombinieren und als Ansicht speichern |
| Filter speichern, mit Stern markieren | Speichern unter … mit „Public“ und „Favorited“ |
| Bulk change (Massenänderung) | mehrere Zeilen mit Strg/Cmd+Klick markieren, dann Rechtsklick |

Quellen: [Jira migration FAQ](https://www.openproject.org/docs/installation-and-operations/jira-migration/faq/), [Table configuration](https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/), abgerufen am 16.12.2026.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Typ „Phase“ fehlt im Menü von + Erstellen | heißt auf neuen Instanzen „Sammelvorgang“, sonst Typ im Projekt nicht eingeschaltet | `Projekteinstellungen → Arbeitspakete → Typen` prüfen, sonst Administration fragen |
| Aufgabe steht nicht eingerückt unter der Phase | ohne „Kind hinzufügen“ angelegt | Rechtsklick auf die Aufgabe → Indent hierarchy (macht sie zum Kind der Zeile darüber) |
| Im Programm fehlen die Aufgaben der Teilprojekte | Teilprojekte nicht einbezogen | Include projects → Include all sub-projects |
| Phase zeigt doppelten Aufwand | Aufwand zusätzlich auf der Phase eingetragen | Aufwand der Phase leeren |
| Einstellungen sind nach dem Neuladen weg | Einstellungen nicht gespeichert | ⋯ → Speichern unter … |
| „+ Erstellen“ fehlt oder ist grau | eigene Rolle darf im Projekt keine Arbeitspakete anlegen (z. B. Leser) | Rolle beim Projektadmin prüfen lassen (Lab 2.2) |
| Arbeitspaket versehentlich angelegt | Klick zu viel | Rechtsklick → Löschen; gelöscht ist nicht wiederherstellbar, Erledigtes deshalb lieber schließen (Status Erledigt) |

## Fazit

- Jede Planzeile ist ein Arbeitspaket; der Typ macht daraus Aufgabe, Phase oder Meilenstein.
- Phasen gliedern, Aufwand steht auf den Aufgaben und summiert sich hoch.
- Filter, Hierarchie und Summen einmal einstellen und als Ansicht speichern.

In der Übung entsteht die Aufgabenliste von Nordwind mit zwei Phasen, sieben Aufgaben und einer gespeicherten Ansicht.
