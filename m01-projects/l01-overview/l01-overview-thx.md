# Lab 1.1: OpenProject im Überblick: Herkunft, Nutzer, Kosten, Jira

**Leitfragen:**

<details>
<summary>In wie vielen Werkzeugen liegt heute ein einziges Projekt?</summary>

Oft in vier bis fünf: Plan in Excel oder MS Project (Microsoft Project, Planungsprogramm am Desktop), Aufgaben in Jira (Ticket-System von Atlassian), Dokumentation in Confluence (Wiki von Atlassian), Stunden im Stundenzettel.

</details>

<details>
<summary>Wo stehen die Stunden, wo der Plan, und wer führt beides zusammen?</summary>

Getrennt. Meist führt das PMO (Project Management Office, zentrale Projektsteuerung) beides am Monatsende von Hand zusammen.

</details>

- OpenProject bündelt Plan, Aufgaben, Boards, Wiki und Stunden eines Projekts in einem Werkzeug im Browser.
- Die Grundfunktionen sind kostenlos; einige Funktionen für Programme und Ressourcen kosten Lizenzgebühren.

## Steckbrief OpenProject

| Frage | Antwort |
| --- | --- |
| Was ist es? | Open-Source-Software (Quellcode frei einsehbar) für Projektmanagement im Browser. Plan, Aufgaben, Boards, Wiki und Stunden liegen in einem Werkzeug; die erste Version erschien 2012. |
| Wann einsetzen? | Bei Projekten mit Phasen, Terminen, Stundenerfassung oder der Pflicht, Daten im eigenen Haus zu halten. Weniger geeignet für kleine To-do-Listen und für große Software-Teams mit fein geregelten Abläufen (Workflows). |
| Typische Einsätze | Programme mit Teilprojekten, klassische und agile Arbeit im selben Projekt, Stunden je Aufgabe, Behörden wie ITZBund und openDesk (Details unten). |
| So funktioniert es | Jedes Projekt schaltet Module (Funktionsbereiche wie Gantt, Wiki, Zeit) ein; jede Aufgabe ist ein Arbeitspaket. Die Community-Edition ist kostenlos und läuft nur auf eigenem Server (on-prem), die Enterprise-Edition schaltet Zusatzfunktionen per Lizenz frei und ist auch als Cloud beim Hersteller erhältlich. |
| Alternativen | Jira (stärker bei agiler Tiefe und Erweiterungen), Microsoft Project (Planung am Desktop), Excel oder Microsoft Planner (kleine Vorhaben), Redmine (Vorläufer von OpenProject, ebenfalls Open Source). |
| Best Practices | Projektstruktur vor den Aufgaben festlegen, nur benötigte Module einschalten, Version und Lizenzstufe der eigenen Instanz kennen. Den eigenen Server regelmäßig aktualisieren, weil es keine Langzeit-Version (LTS) gibt. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Open Source | Quellcode ist frei einsehbar und darf weiterentwickelt werden; bei OpenProject unter der Lizenz GPL v3 (GNU General Public License) |
| Fork (Abspaltung) | Entwickler übernehmen den Code eines Projekts und führen ihn eigenständig weiter, wie eine Kopie, die eigene Wege geht |
| Community-Edition | kostenlose Fassung, nur auf eigenem Server |
| Enterprise-Edition | derselbe Code, Zusatzfunktionen per Lizenzschlüssel freigeschaltet; Pläne Basic, Professional, Premium, Corporate |
| On-prem (on premises) | Betrieb auf einem eigenen Server im Haus, die eigene IT (Informationstechnik-Abteilung) ist zuständig |
| Cloud | Betrieb beim Hersteller, Zugriff nur über den Browser |
| Hauptversion | große Version mit neuer Nummer vor dem Punkt (17 → 18), oft mit geänderter Oberfläche |
| LTS (Long Term Support) | Version, die jahrelang Korrekturen bekommt; gibt es bei OpenProject nicht |
| Patch | kleine Korrekturversion mit Fehler- oder Sicherheitsbehebung, dritte Stelle der Nummer (18.0.1 → 18.0.2) |
| Release Notes | Liste des Herstellers, was jede Version neu bringt |
| SSO (Single Sign-on) | Anmeldung mit dem Firmenkonto, ohne eigenes Passwort für OpenProject |
| Docker | Verpackung einer Software samt allem, was sie braucht, als Image (Installationspaket), das auf jedem Server gleich startet |
| Sprint | fester Zeitabschnitt (meist zwei Wochen), in dem ein agiles Team eine vereinbarte Menge Arbeit erledigt |

