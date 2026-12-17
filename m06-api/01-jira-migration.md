# Migration von Jira nach OpenProject

Jira ist das Ticket- und Projektwerkzeug des australischen Softwareherstellers Atlassian, als Cloud-Dienst beim Hersteller (Jira Cloud) oder auf eigenen Servern betrieben (Jira Server bzw. dessen Nachfolger Data Center, kurz DC, für große Umgebungen). Wer bestehende Jira-Projekte nach OpenProject holen will, hat vier Wege; ein gemeinsames Austauschformat zwischen Ticket-Systemen gibt es nicht.

Stand 16.12.2026, alle Quellen abgerufen am 16.12.2026. Aussagen des Herstellers OpenProject sind als solche gekennzeichnet.

## Steckbrief Jira Migrator

| Frage | Antwort |
| --- | --- |
| Was ist es? | In OpenProject eingebautes Importwerkzeug für Jira, das Jira live über dessen Programmierschnittstelle (API) liest. Laut Hersteller kostenlos, Stand 16.12.2026 noch Beta (Vorabversion). |
| Wann einsetzen? | Beim Umstieg von Jira Server oder Data Center 8.x–11.x. Nicht für Jira Cloud und nie ohne Testlauf auf einer Testinstanz. |
| Typische Einsätze | Pilotprojekt umziehen, Teams in Wellen migrieren, Verlauf, Kommentare, Anhänge und gebuchte Zeiten erhalten. |
| So funktioniert es | `Administration → Import`: Verbindung testen, Projekte wählen, Import in einen Prüfmodus, dann *Approve* (endgültig) oder *Revert* (verwirft den Lauf). Jira selbst bleibt unverändert. |
| Alternativen | CSV-Import (nur Grundfelder, max. 5.000 Zeilen), eigene Skripte über beide APIs, Dienstleister (Hersteller oder Partner, auch für Logik aus Jira-Apps wie ScriptRunner). |
| Best Practices | Vorher Typen, Status und Felder vereinfachen, auf einer Testinstanz pilotieren und Issues mit Sicherheitsstufe klären. Nach dem Umzug Jira nur noch lesbar schalten. |

## Wege von Jira zu OpenProject

| Weg | Jira Cloud | Übernimmt | Reife |
| --- | --- | --- | --- |
| **Jira Migrator** (in OpenProject eingebaut, `Administration → Import`) | nein, nur Server/DC 8.x–11.x | Issues (Jira-Tickets), Kommentare, Anhänge, Verlauf, Sprints, gebuchte Zeiten u. a. | Beta (Vorabversion, noch nicht für den produktiven Einsatz freigegeben) |
| **CSV-Import** (Comma-separated values, Tabelle als Textdatei; seit 18.0) | über einen CSV-Export aus Jira | nur Grundfelder, max. 5.000 Zeilen | neu |
| **Eigene Skripte** über beide APIs (Application Programming Interface, Programmierschnittstelle) | ja | was das Skript abbildet | ungeprüft |
| **Dienstleister** (Hersteller oder Partner) | ja | je Auftrag, auch ScriptRunner-Logik | Projektgeschäft |

