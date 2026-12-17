# Lab 2.2: Mitglieder, Rollen, Rechte

**Leitfragen:**

<details>
<summary>Wer soll Stunden buchen, wer nur lesen dürfen?</summary>

Das Team bucht Stunden und bearbeitet Aufgaben; Auftraggeber und Leitung lesen. In OpenProject regelt das die Rolle, die eine Person im Projekt hat.

</details>

<details>
<summary>Was passiert, wenn alle alles dürfen?</summary>

Versehentliche Änderungen, vertrauliche Stunden für alle sichtbar und keine klare Verantwortung.

</details>

- Wer in einem Projekt etwas sehen oder tun soll, wird dort **Mitglied** mit einer **Rolle**.
- Eine Rolle bündelt Rechte; welche Rollen es gibt und was sie dürfen, legt die Administration fest.
- Mitgliedschaft gilt je Projekt: Jedes Teilprojekt bekommt seine Mitglieder eigens.

## Steckbrief Rollen und Rechte

| Frage | Antwort |
| --- | --- |
| Was ist es? | Ein Mitglied ist eine Person (oder Gruppe) in einem Projekt, eine Rolle ein Bündel von Rechten. Projektrollen gelten je Projekt, globale Rollen für die ganze Instanz (Installation von OpenProject). |
| Wann einsetzen? | In jedem Projekt mit Team, Auftraggebern oder vertraulichen Inhalten. Nicht für einzelne Aufgaben: Sichtbarkeit gilt je Projekt. |
| Typische Einsätze | Team als Mitglied, Leitung und Auftraggeber als Leser, vertrauliches Teilprojekt mit eigenem Kreis, Projektadmin verwaltet die Mitglieder. |
| So funktioniert es | **Mitglieder → + Mitglied** → Person und Rolle wählen. Welche Rechte eine Rolle hat, legt die Administration fest; jedes Teilprojekt bekommt seine Mitglieder eigens. |
| Alternativen | Jira (Berechtigungsschema je Projekt, Security Level je Issue), Excel-Dateien (Freigabe nur für die ganze Datei). |
| Best Practices | Wenige Rollen, Gruppen statt Einzelpersonen aufnehmen, Administrationsrechte nur für wenige Vertrauenspersonen, Vertrauliches nicht in öffentliche Projekte legen. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Mitglied | Person (oder Gruppe), die in einem Projekt etwas sehen oder tun darf. |
| Projektrolle | Bündel von Rechten innerhalb eines Projekts, z. B. Projektadmin, Mitglied, Leser; wie ein Schlüsselbund, der bestimmte Türen eines Gebäudes öffnet. |
| Globale Rolle | Rechte außerhalb einzelner Projekte, z. B. neue Projekte anlegen oder Benutzerkonten verwalten. |
| Non-member (Nicht-Mitglied) | eingebaute Rolle für angemeldete Personen ohne Mitgliedschaft; greift nur in öffentlichen Projekten. |
| Administration | Personen mit vollen Rechten auf der ganzen Instanz (Installation von OpenProject); legen Rollen, Rechte, Typen und Status fest. |
| Recht (engl. Permission) | Einzelne Erlaubnis, z. B. Arbeitspakete anlegen, Zeit buchen, Mitglieder verwalten. |
| Gruppe | Sammlung von Benutzerkonten; als Mitglied aufgenommen, erhalten alle Personen der Gruppe die Rolle. |

## Mitgliedschaft je Projekt und Teilprojekt

- Mitglieder verwaltet das Modul **Mitglieder** (Members) im Projektmenü; dort stehen alle Personen und Gruppen mit ihren Rollen.
- Eine Person kann in verschiedenen Projekten verschiedene Rollen haben, z. B. Mitglied in „Infrastruktur“ und Leser im „Self-Service-Portal“.
- Mitgliedschaft gilt je Projekt: Wer im Programm Mitglied ist, muss im Teilprojekt eigens hinzugefügt werden. Eine automatische Übernahme vom übergeordneten Projekt beschreibt die Dokumentation nicht (Stand 16.12.2026). Vorteil: Ein Teilprojekt bleibt vertraulich, auch wenn das Programm viele Mitglieder hat.
- Wer ein Projekt anlegt, wird dort automatisch Mitglied, mit der Rolle, die die Administration für Projektersteller festgelegt hat.
- Zuweisen lassen sich Arbeitspakete nur an Mitglieder des Projekts.

