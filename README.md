<div align="center">

<img src="assets/kodschul-logo.png" alt="Kodschul" width="220" />

# OpenProject für Projektleitung und PMO

1-Tages-Workshop · OpenProject 17/18 · Deutsch

**Programme strukturieren, planen und Stunden sauber auswerten – in einem Werkzeug**

</div>

---

[Worum es geht](#worum-es-geht) · [Start](#start) · [Module](#module) · [Hilfe](#hilfe)

## Worum es geht

- Ein Projekt liegt heute oft in vier Werkzeugen: Plan in Excel, Aufgaben in Jira, Doku in Confluence, Stunden im Stundenzettel.
- OpenProject führt Struktur, Plan, Board, Wiki und Zeiterfassung in einem Open-Source-Werkzeug zusammen.
- Der Workshop baut ein komplettes Programm auf: vom leeren System bis zur Stundenauswertung und zur Projektvorlage.
- Ergebnis: eine Struktur Programm → Teilprojekt → Arbeitspaket, aus der die Auswertung am Monatsende ohne Excel entsteht.

| | |
| --- | --- |
| **Für** | Programm- und Projektleitung, Consulting, PMO (Project Management Office, zentrale Projektsteuerung) |
| **Vorkenntnisse** | Projektmanagement-Methodik; OpenProject nicht nötig |
| **Werkzeuge** | Browser, Zugang zu einer OpenProject-Instanz (installierte OpenProject-Umgebung) mit dem Recht, Projekte anzulegen; Python 3 nur für das optionale Skript |
| **Szenario** | IT-Dienstleister Nordwind, Programm „Plattform 2027“ mit zwei Teilprojekten |
| **Material** | Handout pro Lab mit Schritt-für-Schritt-Übung und Lösung, Szenario, Skript für jeden Projektstand |

## Start

1. Ziel und Tagesablauf lesen: [Kursüberblick](m00-overview/overview.md)
2. Szenario und Aufgabenlisten öffnen: [Szenario Plattform 2027](project/szenario-plattform-2027.md)
3. In OpenProject anmelden und mit [Lab 1.1](m01-projects/l01-overview/l01-overview-thx.md) beginnen.

## Module

| Modul | Kernthemen | Ergebnis |
| --- | --- | --- |
| 1 [OpenProject kennenlernen und Projekte strukturieren](m01-projects/l01-overview/l01-overview-thx.md) | Herkunft, Kosten, Vergleich mit Jira, Navigation, Programm und Teilprojekte | eigenes Programm mit zwei Teilprojekten |
| 2 [Arbeitspakete, Rollen und Rechte](m02-work-packages/l01-work-packages/l01-work-packages-thx.md) | Typen, Phasen, Filter, gespeicherte Ansichten, Mitglieder und Rollen | gegliederte Aufgabenliste, Team zugewiesen |
| 3 [Planen mit Gantt, Abhängigkeiten und Ressourcen](m03-planning/l01-gantt/l01-gantt-thx.md) | Gantt, Meilensteine, Vorgänger/Nachfolger, automatische Terminplanung, Auslastung | Terminkette, die sich selbst verschiebt |
| 4 [Boards und Wiki](m04-collaboration/l01-boards/l01-boards-thx.md) | Basis- und Aktions-Boards, Wiki-Verweise auf Arbeitspakete | Boards und Anforderungsseite mit Live-Status |
| 5 [Zeiterfassung, Auswertung, Vorlagen](m05-time-reports/l01-time-tracking/l01-time-tracking-thx.md) | Zeit buchen, Bericht je Teilprojekt und Aktivität, Projektvorlage | Stundenauswertung und neues Teilprojekt aus Vorlage |
| 6 [API, GitLab und Automatisierung](m06-api/l01-api-gitlab/l01-api-gitlab-thx.md) | API (Programmierschnittstelle) und Webhooks (automatische Meldungen), GitLab im Arbeitspaket, Umstieg von Jira | Bild, was sich automatisieren lässt |

- Jedes Lab hat drei Seiten: Theorie (`-thx`), Übung Schritt für Schritt mit Klickpfad und Bild (`-exc`), Lösung mit fertigem Stand (`-sol`).
- Alle Labs mit Zeiten: [Module und Labs](m00-overview/topics.md).

## Hilfe

- **Projektstand nachziehen:** den Stand nach jedem Lab per Skript anlegen (API-Token = persönlicher Zugangsschlüssel aus `Avatar → Konto → Zugriffstoken`), z. B. Starter für Lab 3.2: `python3 project/stand/stand.py --url <Instanz> --token <API-Token> --kuerzel AB --nach 3.1`. Details: [Projektstand per Skript](project/stand/README.md).
- **Lösungen vergleichen:** jede Übung hat eine Lösungsseite im selben Ordner.
- **Nachschlagen:** [Glossar](m00-overview/glossary.md) · [FAQ](m00-overview/faq.md) · [Best Practices](m00-overview/best-practices.md) · [Umstieg von Jira](m06-api/01-jira-migration.md)

---

<div align="center">
<sub>© Nextise GmbH · <a href="https://www.kodschul.com">kodschul.com</a> · Kompetenz aufbauen – von der sicheren KI-Anwendung bis zur modernen IT-Basis</sub>
</div>
