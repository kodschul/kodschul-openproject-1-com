# Lab 1.3: Programm, Projekt, Teilprojekt

**Leitfragen:**

<details>
<summary>Welche Zahlen will die Leitung am Monatsende sehen, und auf welcher Ebene?</summary>

Stunden und Kosten je Programm, Teilprojekt und Person. Die Projektstruktur bestimmt, was sich später getrennt auswerten lässt.

</details>

<details>
<summary>Wann verdient ein Teil eines Projekts ein eigenes Projekt?</summary>

Wenn er ein eigenes Team, eigene Rechte oder eigene Zahlen braucht. Sonst reicht eine Gruppe von Aufgaben innerhalb des Projekts.

</details>

<details>
<summary>Wer darf welches Teilprojekt sehen?</summary>

Rechte gelten je Projekt: Wer nur im Teilprojekt „Infrastruktur“ Mitglied ist, sieht „Self-Service-Portal“ nicht, solange es nicht öffentlich ist.

</details>

- In OpenProject ist jede Ebene über der Aufgabe ein Projekt: Programm, Projekt und Teilprojekt sind Projekte, die ineinander hängen.
- Die Struktur wird einmal am Anfang festgelegt; Berichte, Rechte und Vorlagen bauen darauf auf.

## Steckbrief Projekte und Teilprojekte

| Frage | Antwort |
| --- | --- |
| Was ist es? | Ein Projekt ist ein Behälter mit eigenen Mitgliedern, Modulen (Funktionsbereichen) und eigener Auswertung. Ein Teilprojekt ist ein Unterprojekt darunter; die Tiefe ist nicht begrenzt. |
| Wann einsetzen? | Ein Teilprojekt lohnt sich bei eigenem Team, eigenen Rechten oder eigenen Zahlen. Nicht für jede Aufgabengruppe; dafür genügt eine Phase (Eltern-Arbeitspaket mit Aufgaben darunter). |
| Typische Einsätze | Programm mit Teilprojekten, Projekte je Organisationseinheit, Produkt oder Kunde, getrennte Stundenberichte je Teilprojekt. |
| So funktioniert es | Über **+ → Projekt** mit „Unterprojekt von“ anlegen, danach Module je Projekt aktivieren. Programme und Portfolios als eigene Projektarten gibt es nur in Enterprise Premium; sonst dient ein oberstes Projekt als Programm. |
| Alternativen | Jira (Projekte flach, Epics als Klammer), Microsoft Project (Sammelvorgänge in einer Datei), Eltern-Arbeitspaket in OpenProject (Gliederung ohne eigene Rechte und Auswertung). |
| Best Practices | Struktur vor dem ersten Arbeitspaket festlegen, wenige Ebenen anlegen, Module in jedem Teilprojekt prüfen, Vertrauliches nicht in öffentliche Projekte legen. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Projekt | Behälter mit eigenen Mitgliedern, eigenen Modulen und eigener Auswertung |
| Unterprojekt (Teilprojekt) | Projekt, das unter einem anderen Projekt hängt; die Tiefe ist nicht begrenzt |
| Oberstes Projekt | Projekt ohne übergeordnetes Projekt; dient hier als Programm |
| Programm | Klammer für mehrere Projekte; als eigener Typ nur in Enterprise Premium |
| Portfolio | Sicht über mehrere Programme und Projekte; nur Enterprise Premium |
| Modul | Funktionsbereich eines Projekts, z. B. Gantt, Boards, Wiki, Zeit und Kosten; je Projekt ein- und ausschaltbar |
| Projektattribut | zusätzliches Feld am Projekt, z. B. Auftraggeber oder Kostenstelle; legt die Administration an |
| Kennung (Identifier) | eindeutiger Kurzname eines Projekts in der Adresse, z. B. `infra-ab`; auf der ganzen Instanz nur einmal vergeben |
| Öffentliches Projekt | Projekt, das alle angemeldeten Personen sehen, auch ohne Mitgliedschaft (Lab 2.2) |
| Leistungserfassung | Erfassen der geleisteten Stunden je Projekt und Aufgabe, als Grundlage für Abrechnung und Auswertung |
| Eltern-Arbeitspaket | Arbeitspaket mit untergeordneten Arbeitspaketen, z. B. eine Phase mit ihren Aufgaben (angelegt in Lab 2.1) |

