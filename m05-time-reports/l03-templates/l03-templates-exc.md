# Lab 5.3 – Übung: Infrastruktur für Standort B

**Ändert das Programm „Plattform <Kürzel>“?** Ja — „Infrastruktur“ wird Vorlage, und unter dem Programm entsteht das dritte Teilprojekt „Infrastruktur Standort B“.

## Ausgangslage

Nordwind baut ein zweites Rechenzentrum nach demselben Muster. Das Teilprojekt „Infrastruktur“ im eigenen Programm „Plattform <Kürzel>“ enthält bereits alles, was ein Rechenzentrumsprojekt braucht: Phase „Aufbau Rechenzentrum“ mit vier Aufgaben, Meilenstein „Go-Live Infrastruktur“, Mitglieder, Module und die Stunden aus Lab 5.1 (siehe [Szenario](../../project/szenario-plattform-2027.md)).

Als Vorlage festlegen dürfen nur Administratorinnen und Administratoren. Ohne Administratorrechte: Aufgabe 1 übernimmt die Administration; die Aufgaben 2 und 3 gehen mit dem Recht, Projekte anzulegen.

Die Screenshots zeigen die englische Oberfläche; englische Beschriftungen stehen in Klammern (deutsche Beschriftung in der Instanz prüfen).

## Aufgaben

### Aufgabe 1: „Infrastruktur“ als Vorlage festlegen

1. Öffne das Teilprojekt **Infrastruktur**.
2. Öffne **Projekteinstellungen** → **Information**.
3. Klicke oben rechts **⋯** → **Als Vorlage festlegen** (Set as template).

![Projekteinstellungen Information mit geöffnetem Menü und dem Eintrag Set as template](https://www.openproject.org/docs/user-guide/projects/project-templates/openproject_userguide_projects_project_template-5236ae1c.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/projects/project-templates/), abgerufen am 16.12.2026 · englische Oberfläche._

4. Öffne **Projekteinstellungen** → **Template**.
5. Prüfe, dass der Schalter **Set as template** auf **On** steht.
6. Lass das Feld **Roles to exclude when template is applied** (auszuschließende Rollen) leer.

![Vorlagen-Einstellungen mit Schalter Set as template und Feld Roles to exclude when template is applied](https://www.openproject.org/docs/user-guide/projects/project-templates/openproject_user_guide_project_settings_templates-dfefcda1.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/projects/project-templates/), abgerufen am 16.12.2026 · englische Oberfläche._

### Aufgabe 2: „Infrastruktur Standort B“ aus der Vorlage anlegen

1. Klicke in der Kopfleiste **+** → **Projekt**.
2. Wähle im Fenster **New project** die Vorlage „Infrastruktur“.
3. Klicke **Continue**.

![Fenster New project mit Blank project und Vorlagen zur Auswahl](https://www.openproject.org/docs/getting-started/projects/openproject_getting_started_create_new_project_select_template-6b855ca4.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/projects/), abgerufen am 16.12.2026 · englische Oberfläche._

4. Trage als **Name** `Infrastruktur Standort B` ein.
5. Ergänze die vorgeschlagene **Kennung** (Identifier) um das eigene Kürzel.
6. Wähle bei **Übergeordnetes Projekt** (Subproject of) „Plattform <Kürzel>“.
7. Klicke **Complete**.

![Zweiter Schritt New project mit Name, Identifier, Description und Subproject of](https://www.openproject.org/docs/getting-started/projects/openproject_getting_started_create_new_project_name-d8648c39.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/projects/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Die Kennung muss in der Instanz eindeutig sein; erlaubte Zeichen stehen unter dem Feld.

### Aufgabe 3: Übernommene und nicht übernommene Inhalte prüfen

1. Öffne in „Infrastruktur Standort B“ die **Arbeitspakete**.
2. Prüfe, dass Phase, vier Aufgaben und Meilenstein wie in „Infrastruktur“ dastehen.
3. Öffne „Racks und Netzwerk installieren“.
4. Prüfe, dass **Gebuchte Zeit** (Spent time) leer ist bzw. 0 h (Stunden) zeigt.
5. Prüfe, dass „Infrastruktur Standort B“ in der Projektliste unter dem Programm hängt.
6. Öffne **Boards** und prüfe, dass „Stand-up Infrastruktur“ aus Lab 4.1 dasteht.

Hinweis: Boards werden mitkopiert, Zeitbuchungen nie.

Hinweis: Die Termine stammen aus der Vorlage; für einen echten zweiten Standort im Gantt neu planen (Lab 3.1).

## Checkpoint

- Unter Projekteinstellungen → Template von „Infrastruktur“ steht der Schalter auf „On“.
- „Plattform <Kürzel>“ hat drei Teilprojekte: „Infrastruktur“, „Self-Service-Portal“, „Infrastruktur Standort B“.
- „Infrastruktur Standort B“ enthält die Arbeitspakete der Vorlage (Phase, vier Aufgaben, Meilenstein) und das Board „Stand-up Infrastruktur“, aber keine Zeitbuchungen.

## Abschlusskriterien

- Neues Teilprojekt „Infrastruktur Standort B“ unter dem eigenen Programm, aus der Vorlage „Infrastruktur“ angelegt.
- Geprüft, was kopiert wurde (Arbeitspakete, Board, Module, Mitglieder) und was nicht (Stunden).

## Fallback

- Programm unvollständig: Stand vor diesem Lab per Skript nachziehen, `python3 stand.py … --kuerzel <Kürzel> --nach 5.2` aus `output/project/stand/`. Anleitung und API-Token (Zugangsschlüssel für die Programmierschnittstelle API, über die das Skript arbeitet): [Projektstand per Skript nachziehen](../../project/stand/README.md). Vorlage und neues Teilprojekt legt das Skript nicht an, sie entstehen in diesem Lab in der Oberfläche.
- Administration nicht erreichbar: „Infrastruktur“ duplizieren statt als Vorlage festlegen (Projekteinstellungen → Information → ⋯ → Duplicate), Name und übergeordnetes Projekt wie in Aufgabe 2. Voraussetzung ist das Recht zum Kopieren von Projekten; Einschränkung: Es entsteht eine einmalige Kopie, keine wiederverwendbare Vorlage.
