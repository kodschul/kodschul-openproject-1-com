# Lab 5.3: Projektvorlagen

**Leitfragen:**

<details>
<summary>Welche Projekte laufen immer wieder nach demselben Muster ab?</summary>

Standorte, Rollouts, Kundeneinführungen: gleiche Phasen, gleiche Aufgaben, gleiche Rollen. Genau dafür gibt es Projektvorlagen.

</details>

<details>
<summary>Was soll in jedem neuen Projekt schon drinstehen, was auf keinen Fall?</summary>

Hinein gehören Struktur, Phasen, Boards und das Wiki-Gerüst. Nicht hinein gehören Stunden, Budgets und alte Termine aus dem Vorgängerprojekt.

</details>

- Eine Projektvorlage ist ein normales Projekt mit der Markierung „Vorlage“. Neue Projekte übernehmen daraus Struktur, Arbeitspakete und Einstellungen.
- Zeitbuchungen und Budgets wandern nicht mit: Das neue Projekt startet bei 0 h (Stunden).

## Steckbrief Projektvorlagen

| Frage | Antwort |
| --- | --- |
| Was ist es? | Ein normales Projekt mit der Markierung „Vorlage“. Neue Projekte übernehmen daraus Arbeitspakete, Wiki, Boards, Einstellungen und Mitglieder; enthalten in der Community-Edition seit Version 11.0. |
| Wann einsetzen? | Wenn Projekte immer wieder nach demselben Muster ablaufen. Für eine einmalige Kopie eines bestimmten Projekts eignet sich „Projekt duplizieren“. |
| Typische Einsätze | Standort-Rollout, Kundeneinführung, einheitliche Phasen und Rollen für alle Projekte eines Projektbüros (PMO, Project Management Office). |
| So funktioniert es | Die Administration legt fest: `Projekteinstellungen → Information → ⋯ → Als Vorlage festlegen`. Anwenden darf jede Person mit dem Recht, Projekte anzulegen: `+ → Projekt → Vorlage wählen`. |
| Alternativen | Projekt duplizieren (einmalige Kopie mit Auswahl der Inhalte), in Jira ein neues Projekt mit der Konfiguration eines bestehenden, ohne dessen Issues (prüfen), MS-Project-Vorlage (Datei, kein gemeinsames Projekt). |
| Best Practices | Ein eigenes, klar benanntes Vorlagenprojekt pflegen, ohne Stunden und Budgets, und Rollen ausschließen, die nicht in jedes neue Projekt gehören. Im neuen Projekt die Termine der Arbeitspakete sofort neu planen. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Projektvorlage | Projekt, das beim Anlegen neuer Projekte als Ausgangspunkt zur Auswahl steht, wie eine Dokumentvorlage in Word. |
| Als Vorlage festlegen (Set as template) | Markiert ein Projekt als Vorlage; nur die Administration darf das. |
| Auszuschließende Rollen (Roles to exclude when template is applied) | Mitglieder mit diesen Rollen werden nicht in neue Projekte übernommen. |
| Duplizieren (Duplicate) | Einmalige Kopie eines bestehenden Projekts mit Auswahl der Inhalte, ohne Vorlagen-Markierung. |
| Kennung (Identifier) | Kurzname eines Projekts in der Webadresse, z. B. `infra-ab`; in der ganzen Instanz eindeutig (Lab 1.3). |
| Öffentliches Projekt | Projekt, das alle angemeldeten Personen der Instanz sehen, auch ohne Mitgliedschaft. |

## Was eine Projektvorlage mitnimmt

| Wird kopiert | Wird nicht kopiert |
| --- | --- |
| Arbeitspakete und Hierarchie (Phasen, Aufgaben, Meilensteine) | Budgets |
| Wiki, Boards, Einstellungen, aktivierte Module | Zeitbuchungen und Kosten (Modul Zeit und Kosten) |
| Mitglieder, ohne die ausgeschlossenen Rollen | – |
| Termine der Arbeitspakete: werden mitkopiert, sofort neu planen | – |

Die Dokumentation rät, die Module Budgets und Zeit und Kosten in Vorlagen gar nicht zu pflegen, weil ihre Daten und Einstellungen nicht übernommen werden. Die Arbeitspakete kommen dagegen mit ihren Feldern an, auch mit den alten Terminen der Vorlage (prüfen); deshalb im neuen Projekt die Termine sofort prüfen und neu planen (Gantt aus Lab 3.1).

