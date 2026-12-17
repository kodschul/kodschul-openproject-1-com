# Lab 1.3 – Übung: Eigenes Programm mit Teilprojekten

**Ändert die Nordwind-Projektbasis?** Ja — das Programm „Plattform <Kürzel>“ ist die Grundlage aller weiteren Labs.

## Ausgangslage

- Nordwind startet das Programm „Plattform 2027“ mit den Teilprojekten „Infrastruktur“ und „Self-Service-Portal“ (siehe [Szenario](../../project/szenario-plattform-2027.md)).
- Jede Person legt ein eigenes Programm mit Kürzel an, z. B. „Plattform AB“ mit den eigenen Initialen, damit sich auf der gemeinsamen Instanz nichts überschneidet.
- Das Konto darf Projekte anlegen (globale Rolle oder Administration); die Oberfläche steht auf Deutsch (Lab 1.2). Fehlt das **+** in der Kopfleiste oder der Eintrag „Projekt“, fehlt dieses Recht: siehe Fallback.
- Die Bilder zeigen die englische Oberfläche der OpenProject-Dokumentation mit Beispielnamen. Englische Feldnamen in Klammern stammen aus diesen Bildern; die deutsche Beschriftung in der Instanz prüfen.

## Aufgaben

### Aufgabe 1: Programm „Plattform <Kürzel>“ als oberstes Projekt anlegen

1. Klicke in der Kopfleiste auf **+** → **Projekt** (Project).
2. Wähle das leere Projekt, ohne Vorlage.
3. Trage als Name `Plattform <Kürzel>` ein, z. B. `Plattform AB`.
4. Lass das übergeordnete Projekt leer.
5. Speichere das Projekt.

![Plus-Schaltfläche in der Kopfleiste mit dem Eintrag Projekt](https://www.openproject.org/docs/getting-started/projects/openproject_getting_started_project_plus_button_add_project-4259a789.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/projects/), abgerufen am 16.12.2026 · englische Oberfläche._

![Neues Projekt: Auswahl zwischen Vorlage und leerem Projekt](https://www.openproject.org/docs/getting-started/projects/openproject_getting_started_create_new_project_select_template-6b855ca4.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/projects/), abgerufen am 16.12.2026 · englische Oberfläche._

![Neues Projekt: Feld für den Namen](https://www.openproject.org/docs/getting-started/projects/openproject_getting_started_create_new_project_name-d8648c39.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/projects/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Nur mit Enterprise Premium (Stand 16.12.2026) legt `Projektliste → + → Programm` ein echtes Programm an (Bild).

Hinweis: Ohne Premium bleibt es beim obersten Projekt; alle weiteren Schritte sind gleich.

![Projektliste mit der Schaltfläche zum Hinzufügen von Portfolio, Programm oder Projekt](https://www.openproject.org/docs/user-guide/projects/project-lists/add-portfolio-program-project-button-5ddd5a08.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/projects/project-lists/), abgerufen am 16.12.2026 · englische Oberfläche · Portfolio und Programm nur Enterprise._

### Aufgabe 2: Teilprojekt „Infrastruktur“ anlegen

1. Klicke in der Kopfleiste auf **+** → **Projekt**.
2. Trage als Name `Infrastruktur` ein.
3. Wähle als übergeordnetes Projekt (Subproject of) **Plattform <Kürzel>**.
4. Speichere das Projekt.

![Neues Projekt mit Name und Auswahl des übergeordneten Projekts](https://www.openproject.org/docs/getting-started/projects/openproject_getting_started_create_new_sub_project_name-452ebb73.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/projects/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Meldet OpenProject, die Kennung (Identifier) sei vergeben, trage `infra-<kürzel>` ein, z. B. `infra-ab`.

Hinweis: Anderer Weg: ⋯ (More) auf der Programmübersicht → **+ Unterprojekt** (Add subproject), Eltern gesetzt.

### Aufgabe 3: Teilprojekt „Self-Service-Portal“ anlegen

1. Klicke in der Kopfleiste auf **+** → **Projekt**.
2. Trage als Name `Self-Service-Portal` ein.
3. Wähle als übergeordnetes Projekt **Plattform <Kürzel>**.
4. Speichere das Projekt.

Hinweis: Bei vergebener Kennung trage `portal-<kürzel>` ein, z. B. `portal-ab`.

### Aufgabe 4: Module in Teilprojekten und Programm aktivieren

1. Öffne das Teilprojekt „Infrastruktur“.
2. Öffne **Projekteinstellungen → Module** (Project settings → Modules).
3. Hake **Arbeitspakete**, **Gantt-Diagramme**, **Boards**, **Wiki** und **Zeit und Kosten** an.
4. Speichere die Auswahl.
5. Wiederhole Schritte 1–4 im Teilprojekt „Self-Service-Portal“.
6. Wiederhole Schritte 1–4 im Programm „Plattform <Kürzel>“.

![Projekteinstellungen mit der Liste der Module](https://www.openproject.org/docs/user-guide/projects/project-settings/modules/openproject_user_guide_project_settings_modules-a4d12baa.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/projects/project-settings/modules/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Englische Namen: „Work packages“, „Gantt charts“, „Boards“, „Wiki“, „Time and costs“.

Hinweis: Das Programm braucht die Module für Programm-Board und Stundenbericht (Lab 4.1, 5.2).

### Aufgabe 5: Hierarchie in der Projektliste prüfen

1. Klicke oben links auf die **Projektauswahl** → **Alle Projekte**.

![Projektliste mit allen Projekten](https://www.openproject.org/docs/user-guide/projects/project-lists/openproject_user_guide_project_project_lists_overview-0803491b.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/projects/project-lists/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Die beiden Teilprojekte stehen eingerückt unter „Plattform <Kürzel>“.

## Checkpoint

- Die Projektliste zeigt „Plattform <Kürzel>“ mit „Infrastruktur“ und „Self-Service-Portal“ darunter.
- Im Projektmenü links von „Infrastruktur“ stehen Arbeitspakete, Gantt-Diagramme, Boards, Wiki und Zeit und Kosten; ebenso in „Self-Service-Portal“ und im Programm.

## Abschlusskriterien

- Programm mit zwei Teilprojekten angelegt.
- Module aktiv in beiden Teilprojekten und im Programm.

## Fallback

- Projekt anlegen nicht erlaubt: Recht bei der Administration erfragen; bis dahin im Referenzprogramm „Plattform DEMO“ mitlesen.
- Struktur per Skript nachziehen: `python3 stand.py --url <Adresse> --token <API-Token> --kuerzel <Kürzel> --nach 1.3` (API-Token = persönlicher Zugangsschlüssel für Skripte über die API, die Programmierschnittstelle). Das Skript legt Programm und Teilprojekte an; die Module danach wie in Aufgabe 4 prüfen. Anleitung: [stand/README.md](../../project/stand/README.md).
- Falsch angelegtes Teilprojekt: übergeordnetes Projekt nachtragen unter `Teilprojekt → Projekteinstellungen → Information → Projektbeziehungen → Unterprojekt von` (engl. „Project relations → Subproject of“), statt es neu anzulegen.
- Tippfehler im Namen: `Projekteinstellungen → Information → Name` ändern und speichern; die Kennung bleibt.
- Kennung vergeben: Die Kennung (Identifier) ist der Kurzname des Projekts in der Adresse, z. B. `…/projects/infra-ab`. Jede Kennung gibt es auf der Instanz nur einmal, und „Infrastruktur“ legen alle Teilnehmenden an; deshalb das Kürzel anhängen.
