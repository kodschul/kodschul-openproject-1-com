# Lab 5.3 – Lösung: Infrastruktur für Standort B

## Aufgabe 1: „Infrastruktur“ als Vorlage festlegen

| Einstellung (Projekteinstellungen → Template) | Wert |
| --- | --- |
| Set as template | On |
| Roles to exclude when template is applied | leer |

- „Infrastruktur“ bleibt ein normales Teilprojekt mit seinen Arbeitspaketen und den 5,5 h (Stunden) aus Lab 5.1.
- Die Markierung macht es nur zusätzlich in der Vorlagenauswahl sichtbar.
- Ohne Administratorrechte hat die Administration diesen Schritt übernommen; das Ergebnis ist dasselbe.

![Vorlagen-Einstellungen mit Schalter Set as template auf On](https://www.openproject.org/docs/user-guide/projects/project-templates/openproject_user_guide_project_settings_templates-dfefcda1.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/projects/project-templates/), abgerufen am 16.12.2026 · englische Oberfläche._

## Aufgabe 2: „Infrastruktur Standort B“ aus der Vorlage anlegen

| Feld | Wert |
| --- | --- |
| Vorlage | Infrastruktur |
| Name | Infrastruktur Standort B |
| Kennung (Identifier) | Vorschlag plus eigenes Kürzel, eindeutig in der Instanz |
| Übergeordnetes Projekt (Subproject of) | Plattform <Kürzel> |

Programmstruktur danach:

```text
Plattform <Kürzel>                 Programm
├── Infrastruktur                  Teilprojekt, Vorlage
├── Self-Service-Portal            Teilprojekt
└── Infrastruktur Standort B       Teilprojekt, aus der Vorlage
```

## Aufgabe 3: Übernommene und nicht übernommene Inhalte prüfen

| Inhalt | In „Infrastruktur Standort B“ | Grund |
| --- | --- | --- |
| Phase „Aufbau Rechenzentrum“ mit I1–I4 | ja | Arbeitspakete und Hierarchie werden kopiert |
| Meilenstein „Go-Live Infrastruktur“ | ja | Arbeitspaket wie die anderen |
| Aufwand der Aufgaben (4, 40, 32, 12 h) | ja | Feld des Arbeitspakets |
| Aktivierte Module (wie in der Vorlage) | ja | Module und ihre Inhalte werden kopiert; Ausnahme: Daten und Einstellungen von Zeit und Kosten und Budgets |
| Mitglieder (Lena Berger, Tom Krause, Aylin Demir, Person am Nachbarplatz) | ja | keine Rolle ausgeschlossen |
| Board „Stand-up Infrastruktur“ (Lab 4.1) | ja | Boards werden kopiert |
| Board „Programmsicht“ | nein | liegt im Programm, nicht in der Vorlage |
| Status der Arbeitspakete, z. B. „Server-Hardware bestellen“ = In Bearbeitung | voraussichtlich ja (prüfen) | Feld des Arbeitspakets; bei Bedarf auf „Neu“ zurücksetzen |
| Gebuchte Zeit auf I2 und I3 | nein, leer bzw. 0 h | Zeitbuchungen werden nie kopiert |
| Budgets | nein | Budgets werden nie kopiert |

Die Termine der Arbeitspakete im neuen Projekt passen nicht zu einem zweiten Standort; sie werden im Gantt neu geplant (Lab 3.1).

## Häufige Abweichungen

| Abweichung | Ursache | Korrektur |
| --- | --- | --- |
| „Infrastruktur Standort B“ steht auf oberster Ebene | übergeordnetes Projekt nicht gewählt | Projekteinstellungen → Information → übergeordnetes Projekt „Plattform <Kürzel>“ setzen |
| Neues Projekt ist leer | „Blank project“ statt der Vorlage gewählt | leeres Projekt löschen (Projekteinstellungen → Information → ⋯ → Delete) oder löschen lassen, dann neu aus der Vorlage anlegen |
| Arbeitspakete einer anderen Person im neuen Projekt | Vorlage „Infrastruktur“ einer anderen Person gewählt (sichtbar durch die Mitgliedschaft aus Lab 2.2) | neu anlegen und vorher in der Vorlage prüfen, dass sie zum eigenen Programm gehört |
| Fehlermeldung zur Kennung | Kennung schon vergeben | Kennung um das eigene Kürzel ergänzen |
| Duplikat statt Vorlage (Fallback) | Administration nicht erreichbar | gleiches Ergebnis im Programm, aber keine wiederverwendbare Vorlage |