![Mitgliederliste eines Projekts mit Namen und Rollen](https://www.openproject.org/docs/user-guide/members/openproject_user_guide_members_overview-80465f55.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/members/), abgerufen am 16.12.2026 · englische Oberfläche._

## Projektrollen im Vergleich

Namen und Rechte der Rollen legt die Administration jeder Instanz fest. Die Tabelle zeigt den üblichen Zuschnitt der drei Rollen, die der Kurs verwendet:

| Rolle | Darf typischerweise | Passt für |
| --- | --- | --- |
| Projektadmin | alles im Projekt, auch Mitglieder und Projekteinstellungen verwalten | Projektleitung |
| Mitglied | Arbeitspakete anlegen und bearbeiten, Aufgaben übernehmen, Zeit buchen | Team |
| Leser | ansehen, nichts ändern | Auftraggeber, Leitung, Nachbarteams |

- Was eine Rolle in der eigenen Instanz genau darf, zeigt der Link **View permissions** beim Hinzufügen eines Mitglieds oder das Info-Symbol neben der Rolle.
- Rolle ändern: in der Mitgliederliste ⋯ neben der Person → **Rollen verwalten** (Manage roles) → Rolle wählen → **Ändern** (Change).

## Rollen und Rechte in der Administration

- Projektrollen gelten innerhalb eines Projekts, globale Rollen für Aufgaben außerhalb von Projekten (z. B. Projekte anlegen).
- Die Administration hat volle Kontrolle; ihre Rechte lassen sich nicht einschränken. Deshalb bekommen nur wenige Vertrauenspersonen Administrationsrechte.
- Öffentliche Projekte sehen alle angemeldeten Personen über die Rolle **Non-member** (Nicht-Mitglied); Vertrauliches gehört nicht in ein öffentliches Projekt.
- Die Matrix Rolle × Recht steht unter `Administration → Users and permissions → Roles and permissions` und braucht Administrationsrechte (deutsche Beschriftung in der Instanz prüfen).

![Administration: Liste der Rollen mit Projektrollen und globalen Rollen](https://www.openproject.org/docs/system-admin-guide/users-permissions/roles-permissions/openproject_admin_guide_roles_permissions-e3be33b2.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/system-admin-guide/users-permissions/roles-permissions/), abgerufen am 16.12.2026 · englische Oberfläche, nur mit Administrationsrechten sichtbar._

Quellen: [Roles and permissions](https://www.openproject.org/docs/system-admin-guide/users-permissions/roles-permissions/), [Members](https://www.openproject.org/docs/user-guide/members/), abgerufen am 16.12.2026.

## Rollen und Rechte für Jira-Erfahrene

| Jira | OpenProject |
| --- | --- |
| Projektrollen und Berechtigungsschema (Permission scheme) | Projektrollen mit Rechten, zentral in der Administration |
| Gruppen | Gruppen, als Mitglied in ein Projekt aufnehmbar |
| Assignee | Zugewiesen; nur Mitglieder des Projekts sind wählbar |
| Security Level (Sichtbarkeit einzelner Issues einschränken) | Sichtbarkeit über Projekte: Vertrauliches in ein eigenes Teilprojekt mit eigenen Mitgliedern |

- Der eingebaute Jira Migrator (Werkzeug von OpenProject zum Übernehmen von Jira-Projekten) übernimmt Berechtigungsschemata und Rollen nicht; sie werden in OpenProject neu aufgebaut ([Jira migration](https://www.openproject.org/docs/installation-and-operations/jira-migration/), abgerufen am 16.12.2026).
- Issues mit Security Level kommen beim Import offen an, sichtbar für alle im Projekt; vorher prüfen.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Person fehlt in der Auswahl „Zugewiesen“ | nicht Mitglied im Teilprojekt oder Rolle ohne Recht, Aufgaben zu übernehmen | im Teilprojekt als Mitglied aufnehmen, Rolle Mitglied |
| Person sieht das Teilprojekt nicht | nur im Programm oder nur im anderen Teilprojekt aufgenommen | in jedem Teilprojekt eigens aufnehmen |
| Kein Button „+ Mitglied“ sichtbar | eigene Rolle darf keine Mitglieder verwalten | Projektadmin oder Administration fragen |
| Gesuchte Person nicht gefunden | Konto existiert auf der Instanz nicht | Konto von der Administration anlegen lassen; der Dialog bietet auch eine Einladung per E-Mail an |
| Leser kann nichts buchen | so gewollt: Leser hat keine Schreibrechte | Rolle Mitglied geben, wenn die Person mitarbeitet |
| Rolle „Leser“ fehlt in der Auswahl | Rolle auf der Instanz anders benannt (z. B. Reader) | Rollen über View permissions ansehen, Administration fragen |

## Fazit

- Sehen und Ändern hängt an der Rolle, die eine Person im jeweiligen Projekt hat.
- Teilprojekte bekommen ihre Mitglieder eigens; getrennte Teilprojekte heißen getrennte Sichtbarkeit.
- Team als Mitglied, Auftraggeber und Leitung als Leser.

In der Übung kommt das Nordwind-Team in beide Teilprojekte, die Aufgaben werden verteilt und der Unterschied zwischen Mitglied und Leser wird sichtbar.