Quellen: [Jira-Migration-Doku](https://www.openproject.org/docs/installation-and-operations/jira-migration/), [Release 18.0.0 vom 02.12.2026](https://www.openproject.org/docs/release-notes/18-0-0/), [CSV-Import-Doku](https://www.openproject.org/docs/user-guide/work-packages/importing/).

- **Kein Standardformat:** Der Jira Migrator liest Jira live über dessen REST-API (Representational State Transfer, Web-Schnittstelle) mit dem Token eines Jira-Administrators, nicht aus einer Exportdatei. Als Datei nimmt OpenProject nur CSV an; die OpenProject-API hat keinen eigenen Import-Endpunkt (Adresse der API, an die man ganze Datenbestände schicken könnte). ([Doku](https://www.openproject.org/docs/installation-and-operations/jira-migration/), [CSV-Import](https://www.openproject.org/docs/user-guide/work-packages/importing/))
- **Sync-Plattformen** wie Getint, Exalate oder Relokia (Dienste, die Ticket-Systeme verbinden oder umziehen) führen OpenProject in ihren Listen nicht. ([Getint](https://www.getint.io/integrations), [Exalate](https://exalate.com/integrations/), [Relokia](https://help-desk-migration.com/supported-platforms/))

## Jira Migrator

- Seit 17.4 (Release Notes 23.04.2026) ohne Sonderschalter nutzbar, als Beta; mit 18.0 (02.12.2026) erweitert um Links als Beziehungen, Sub-tasks (Unteraufgaben) als Kind-Arbeitspakete, Sprints (feste Arbeitszeiträume aus Scrum), Labels, Beobachter und gebuchte Zeit. ([17.4.0](https://www.openproject.org/docs/release-notes/17/17-4-0/), [18.0.0](https://www.openproject.org/docs/release-notes/18-0-0/))
- Laut Hersteller noch Beta und nur für Testumgebungen gedacht; laut Produktseite kostenlos („Free Jira migration tool“). ([Doku](https://www.openproject.org/docs/installation-and-operations/jira-migration/), [Produktseite](https://www.openproject.org/jira-migrator/))
- Jira Cloud wird nicht unterstützt; laut FAQ (Frequently Asked Questions, häufige Fragen) ist Cloud ein eigenes Vorhaben („separate workstream“). ([FAQ](https://www.openproject.org/docs/installation-and-operations/jira-migration/faq/))
- Ablauf: Verbindung testen → Projekte wählen → Import in einen **Prüfmodus** → *Approve* (endgültig, nicht rückgängig) oder *Revert* (verwirft nur diesen Lauf). Jira selbst bleibt unverändert, der Migrator liest nur. ([Doku](https://www.openproject.org/docs/installation-and-operations/jira-migration/))
- Übernimmt u. a.: Projekte, Versionen, Sprints, Issues mit Keys (Ticketnummern wie `PROJ-123`), Beschreibung, Verlauf, Kommentare, Anhänge, Sub-tasks, Links (blocks, relates, duplicates), Worklogs (in Jira gebuchte Zeiten) als Zeitbuchungen, Labels, einen Teil der benutzerdefinierten Felder, Personen, Gruppen, Status, Typen. ([Doku](https://www.openproject.org/docs/installation-and-operations/jira-migration/))

## Was der Jira Migrator nicht mitnimmt

| Bereich | Folge in OpenProject |
| --- | --- |
| Workflows, Berechtigungsschemata und Rollen | neu aufbauen |
| Boards (Filter, Spalten, Swimlanes = Zeilen im Board), Backlog-Reihenfolge | neu aufbauen |
| Epic-Links (Zuordnung eines Tickets zu seinem Epic, dem großen Sammelthema) | Epics kommen an, ihre Kinder werden nicht verknüpft |
| Components (Komponenten zum Gruppieren von Tickets) | fehlen |
| Story Points | nur als benutzerdefiniertes Feld, nicht im Burndown (Diagramm der Restarbeit im Sprint) |
| Daten aus Jira-Apps wie Tempo (Zeiterfassung), Xray (Testfälle und Testergebnisse) und ScriptRunner (Automatisierungs-App für Jira) | fehlen |
| gespeicherte Filter, Dashboards | neu aufbauen |

Quellen: [Doku](https://www.openproject.org/docs/installation-and-operations/jira-migration/), [FAQ](https://www.openproject.org/docs/installation-and-operations/jira-migration/faq/).

## Sicherheitsstufen aus Jira

- Issues mit Sicherheitsstufe (Security Level, in Jira nur für bestimmte Personen sichtbar) sowie eingeschränkte Kommentare und Worklogs kommen **offen** an: sichtbar für alle im Projekt, auch für die automatisch angelegte Rolle „JiraMember“.
- Vorher in Jira finden, z. B. mit der JQL-Abfrage (Jira Query Language) `level is not EMPTY`, und klären, wohin diese Issues gehören.

Quellen: [Doku](https://www.openproject.org/docs/installation-and-operations/jira-migration/), [Pre-Migration-Checkliste](https://www.openproject.org/docs/installation-and-operations/jira-migration/pre-migration-checklist/).

## CSV-Import seit 18.0

- Ort: Projekteinstellungen; Recht „Import work packages“, standardmäßig nur Projekt-Admin.
- Pflichtfeld nur der Titel; optional u. a. Typ, Status, Priorität, Version, Zuständig, Start, Ende, Aufwand.
- Nicht möglich: Eltern und Kinder, Beziehungen, benutzerdefinierte Felder, Anhänge, Kommentare; jede Zeile wird ein neues Arbeitspaket.
- Grenzen: 5.000 Zeilen (Standard, änderbar nur am Server), 5 MB je Datei; Prüflauf vorab, Import ganz oder gar nicht.
- Für Jira nur eine Notlösung; gut geeignet für Excel-Pläne.

Quelle: [CSV-Import-Doku](https://www.openproject.org/docs/user-guide/work-packages/importing/).

## Dienstleister für große Jira-Umgebungen

- Hersteller und Partner bieten Migrationen an, auch für Umgebungen mit ScriptRunner. Für ScriptRunner gibt es keinen Konverter: Skripte erfassen, Kernfunktionen prüfen, den Rest über API und Webhooks (automatische Meldungen an andere Systeme) neu bauen (Hersteller, [Blog 30.09.2026](https://www.openproject.org/blog/migrating-jira-scriptrunner-to-openproject/)).
- Beispiel: Der Rahmenvertrag des ITZBund (Informationstechnikzentrum Bund, IT-Dienstleister des Bundes) mit OpenProject vom 06.11.2026 umfasst laut Hersteller auch die Migration bestehender Jira-Umgebungen inklusive ScriptRunner ([Blog 24.11.2026](https://www.openproject.org/blog/itzbund-jira-alternative-openproject/)).
- Preise für Migrationsleistungen sind nicht veröffentlicht.

## Laufzeit einer Migration

- Offizielle Leistungszahlen (Laufzeiten, Mengengrenzen, Paketgrößen) gibt es nicht.
- Die Dauer hängt laut FAQ ab von der Leistung der Jira-API, deren Drosselung, der Kapazität der OpenProject-Instanz, der Datenqualität und der Menge an Anhängen.
- Empfehlung des Herstellers: mehrere gemessene Testläufe, z. B. je ein Standard-, ein stark angepasstes, ein großes Projekt und eines mit wichtigen Apps.

Quelle: [FAQ](https://www.openproject.org/docs/installation-and-operations/jira-migration/faq/).

## Vorgehen bei einer Jira-Migration

1. **Bestand erfassen, Typen vereinfachen:** Projekte, Issue-Zahlen, Anhänge, Workflows, Apps; Namen von Typen, Status und Prioritäten vereinheitlichen, Dubletten bereinigen, Projektschlüssel höchstens 10 Zeichen ([Checkliste](https://www.openproject.org/docs/installation-and-operations/jira-migration/pre-migration-checklist/)). Laut Hersteller ist OpenProject kein 1:1-Ersatz; der Umstieg eignet sich zum Vereinfachen ([FAQ](https://www.openproject.org/docs/installation-and-operations/jira-migration/faq/)).
2. **Pilot auf einer Testinstanz** mit Sicherung beider Systeme und gemessenen Testläufen ([Checkliste](https://www.openproject.org/docs/installation-and-operations/jira-migration/pre-migration-checklist/), [FAQ](https://www.openproject.org/docs/installation-and-operations/jira-migration/faq/)).
3. **Prüfmodus, dann freigeben:** Anzahl der Issues, Anhänge und Mitgliedschaften vergleichen, erst dann *Approve* (endgültig) ([Doku](https://www.openproject.org/docs/installation-and-operations/jira-migration/)).
4. **In Wellen umziehen, Jira danach nur lesbar:** einfache Teams zuerst, weil sie wenig Sonderkonfiguration haben und Erfahrungen für die schwierigen Teams liefern; Jira nur lesbar, damit niemand in zwei Systemen parallel pflegt.

Ergänzt Lab 6.1 (API, Webhooks, GitLab). Weitere Jira-Gegenüberstellungen stehen in den Labs 2.1 (JQL), 4.1 (Boards, Sprints), 4.2 (`#123`-Verweise) und 5.1 (Zeit in Stunden statt Tagen).