## Ein Projekt verteilt auf Excel, Jira, Confluence und Stundenzettel

- Plan in Excel oder MS Project, Aufgaben in Jira, Doku in Confluence (eigene Lizenz), Stunden im Stundenzettel: vier Werkzeuge, vier Datenstände.
- Jedes Werkzeug kennt nur seinen Teil. Wer wissen will, wie viele Stunden in welcher Phase stecken, baut die Antwort am Monatsende in Excel zusammen.

## OpenProject auf einen Blick

OpenProject ist eine Open-Source-Software für Projektmanagement im Browser: Arbeitspakete (Aufgaben), Gantt-Plan (Balkenplan), Boards (Aufgabenkarten in Spalten), Zeit- und Kostenerfassung und Wiki in einem Werkzeug, auf eigenem Server oder in der Cloud des Herstellers. Wie ein gemeinsamer Projektordner, in dem Plan, Aufgabenliste und Stundenzettel aufeinander verweisen.

![OpenProject: Arbeitspaketliste mit geöffnetem Arbeitspaket in der geteilten Ansicht](https://www.openproject.org/docs/user-guide/work-packages/work-package-views/openproject-user-guide-work-packages-split-screen-view-22df10af.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-views/), abgerufen am 16.12.2026 · englische Oberfläche._

| Punkt | Stand 16.12.2026 |
| --- | --- |
| Hersteller | OpenProject GmbH, Berlin; arbeitet „remote first“ mit Team u. a. in Deutschland, Frankreich, Großbritannien, Spanien, USA; ca. 45 Mitarbeitende (Aug. 2024, Hersteller) |
| Lizenz | Community-Edition unter GPL v3 |
| Technik | Ruby on Rails (Baukasten für Webanwendungen in der Programmiersprache Ruby) im Hintergrund, Angular (Baukasten von Google für Web-Oberflächen) für die Oberfläche |
| Kunden | „mehr als 2.500 Unternehmenskunden“ weltweit (Hersteller, 23.11.2026) |
| Mobil | App für iOS und Android, noch Beta (Testphase) |

Quellen: [Impressum](https://www.openproject.org/de/rechtliches/impressum/), [Über uns](https://www.openproject.org/de/ueber-uns/), [Pressemitteilung 23.11.2026](https://www.openproject.org/de/presse/pressemitteilung-openproject-itzbund-jira/), [Wikipedia: OpenProject](https://en.wikipedia.org/wiki/OpenProject), [Mobile app guide](https://www.openproject.org/docs/mobile-app-guide/), abgerufen am 16.12.2026.

### Redmine, der Vorläufer

Redmine ist ein Open-Source-Werkzeug für Projekte und Tickets im Browser, erschienen am 25.06.2006, entwickelt von Jean-Philippe Lang. Es konnte schon damals Unterprojekte, Tickets, Gantt, Wiki und Zeiterfassung; OpenProject hat diesen Aufbau geerbt.

![Redmine-Demoseite im Browser mit Projektliste und Menü, Stand 2009](https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6a/Redmine-demo.png/960px-Redmine-demo.png)

_Quelle: Wikimedia Commons, Redmine-demo.png, Screenshot 11.12.2009, CC BY 3.0 (https://commons.wikimedia.org/wiki/File:Redmine-demo.png), abgerufen am 16.12.2026._

### Geschichte von Redmine bis OpenProject 18

| Datum | Ereignis |
| --- | --- |
| 25.06.2006 | Redmine erscheint: Open-Source-Projekttracker (Aufgaben- und Fehlerliste) auf Basis von Ruby on Rails, die Urform von OpenProject |
| Feb. 2011 | ChiliProject spaltet sich von Redmine ab (eingestellt 2015) |
| 04.10.2012 | OpenProject 1.0: eigener Fork mit Fokus auf Unternehmen, Sicherheit, Datenschutz |
| Okt. 2024 | OpenProject wird Projektmodul von openDesk, der Office-Suite des Bundes (betrieben vom ZenDiS, Zentrum für Digitale Souveränität) |
| 06.11.2026 | ITZBund (Informationstechnikzentrum Bund, IT-Dienstleister des Bundes) beauftragt OpenProject als Ersatz für Jira |
| 02.12.2026 | OpenProject 18.0; aktuell 18.0.2 vom 09.12.2026 |

Grund für den Fork laut Gründern: Leistung, Sicherheit und Barrierefreiheit ließen sich in Redmine nicht über Erweiterungen lösen, Änderungen wurden zu selten übernommen. Quellen: [Wikipedia: Redmine](https://en.wikipedia.org/wiki/Redmine), [opensource.com, 03.09.2013](https://opensource.com/business/13/9/openproject-interview), [Release Notes](https://www.openproject.org/docs/release-notes/), abgerufen am 16.12.2026.

### Versionen und Updates

| Version | Neu | Was damit geht |
| --- | --- | --- |
| 11.0 · 07.10.2020 | Projektvorlagen, manuelle Terminplanung | neues Projekt mit fertiger Struktur in Minuten; Termine von oben festlegen, ohne dass Unteraufgaben sie verschieben |
| 12.0 · 15.11.2021 | Benachrichtigungen (oben rechts, heute „Posteingang“) | alle Änderungen an eigenen Aufgaben an einem Ort, E-Mail als Tageszusammenfassung statt Einzelmails |
| 13.0 · 21.08.2023 | Baseline-Vergleich (Enterprise), Kalender-Abo, Projektordner in Nextcloud (Open-Source-Dateiablage) | Plan eines Stichtags neben dem heutigen Plan: was hat sich verschoben; Termine im Outlook-Kalender |
| 14.0 · 24.04.2024 | einheitliche Fortschrittsberechnung, Projektattribute | % Fertig aus Aufwand und Restaufwand berechnet; eigene Felder je Projekt, z. B. Auftraggeber, Kostenstelle |
| 15.0 · 13.11.2024 | Reiter „Aktivität“, SSO-Verwaltung (Enterprise) | Verlauf jedes Arbeitspakets mit Filtern und Reaktionen; SSO (Single Sign-on) = Anmeldung mit dem Firmenkonto |
| 16.0 · 21.05.2025 | „Meine Zeiterfassung“, interne Kommentare (Enterprise) | eigene Stunden der Woche im Kalender sehen und nachtragen; Kommentare nur für das eigene Team |
| 17.0 · 14.01.2026 | Programme und Portfolios (Enterprise Premium) | Programm = Klammer über zusammengehörige Projekte mit eigener Startseite für Status und Termine; Portfolio = Überblick über mehrere Programme für die Leitung, ohne einzelne Aufgaben |
| 18.0 · 02.12.2026 | CSV-Import, Labels, Sprint-Bericht, Ressourcenmanagement, KI-Textassistent | Arbeitspakete aus einer Excel-Tabelle (als CSV = Tabelle als Textdatei) einlesen; Schlagworte über Projekte hinweg; Restarbeit je Sprint-Tag als Kurve; verfügbare gegen geplante Stunden je Person (Enterprise Premium, Lab 3.3); Texte im Editor mit einem KI-Sprachmodell entwerfen lassen (Enterprise, Umfang prüfen) |

- Neue Funktionen etwa alle 4 Wochen als Version x.y, z. B. 17.4, meist mittwochs (selbst ausgezählt aus den Release Notes 2024–2026); Hauptversionen 1–2 pro Jahr; Patches mit Fehler- und Sicherheitskorrekturen etwa wöchentlich bis zweiwöchentlich.
- Kein LTS: „Generally, OpenProject only supports the latest stable release.“ Hauptversionen lassen sich nicht überspringen (16 → 17 → 18). Folge für den eigenen Server: Wer Updates aufschiebt, muss später mehrere Hauptversionen nacheinander einspielen.
- Cloud: Hersteller aktualisiert binnen 10 Tagen. On-prem: die eigene IT entscheidet, wann aktualisiert wird; die eigene Version steht unter `Administration → Information` (nur für Administratoren).

Quellen: [Release Notes](https://www.openproject.org/docs/release-notes/), [Statement on security](https://www.openproject.org/docs/security-and-privacy/statement-on-security/), [Upgrade-Guide](https://www.openproject.org/docs/installation-and-operations/operation/upgrading/), [Description of Services](https://www.openproject.org/legal/description-of-services/), abgerufen am 16.12.2026.

### Nutzer in Deutschland

| Wer | Ort | Was |
| --- | --- | --- |
| ITZBund (IT-Dienstleister der Bundesverwaltung) | Bonn, Nordrhein-Westfalen | Vertrag 06.11.2026: OpenProject ersetzt Jira, inkl. Umzug bestehender Jira-Umgebungen, 48 Monate, bis 1.450 Instanzen (= Installationen) |
| ZenDiS (Zentrum für Digitale Souveränität, GmbH des Bundes) | Bochum, Nordrhein-Westfalen | gibt openDesk heraus, den Open-Source-Arbeitsplatz für Behörden; OpenProject ist fester Baustein, erstmals genutzt bei der Ministerpräsidentenkonferenz Okt. 2024 |
| Landratsamt Enzkreis | Pforzheim, Baden-Württemberg | Fallstudie des Herstellers |
| Hochschule Coburg | Coburg, Bayern | Fallstudie des Herstellers |
| Logos laut Hersteller | bundesweit | u. a. Deutsche Bahn, Siemens, Charité, Fraunhofer, Stadt Köln; Umfang der Nutzung unbekannt |

Quellen: [Blog ITZBund, 24.11.2026](https://www.openproject.org/blog/itzbund-jira-alternative-openproject/), [borncity, 25.11.2026](https://borncity.com/news/itzbund-vergibt-jira-alternative-openproject-erhaelt-auftrag-ueber-48-monate/), [Blog openDesk, 06.11.2025](https://www.openproject.org/blog/digital-sovereignty-government-germany-opendesk/), [Kunden](https://www.openproject.org/customers/), Sitz der Organisationen laut Wikipedia, abgerufen am 16.12.2026.

### OpenProject und Jira in Zahlen

| Kennzahl | OpenProject (OpenProject GmbH, Berlin) | Jira (Atlassian, Sydney, Australien; Hersteller von Jira und Confluence) |
| --- | --- | --- |
| Kunden | > 2.500 Unternehmenskunden (23.11.2026) | > 125.000 Kunden (31.12.2025); Atlassian gesamt > 350.000 (30.06.2026) |
| Offenheit | Code seit 2012 öffentlich, 18.368 Sterne auf GitHub (Plattform für Quellcode) | nicht Open Source |
| Installationen | ca. 37 Mio. Downloads der Docker-Images (fertige Installationspakete) | – |

Quellen: Pressemitteilung OpenProject 23.11.2026, Atlassian-Aktionärsbrief Q2 und Jahresbericht 10-K, jeweils Geschäftsjahr 2026, [github.com/opf/openproject](https://github.com/opf/openproject), hub.docker.com, abgerufen am 16.12.2026. Die Hersteller zählen unterschiedlich.

### Einsatzbereiche

| Situation | Besser geeignet | Warum |
| --- | --- | --- |
| Klassische und hybride Projekte mit Phasen, Meilensteinen, Abhängigkeiten | OpenProject | Gantt mit automatischer Terminverschiebung schon in Community; Boards und Sprints für agile Teams im selben Projekt |
| Programme mit Teilprojekten und gemeinsamer Auswertung | OpenProject | Unterprojekte beliebig tief; ein Bericht summiert Stunden über alle Ebenen |
| Zeit- und Kostenerfassung am Arbeitspaket | OpenProject | Zeiterfassung, Stundensätze und Budgets eingebaut, keine Zusatz-App |
| Daten müssen im eigenen Haus bleiben (Behörde, Datenschutz) | OpenProject | Open Source auf eigenem Server; Jira auf eigenem Server endet 2029 (s. u.) |
| Große Software-Teams mit fein geregelten Abläufen | Jira | Workflows mit Bedingungen je Schritt; räumt auch der OpenProject-Vergleich ein |
| Viele Zusatzfunktionen und Automatisierungsregeln | Jira | laut Atlassian über 3.000 Erweiterungen (Apps) im Marketplace; Regeln ohne Programmieren |
| Eine Person plant komplexe Kapazitäten am Desktop | Microsoft Project | ausgefeilte Ressourcenplanung für Einzelplanende (prüfen) |
| Kleine Vorhaben ohne Rechte und Zeiterfassung | Excel, Microsoft Planner (einfache Aufgabenlisten von Microsoft) | schneller eingerichtet, keine Struktur nötig |

Quellen: [OpenProject vs. Jira (Hersteller-Blog, 06.10.2026)](https://www.openproject.org/blog/jira-feature-comparison/), [Jira Pricing](https://www.atlassian.com/software/jira/pricing), [Gantt](https://www.openproject.org/docs/user-guide/gantt-chart/), [Time and costs](https://www.openproject.org/docs/user-guide/time-and-costs/), abgerufen am 16.12.2026.

### Community, Enterprise on-prem und Enterprise Cloud

OpenProject gibt es als eine Software in drei Betriebsarten. Enterprise ist die Community-Edition plus Lizenzschlüssel (Enterprise-Token): Die Administration fügt ihn unter `Administration → Enterprise Edition` ein, danach sind die Zusatzfunktionen der gebuchten Stufe frei.

| | Community | Enterprise on-prem | Enterprise Cloud |
| --- | --- | --- | --- |
| Server | eigener Server im Haus | eigener Server im Haus | Rechenzentrum in der EU, Betrieb durch den Hersteller |
| Kosten | 0 € | ab 5,95 € je Person und Monat | ab 5,95 € je Person und Monat |
| Updates | selbst einspielen | selbst einspielen | spielt der Hersteller ein |
| Hilfe | Forum, Benutzerhandbuch | E-Mail, Telefon ab Professional | E-Mail, Telefon ab Professional |
| Ausprobieren | sofort | 14 Tage Testschlüssel | 14 Tage Test-Cloud |

Quellen: [Preise](https://www.openproject.org/pricing/), [Enterprise Edition](https://www.openproject.org/enterprise-edition/), abgerufen am 17.12.2026.

### Enterprise-Stufen

Die Stufen bauen aufeinander auf: Professional enthält alles aus Basic, Premium alles aus Professional. Auswahl:

| Stufe | Zusätzlich | Was das bringt |
| --- | --- | --- |
| Community | Gantt mit automatischer Planung, Boards, Wiki, Zeiterfassung, API, CSV-Import | Kernfunktionen kostenlos; alles aus diesem Kurs |
| Basic | Teamplaner, Baseline mit beliebigem Stichtag, Platzhalter-Benutzer, Knopf-Aktionen, eigenes Logo | Wochenplan je Person; Planung mit „Entwickler 1“, bevor Namen feststehen |
| Professional | Single Sign-on, interne Kommentare, KI-Textassistent, OneDrive und SharePoint | Anmeldung mit dem Firmenkonto; Kommentare nur für das eigene Team |
| Premium | Programme, Portfolios, Ressourcenmanagement, LDAP-Gruppen (LDAP = Firmen-Benutzerverzeichnis, z. B. Active Directory) | alle Projekte im Blick; verfügbare gegen geplante Stunden je Person |
| Corporate | openDesk, Nextcloud Hub, Virenscan für Anhänge (nur on-prem) | Anbindung an den Behörden-Arbeitsplatz openDesk |

Quellen: [Enterprise guide](https://www.openproject.org/docs/enterprise-guide/), [Preise](https://www.openproject.org/pricing/), abgerufen am 17.12.2026.

### Enterprise-Funktionen in einer Community-Instanz

Eine orange Raute neben einem Menüpunkt oder Modul markiert eine Enterprise-Funktion. Das Modul lässt sich auch ohne Lizenz einschalten, zeigt dann aber statt des Inhalts einen Hinweis mit der nötigen Stufe und „Kostenlose Testversion starten“.

![Projektkonfiguration, Module: orange Raute bei Ressourcenmanagement und Teamplaner](../../assets/images/m01/community-module-enterprise.png)

_Quelle: eigener Screenshot, OpenProject 18.0.2 Community, Testinstanz, 17.12.2026._

![Teamplaner ohne Lizenz: Hinweis „Beginnend mit dem Basic Enterprise Plan verfügbar“](../../assets/images/m01/community-teamplaner-gesperrt.png)

_Quelle: eigener Screenshot, OpenProject 18.0.2 Community, Testinstanz, 17.12.2026._

### Lizenzkosten

| Plan | € je Person und Monat | Mindestanzahl Cloud / on-prem | Wichtige Funktionen |
| --- | --- | --- | --- |
| Community | 0 | – (nur on-prem) | Gantt, Boards, Wiki, Zeiterfassung, API (Application Programming Interface, Schnittstelle für andere Programme) |
| Basic | 5,95 | 5 / 25 | Teamplaner, Baseline-Vergleich |
| Professional | 10,95 | 25 / 25 | Telefon-Support |
| Premium | 15,95 | 100 / 100 | Programme, Portfolios, Ressourcenmanagement |
| Corporate | auf Anfrage | ab ca. 250 | Anbindung an openDesk |

Cloud und eigener Server kosten je Person gleich viel. Welche Stufe die eigene Instanz hat, weiß die Administration (`Administration → Enterprise Edition`, nur mit Administrationsrechten). Funktionen höherer Stufen zeigen ohne Lizenz statt des Inhalts einen Hinweis auf die Enterprise-Edition. Jira Cloud zum Vergleich: Standard 8,48 $, Premium 15,56 $ je Person und Monat (Listenpreis, Staffel je Nutzerzahl). Quellen: [Preise](https://www.openproject.org/pricing/), [Enterprise guide](https://www.openproject.org/docs/enterprise-guide/), [Jira Pricing](https://www.atlassian.com/software/jira/pricing), abgerufen am 16.12.2026.

### Betrieb auf eigenem Server

| Nutzer | Prozessorkerne | Arbeitsspeicher (GB = Gigabyte) | Festplatte |
| --- | --- | --- | --- |
| bis 200 | 4 | 4 GB | 20 GB |
| 500 | 8 | 8 GB | 40 GB |
| 1.500 | 16 | 16 GB | 80 GB |

- Laufender Aufwand: Updates, Backups, Anmeldung per SSO, E-Mail-Versand, Zertifikat für die verschlüsselte Verbindung (HTTPS). Technik: Docker oder Linux-Pakete, Datenbanksystem PostgreSQL (Open Source).
- Belegt ist nur dieser Leitfaden des Herstellers; unabhängige Leistungsmessungen gibt es nicht. Quelle: [System requirements](https://www.openproject.org/docs/installation-and-operations/system-requirements/), abgerufen am 16.12.2026.

### Ende von Jira Data Center

Jira DC (Data Center) ist die Jira-Fassung für den eigenen Server. Atlassian hat am 08.09.2025 das Ende angekündigt: ab 30.03.2026 keine Neukunden, ab 30.03.2028 keine Erweiterungen, ab 28.03.2029 sind Jira und Confluence Data Center nur noch lesbar. Wer Daten im eigenen Haus halten muss, sucht Ersatz. Quelle: [Data Center End of Life](https://www.atlassian.com/licensing/data-center-end-of-life), abgerufen am 16.12.2026.

### OpenProject und Jira im Vergleich

![OpenProject: Status-Board mit Spalten je Status](https://www.openproject.org/docs/user-guide/agile-boards/openproject_userguide_boards_kanban-5c74ecc4.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/agile-boards/), abgerufen am 16.12.2026 · englische Oberfläche._

![Jira: Kanban-Board](https://wac-cdn.atlassian.com/dam/jcr:9c540103-16c2-4875-b579-1deee54101d1/Screen-kanban%20board.png)

_Quelle: Atlassian (https://www.atlassian.com/software/jira/features/kanban-boards), abgerufen am 16.12.2026._

Zeitplan: links OpenProject-Gantt über mehrere Projekte, rechts Jira Plans (projektübergreifende Planung, nur Jira Premium).

![OpenProject: Gantt-Diagramm über mehrere Projekte mit Abhängigkeiten](https://www.openproject.org/docs/user-guide/gantt-chart/OpenProject-overarching-project-planning-5f83c833.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/gantt-chart/), abgerufen am 16.12.2026 · englische Oberfläche, ältere Version._

![Jira Plans: Zeitachse über mehrere Teams und Projekte](https://images.ctfassets.net/zsv3d0ugroxu/1ZTlDTkHpKcFE1bbYrTNb5/000f19e0bbbd370fd7465fcde0ef7574/JSW_Cloud_Advanced_Roadmaps_TimelineOverview)

_Quelle: Atlassian Support (https://support.atlassian.com/jira-software-cloud/docs/how-do-i-read-my-advanced-roadmaps-plan/), abgerufen am 16.12.2026._

Arbeitspaket und Issue: Beide zeigen links Titel und Beschreibung, rechts die Felder. In OpenProject stehen gebuchte Zeit, Kosten und Bericht im selben Werkzeug (Bild oben unter „OpenProject auf einen Blick“); Jira erfasst Zeit am Issue, Stundenzettel und Auswertungen kommen meist über eine Zusatz-App wie Tempo.

![Jira: Issue-Ansicht mit Feldern rechts](https://images.ctfassets.net/zsv3d0ugroxu/LyyXjaMUHLF9ukzd9hcM6/e5a9aafb18c8d8129c1f0584c3f5ec3c/image-20250224-210422__1_.png)

_Quelle: Atlassian Support (https://support.atlassian.com/jira-cloud-administration/docs/configure-issue-layout/), abgerufen am 16.12.2026._

| Thema | OpenProject | Jira |
| --- | --- | --- |
| Betrieb | eigener Server oder Cloud in der EU (Europäische Union), Open Source | ab 2029 nur Cloud |
| Hierarchie | Projekte mit Unterprojekten, Programme | Projekte flach, Hierarchie über Epics (große Aufgaben mit Unteraufgaben) |
| Gantt, Abhängigkeiten | eingebaut, automatische Verschiebung | Timeline, projektübergreifend nur mit Plans (Planungsfunktion, Jira Premium) |
| Zeiterfassung | eingebaut, mit Kosten und Berichten | Stundenzettel meist per Zusatz-App wie Tempo |
| Abfragen | Filter und gespeicherte Ansichten | JQL (Jira Query Language, eigene Abfragesprache) |
| Automatisierung | Webhooks (automatische Meldung an andere Systeme), API; Knopf-Automationen (Schaltfläche im Arbeitspaket, die mehrere Felder auf einmal setzt) nur Enterprise | Regeln: Auslöser → Bedingung → Aktion |
| Wiki | Projekt-Wiki | Confluence, eigene Lizenz |
| Umstieg | Jira Migrator (eingebautes Umzugswerkzeug), Beta, nur für Jira Server und Jira DC (selbst betriebene Jira-Fassungen) | – |

Quellen: [OpenProject vs. Jira (Hersteller-Blog, 06.10.2026)](https://www.openproject.org/blog/jira-feature-comparison/), [Jira Migration](https://www.openproject.org/docs/installation-and-operations/jira-migration/), abgerufen am 16.12.2026. Der Vergleich stammt überwiegend vom Hersteller OpenProject.

### Vorteile und Grenzen

| Vorteile | Grenzen |
| --- | --- |
| Open Source, eigener Server, keine Bindung an einen Hersteller | kleineres Angebot an Erweiterungen |
| klassisch und agil in einem Werkzeug | Workflows weniger fein einstellbar, keine JQL |
| Zeiterfassung und Gantt ohne Zusatzkosten | viele Komfortfunktionen nur Enterprise, z. B. Teamplaner, Baseline |
| planbare Preise, Cloud = eigener Server | Jira Migrator und Mobil-App noch Beta |
| schnelle Entwicklung: 17 → 18 in elf Monaten | Lernkurve, volle Arbeitspaket-Ansicht (Nutzerbewertungen) |

Quellen: Hersteller-Vergleich (s. o.), [Cloudwards-Review (Testportal)](https://www.cloudwards.net/openproject-review), [Capterra (Bewertungsportal)](https://www.capterra.com/p/152761/OpenProject/reviews), abgerufen am 16.12.2026.

## Begriffe aus Excel, MS Project und Jira

| Bisher | In OpenProject |
| --- | --- |
| Excel-Zeile, MS-Project-Vorgang, Jira-Issue (Ticket) | Arbeitspaket |
| Sammelvorgang, Epic | Eltern-Arbeitspaket mit Kind-Arbeitspaketen |
| Meilenstein | Arbeitspaket vom Typ Meilenstein |
| Anordnungsbeziehung | Vorgänger/Nachfolger |
| Jira-Board | Board |
| Confluence-Seite | Wiki-Seite im Projekt |
| Stundenzettel | Zeitbuchung am Arbeitspaket |

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Menü sieht anders aus als im Handout | andere Version oder englische Doku-Bilder | Version bei der Administration erfragen, Sprache im Konto prüfen (Lab 1.2) |
| Programm, Teamplaner oder Baseline fehlt, oder es erscheint ein Hinweis auf die Enterprise-Edition | Enterprise-Funktion, Plan der Instanz reicht nicht | Plan erfragen; Programm als oberstes Projekt anlegen (Lab 1.3) |
| Neue Funktion aus den Release Notes fehlt | eigene IT hat noch nicht aktualisiert | Version unter `Administration → Information` prüfen lassen |

## Fazit

- OpenProject vereint Plan, Aufgaben, Wiki und Stunden; Stärken sind Struktur, Gantt und Zeiterfassung, Jira ist stärker bei agiler Tiefe und Apps.
- Kernfunktionen sind kostenlos; Programme, Portfolios und Ressourcen brauchen Enterprise Premium (Stand 16.12.2026).
- Updates kommen monatlich, ohne LTS: Bilder und Menüs können von der eigenen Instanz abweichen.

Die Übung zeigt im Rundgang durch das fertige Referenzprogramm „Plattform DEMO“, wohin der Tag führt.