Quelle: [Project templates](https://www.openproject.org/docs/user-guide/projects/project-templates/), abgerufen am 16.12.2026. Projektvorlagen gibt es seit Version 11.0 (07.10.2020) in der kostenlosen Community-Edition (Stand 16.12.2026).

## Projekt als Vorlage festlegen

Nur Administratorinnen und Administratoren dürfen ein Projekt als Vorlage festlegen oder die Markierung entfernen. Ohne Administratorrechte übernimmt die Administration diesen Schritt. Entfernen geht über denselben Weg: `⋯ → Als Vorlage entfernen` (Remove from templates, prüfen) oder den Schalter auf „Off“.

| Weg | Klickpfad |
| --- | --- |
| Über die Projektinformationen | Projekteinstellungen → Information → ⋯ oben rechts → Als Vorlage festlegen (Set as template) |
| Über die Vorlagen-Einstellungen | Projekteinstellungen → Template → Schalter „Set as template“, darunter die auszuschließenden Rollen → Save |

![Projekteinstellungen Information mit geöffnetem Menü und dem Eintrag Set as template](https://www.openproject.org/docs/user-guide/projects/project-templates/openproject_userguide_projects_project_template-5236ae1c.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/projects/project-templates/), abgerufen am 16.12.2026 · englische Oberfläche._

Englische Beschriftungen stehen in Klammern (deutsche Beschriftung in der Instanz prüfen).

## Neues Projekt aus einer Vorlage

1. „+“ in der Kopfleiste → Projekt.
2. Im Fenster „New project“ die Vorlage statt „Blank project“ (leeres Projekt) wählen.
3. Mit „Continue“ bestätigen.
4. Name eingeben.
5. Kennung (Identifier) prüfen.
6. Übergeordnetes Projekt im Feld „Subproject of“ wählen.
7. Mit „Complete“ abschließen.

Zur Auswahl stehen Vorlagen, die öffentlich sind oder in denen eine Mitgliedschaft besteht. Anwenden darf jede Person mit dem Recht, Projekte anzulegen (globale Rolle, Lab 2.2); bei einem Teilprojekt zusätzlich das Recht, Unterprojekte im übergeordneten Projekt anzulegen (prüfen).

![Fenster New project mit Blank project und mehreren Vorlagen zur Auswahl](https://www.openproject.org/docs/getting-started/projects/openproject_getting_started_create_new_project_select_template-6b855ca4.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/projects/), abgerufen am 16.12.2026 · englische Oberfläche._

## Vorlage oder Projekt duplizieren

| | Projektvorlage | Projekt duplizieren |
| --- | --- | --- |
| Zweck | wiederkehrendes Muster für viele Projekte | einmalige Kopie eines bestimmten Projekts |
| Wer | festlegen: Administration; anwenden: wer Projekte anlegen darf | Rolle mit dem Recht zum Kopieren von Projekten |
| Auswahl der Inhalte | fest, aus der Vorlage | je Kopie per Häkchen (Arbeitspakete, Wiki, Boards, Mitglieder, Versionen …) |
| Klickpfad | „+“ → Projekt → Vorlage wählen | Projekteinstellungen → Information → ⋯ → Duplicate |

Das Recht zum Kopieren gehört nur in wenige Hände: Die Kopie enthält auch Daten, die die kopierende Person selbst nicht sehen darf ([Roles and permissions](https://www.openproject.org/docs/system-admin-guide/users-permissions/roles-permissions/), abgerufen am 16.12.2026).

## Vorlagenprojekte in der Praxis

- Ein eigenes Vorlagenprojekt pflegen, klar benannt, z. B. „Standort-Rollout [Vorlage]“, statt ein laufendes Projekt als Vorlage zu nutzen: Im laufenden Projekt ändern sich Status, Termine und Inhalte täglich, und jede neue Kopie erbt diesen Zwischenstand.
- Darin Phasen, Aufgaben mit Aufwand, Meilensteine, Boards und Wiki-Gerüst; keine Stunden, keine Budgets.
- Rollen ausschließen, die nicht automatisch in jedes neue Projekt gehören.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| „Als Vorlage festlegen“ fehlt im Menü | keine Administratorrechte | Schritt übernimmt die Administration |
| Vorlage erscheint nicht in der Auswahl | Vorlage nicht öffentlich und keine Mitgliedschaft darin | Mitgliedschaft prüfen (Lab 2.2) oder Vorlage öffentlich machen lassen |
| Mehrere Vorlagen mit gleichem Namen | Vorlagen anderer Projekte mit demselben Namen sind sichtbar | Beschreibung lesen, Vorlagen eindeutig benennen |
| Kennung (Identifier) bereits vergeben | Kennungen sind in der ganzen Instanz eindeutig | Kennung ändern, z. B. um ein Kürzel ergänzen |
| Neues Projekt hängt nicht unter dem Programm | übergeordnetes Projekt nicht gewählt | Projekteinstellungen → Information → übergeordnetes Projekt nachtragen |
| Stunden oder Budget fehlen im neuen Projekt | werden nie kopiert | so gewollt; neu planen |
| Neues Projekt aus Versehen leer oder falsch angelegt | „Blank project“ oder falsche Vorlage gewählt | Projekt löschen lassen (`Projekteinstellungen → Information → ⋯ → Löschen`, je nach Rechten nur die Administration), dann neu anlegen |

## Fazit

- Vorlage = Projekt mit Markierung „Vorlage“; neues Projekt mit fertiger Struktur in zwei Minuten statt Neuaufbau von Hand.
- Kopiert werden Struktur, Arbeitspakete, Wiki, Boards, Einstellungen; nicht Budgets und Zeitbuchungen.
- Festlegen darf nur die Administration, anwenden jede Person mit dem Recht, Projekte anzulegen.

In der Übung wird „Infrastruktur“ zur Vorlage, daraus entsteht „Infrastruktur Standort B“.