## Projekt und Unterprojekt

Ein Unterprojekt entsteht wie jedes Projekt, nur mit einem übergeordneten Projekt: über **+ → Projekt** mit dem Feld „Unterprojekt von“ (Subproject of) oder im geöffneten Projekt über ⋯ → **+ Unterprojekt** (Add subproject). Das übergeordnete Projekt lässt sich später in den Projekteinstellungen ändern (Weg unter „Typische Fehler“). So wird aus Projekten ein Baum:

```text
Plattform <Kürzel>                    Programm (oberstes Projekt)
├── Infrastruktur                     Teilprojekt
│   └── Aufbau Rechenzentrum          Phase = Eltern-Arbeitspaket mit Aufgaben (Lab 2.1)
└── Self-Service-Portal               Teilprojekt
    └── Portal umsetzen               Phase = Eltern-Arbeitspaket mit Aufgaben (Lab 2.1)
```

![Formular für ein neues Projekt mit Auswahl des übergeordneten Projekts](https://www.openproject.org/docs/getting-started/projects/openproject_getting_started_create_new_sub_project_name-452ebb73.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/projects/), abgerufen am 16.12.2026 · englische Oberfläche._

## Struktur für die Leistungserfassung

| Ebene | In OpenProject | Wann |
| --- | --- | --- |
| Programm | Programm (Enterprise Premium) oder oberstes Projekt | Klammer für alle Berichte |
| Teilprojekt | Unterprojekt | eigenes Team, eigene Rechte, eigene Auswertung |
| Phase | Eltern-Arbeitspaket | Gliederung innerhalb eines Teilprojekts |
| Aufgabe | Arbeitspaket | hier werden Stunden gebucht |

> **Merksatz:** Zahlen oder Rechte getrennt → Teilprojekt; sonst Eltern-Arbeitspaket.

- Nicht für jede Aufgabengruppe ein Unterprojekt anlegen: Jedes Projekt braucht eigene Mitglieder, Module und Einstellungen.
- Die Dokumentation nennt als Beispiele für Projekte Organisationseinheiten einer Firma, Produkte oder Kunden ([Projects](https://www.openproject.org/docs/user-guide/projects/), abgerufen am 16.12.2026). Die Faustregel Teilprojekt gegen Eltern-Arbeitspaket ist eine Empfehlung dieses Kurses.

## Programme und Portfolios in Enterprise Premium

- Seit Version 17.0 (14.01.2026) kennt OpenProject Programme und Portfolios als eigene Projektarten; sie sind Teil von Enterprise Premium (15,95 € je Person und Monat, ab 100 Personen). Stand 16.12.2026.
- Ohne diesen Plan bleibt das Programm ein oberstes Projekt mit Unterprojekten. Aufbau, Rechte und Auswertung funktionieren gleich.
- Anlegen mit Premium: `Projektliste → + → Programm` (Schaltfläche zum Hinzufügen von Portfolio, Programm oder Projekt; Bild in der Übung, Aufgabe 1).

![Portfolio-Übersicht mit Programmen und Projekten](https://www.openproject.org/docs/user-guide/portfolios/openproject_user_guide_portfolios_overview-ce533793.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/portfolios/), abgerufen am 16.12.2026 · englische Oberfläche · Enterprise Premium._

Quellen: [Release 17.0.0](https://www.openproject.org/docs/release-notes/17/17-0-0/), [Enterprise guide](https://www.openproject.org/docs/enterprise-guide/), [Preise](https://www.openproject.org/pricing/), abgerufen am 16.12.2026.

## Projektattribute

Projektattribute sind Felder am Projekt selbst, z. B. Auftraggeber, Kostenstelle, Projektleitung. Die Administration legt sie an; im Projekt erscheinen sie auf der Projekt-Startseite und als Spalten in der Projektliste.

![Projektattribute auf der Projekt-Startseite](https://www.openproject.org/docs/user-guide/projects/project-home/project-attributes/openproject_user_guide_project_overview_project_attributes_section-8758ce3d.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/projects/project-home/project-attributes/), abgerufen am 16.12.2026 · englische Oberfläche._

## Module je Projekt

Module werden in jedem Projekt einzeln aktiviert: `Projekteinstellungen → Module` (engl. „Project settings → Modules“). Welche Module beim Anlegen schon aktiv sind, legt die Administration als Standard fest; jedes Teilprojekt wird einzeln geprüft.

| Modul (engl.) | Wofür | Im Kurs |
| --- | --- | --- |
| Arbeitspakete (Work packages) | Aufgaben, Phasen, Meilensteine | ab Lab 2.1 |
| Gantt-Diagramme (Gantt charts) | Zeitplan als Balkenplan | Lab 3.1 |
| Boards | Karten in Spalten, wie ein Jira-Board | Lab 4.1 |
| Wiki | Seiten zum Projekt | Lab 4.2 |
| Zeit und Kosten (Time and costs) | Stunden buchen und auswerten | Lab 5.1, 5.2 |

![Projekteinstellungen mit der Liste der Module](https://www.openproject.org/docs/user-guide/projects/project-settings/modules/openproject_user_guide_project_settings_modules-a4d12baa.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/projects/project-settings/modules/), abgerufen am 16.12.2026 · englische Oberfläche._

## Stundenauswertung je Teilprojekt

Ein Bericht im Programm kann die Teilprojekte einschließen und die Stunden je Teilprojekt in eigenen Zeilen zeigen. Das funktioniert nur, weil „Infrastruktur“ und „Self-Service-Portal“ eigene Projekte sind (Bericht in Lab 5.2).

## Für Jira-Erfahrene

| Jira | OpenProject |
| --- | --- |
| Projekt (flach) | Projekt mit Unterprojekten, beliebig tief |
| Hierarchie über Epics (große Aufgabe mit Unteraufgaben) oder Plans (Planungsfunktion von Jira Premium) | Eltern-Arbeitspakete innerhalb eines Projekts, Unterprojekte darüber |
| Custom Fields (benutzerdefinierte Felder) am Projekt | Projektattribute |

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Teilprojekt steht in der Projektliste neben statt unter dem Programm | übergeordnetes Projekt nicht gewählt | `Teilprojekt → Projekteinstellungen → Information → Projektbeziehungen → Unterprojekt von` (engl. „Project settings → Information → Project relations → Subproject of“, deutsche Beschriftung in der Instanz prüfen) |
| Fehlermeldung, die Kennung sei schon vergeben | ein Projekt gleichen Namens gibt es auf der Instanz schon | Kennung (engl. „Identifier“, Kurzname in der Adresse) mit Kürzel ergänzen, z. B. `infra-ab` |
| Menüpunkt „Gantt-Diagramme“ fehlt im Teilprojekt | Modul nur im Programm aktiviert | Module in jedem Teilprojekt einzeln aktivieren |
| Kein Eintrag „Programm“ beim Anlegen | Enterprise Premium fehlt | Programm als oberstes Projekt anlegen |
| Alle Angemeldeten sehen das Teilprojekt | Projekt als öffentlich markiert | auf der Projektübersicht Menü ⋯ (More) → nicht mehr öffentlich (engl. „Make private“; deutsche Beschriftung in der Instanz prüfen) |
| „+“ oder Eintrag „Projekt“ fehlt in der Kopfleiste | Konto darf keine Projekte anlegen | globale Rolle bei der Administration erfragen |

## Fazit

- Programm = oberstes Projekt, Teilprojekte = Unterprojekte, Phasen = Eltern-Arbeitspakete.
- Teilprojekt nur, wenn Zahlen oder Rechte getrennt sein sollen.
- Module sind je Projekt aktiv; Programme und Portfolios als eigene Art brauchen Enterprise Premium (Stand 16.12.2026).

Die Übung legt das eigene Programm „Plattform <Kürzel>“ mit zwei Teilprojekten an.
