# Glossar

| Begriff | Bedeutung | Lab |
| --- | --- | --- |
| Abstand (Lag) | Puffer zwischen Vorgänger und Nachfolger in Arbeitstagen, Standard 0 | 3.2 |
| Administration | Personen mit vollen Rechten auf der ganzen Instanz; legen Typen, Status, Rollen, Arbeitstage fest | 2.2 |
| Aktions-Board | Board, bei dem das Verschieben einer Karte ein Feld im Arbeitspaket ändert (Status, Person, Version …) | 4.1 |
| Aktivität | Leistungsart einer Zeitbuchung, z. B. Umsetzung, Beratung, Projektleitung | 5.1 |
| Ansicht (gespeichert) | Filter, Spalten, Gruppierung und Darstellung unter einem Namen, wie ein gespeicherter Jira-Filter | 2.1 |
| API | Application Programming Interface: Schnittstelle, über die Programme lesen und schreiben | 6.1 |
| API-Token | persönlicher Schlüssel für den Zugriff über die API, z. B. für das Skript `stand.py` | 6.1 |
| Arbeitspaket | jede planbare Einheit: Aufgabe, Phase, Meilenstein (in Jira: Issue) | 2.1 |
| Arbeitstag / arbeitsfreier Tag | zählt für die Dauer / an ihm beginnt und endet nichts (Wochenende, Feiertag) | 3.1 |
| Aufwand (Work) | geschätzte Stunden eines Arbeitspakets; Grundlage für Summen und Auslastung | 2.1 |
| Auslastung / Kapazität | geplante Stunden einer Person / Stunden, die sie tatsächlich zur Verfügung hat | 3.3 |
| Automatische Terminplanung | Start ergibt sich aus dem Ende des Vorgängers oder aus den Kindern | 3.2 |
| Basis-Board | Board mit frei benannten Listen, Verschieben ändert nichts am Arbeitspaket | 4.1 |
| Baseline-Vergleich | heutiger Plan neben dem Plan eines Stichtags (beliebiger Stichtag: Enterprise Basic) | 3.2 |
| Benachrichtigung | Hinweis im Posteingang oben rechts auf Änderungen an eigenen Arbeitspaketen | 1.2 |
| Bericht | Auswertung von Zeit und Kosten mit Filtern und Gruppierung | 5.2 |
| Beziehung | Verbindung zweier Arbeitspakete, z. B. Vorgänger/Nachfolger, Blockiert, Verwandt mit | 3.2 |
| Board | Spaltenansicht mit Karten, wie ein Kanban-Board (Karten wandern von links nach rechts) | 4.1 |
| Cloud | Betrieb beim Hersteller, Zugriff nur über den Browser | 1.1 |
| Community | kostenlose Open-Source-Ausgabe von OpenProject | 1.1 |
| Confluence | Wiki-Software von Atlassian, getrennt von Jira lizenziert | 1.1 |
| CSV | Tabelle als Textdatei, z. B. aus Excel gespeichert | 1.1 |
| Docker | verpackt Software samt allem, was sie braucht, als Image, das auf jedem Server gleich startet | 1.1 |
| Eltern-Arbeitspaket | Sammelpaket, z. B. Phase, mit Kind-Arbeitspaketen darunter | 2.1 |
| Enterprise | kostenpflichtige Ausgabe mit Zusatzfunktionen (Basic, Professional, Premium, Corporate) | 1.1 |
| Epic | großes Vorhaben, das mehrere Aufgaben bündelt (Typ in Jira und OpenProject) | 2.1 |
| Fork | Abspaltung: der Code eines Projekts wird eigenständig weiterentwickelt | 1.1 |
| Gantt-Diagramm | Balkenplan: Liste links, Zeitachse rechts | 3.1 |
| GitLab | Plattform für Code, automatische Prüfungen und Auslieferung | 6.1 |
| Globale Rolle | Rechte außerhalb einzelner Projekte, z. B. Projekte anlegen | 2.2 |
| GPL v3 | GNU General Public License: Open-Source-Lizenz, Code frei nutzbar und änderbar | 1.1 |
| Instanz | eine installierte OpenProject-Umgebung mit eigener Adresse | 1.2 |
| Jira | Aufgaben- und Ticket-Software von Atlassian (Sydney, Australien) | 1.1 |
| Jira Migrator | eingebauter Import aus Jira Server und Data Center, Beta | 6.1 |
| JQL | Jira Query Language: Abfragesprache von Jira; OpenProject nutzt stattdessen Filter | 2.1 |
| Kennung (Identifier) | eindeutiger Kurzname eines Projekts in der Adresse, z. B. `infra-ab` | 1.3 |
| Kind-Arbeitspaket | Arbeitspaket unter einem Eltern-Arbeitspaket | 2.1 |
| LTS | Long Term Support: jahrelang gepflegte Version; gibt es bei OpenProject nicht | 1.1 |
| Makro | Baustein im Editor, der Inhalte live einfügt, z. B. eine Arbeitspaket-Tabelle | 4.2 |
| Manuelle Terminplanung | Termine frei wählbar, Beziehungen verschieben nichts; Standard für neue Arbeitspakete | 3.2 |
| Meilenstein | Arbeitspaket mit einem einzigen Datum, im Gantt als Raute | 3.1 |
| Meine Seite | persönliche Startseite mit Widgets | 1.2 |
| Meine Zeiterfassung | eigene Buchungen der Woche als Kalender und Liste | 5.1 |
| Merge Request | Code-Änderung zur Prüfung in GitLab | 6.1 |
| Mitglied | Person mit einer Rolle in einem Projekt; gilt je Projekt | 2.2 |
| Modul | Funktionsbereich eines Projekts, z. B. Gantt, Boards, Wiki, Zeit und Kosten | 1.3 |
| MS Project | Microsoft Project, Planungsprogramm am Desktop | 1.1 |
| On-prem | on premises: auf dem eigenen Server betrieben, die eigene IT ist zuständig | 1.1 |
| Open Source | Quellcode frei einsehbar und weiterentwickelbar | 1.1 |
| Phase | Eltern-Arbeitspaket, das Aufgaben eines Abschnitts bündelt; Typ „Sammelvorgang“ (älter: „Phase“) | 2.1 |
| Pipeline | automatische Prüf- und Bauschritte für Code | 6.1 |
| PMO | Project Management Office: zentrale Projektsteuerung | 1.1 |
| Portfolio | Überblick über mehrere Programme für die Leitung (Enterprise Premium) | 1.3 |
| Posteingang | Sammelstelle für Benachrichtigungen oben rechts | 1.2 |
| Programm | Klammer über zusammengehörige Projekte; ohne Premium ein oberstes Projekt | 1.3 |
| Projektattribut | zusätzliches Feld am Projekt, z. B. Auftraggeber, Kostenstelle | 1.3 |
| Projektrolle | Bündel von Rechten in einem Projekt, z. B. Projektadmin, Mitglied, Leser | 2.2 |
| Projektvorlage | Projekt, aus dem neue Projekte mit gleicher Struktur entstehen | 5.3 |
| Redmine | Open-Source-Projektwerkzeug von 2006, aus dessen Familie OpenProject stammt | 1.1 |
| Ressourcenmanagement | verfügbare gegen geplante Stunden je Person (Enterprise Premium, seit 18.0) | 3.3 |
| Sprint | fester Zeitabschnitt, in dem ein agiles Team vereinbarte Arbeit erledigt | 4.1 |
| SSO | Single Sign-on: Anmeldung mit dem Firmenkonto | 1.1 |
| Status | Bearbeitungsstand eines Arbeitspakets, z. B. Neu, In Bearbeitung, Erledigt | 2.1 |
| Stoppuhr | misst die Zeit an einem Arbeitspaket und bucht sie danach | 5.1 |
| Teamplaner | Wochenplan je Person mit Aufgaben zum Umplanen (Enterprise Basic) | 3.3 |
| Teilprojekt | Unterprojekt mit eigenem Team, eigenen Rechten und eigenen Zahlen | 1.3 |
| Typ | Art eines Arbeitspakets (Aufgabe, Phase, Meilenstein …), festgelegt von der Administration | 2.1 |
| Unterprojekt | Projekt, das unter einem anderen Projekt hängt | 1.3 |
| Vorgänger / Nachfolger | Beziehung: Nachfolger beginnt nach dem Ende des Vorgängers | 3.2 |
| Webhook | OpenProject meldet Änderungen von sich aus an ein anderes System | 6.1 |
| Widget | Baustein auf einer Seite, z. B. Liste der eigenen Aufgaben | 1.2 |
| Wiki | Textseiten im Projekt, mit Live-Verweisen auf Arbeitspakete | 4.2 |
| Zugewiesen / Verantwortlich | wer arbeitet daran / wer steht dafür gerade | 2.1 |
