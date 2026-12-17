# Kursüberblick: OpenProject für Projektleitung und PMO

PMO = Project Management Office: die Stelle, die alle Projekte einer Organisation zentral steuert und auswertet.

## Die Entwicklung von OpenProject

- 2006 Redmine (Open-Source-Projektwerkzeug im Browser), 2012 Abspaltung als OpenProject, Hersteller OpenProject GmbH in Berlin.
- Open Source (Lizenz GPL v3: Code frei nutzbar und änderbar), auf eigenem Server oder in der Cloud des Herstellers.
- Laut Hersteller mehr als 2.500 Unternehmenskunden (Stand 23.11.2026).
- Öffentliche Verwaltung setzt auf souveräne Werkzeuge (Software, die auf eigenen Servern läuft und nicht von einem einzelnen Anbieter abhängt): das ITZBund (IT-Dienstleister des Bundes, Bonn) vergibt OpenProject als Jira-Ersatz (Vertrag 06.11.2026).
- Aktuelle Version 18.0 vom 02.12.2026 (Patch 18.0.2 vom 09.12.2026), neue Versionen etwa alle vier Wochen; Menüs können sich deshalb von den Bildern unterscheiden.

Details mit Quellen: [Lab 1.1](../m01-projects/l01-overview/l01-overview-thx.md)

## Was ist OpenProject?

- Webbasiertes Projektmanagement: Arbeitspakete, Gantt, Boards, Wiki, Zeit und Kosten in einem Werkzeug.
- **Arbeitspaket:** jede planbare Einheit, z. B. Aufgabe, Phase, Meilenstein (in Jira: Issue).
- **Projekt mit Unterprojekten:** bildet Programm → Projekt → Teilprojekt ab.
- **Community** kostenlos, **Enterprise** mit Zusatzfunktionen gegen Lizenz (z. B. Programme, Teamplaner); alle Übungen laufen ohne Enterprise.
- **On-prem** (auf dem eigenen Server) oder in der **Cloud** des Herstellers.

## Was ist was in OpenProject

| Begriff | Bedeutung | Beispiel Nordwind | In Jira |
| --- | --- | --- | --- |
| **Instanz** | eine OpenProject-Installation unter einer Adresse | Schulungsinstanz des Kurses | Jira-Site |
| **Projekt, Teilprojekt** | Rahmen für Arbeit, Mitglieder und Funktionen · Projekt in einem Projekt | „Infrastruktur“ in „Plattform AB“ | Projekt · keine Unterprojekte |
| **Programm** | Bündel von Projekten (als eigene Funktion: Enterprise Premium) | „Plattform 2027“, im Kurs oberstes Projekt | ähnlich Plans (ab Premium) |
| **Mitglied, Rolle** | Person im Projekt · was sie dort darf | Tom Krause als Leser im Portal | Projektrollen |
| **Modul** | Funktion, die je Projekt an- oder abgeschaltet wird | Gantt, Boards, Wiki, Zeit und Kosten | Funktionen je Projekt |
| **Arbeitspaket** | jede Arbeitseinheit | „Server-Hardware bestellen“ | Issue (Vorgang) |
| **Typ** | Art des Arbeitspakets: Aufgabe, Phase, Meilenstein … | „Sicherheitsabnahme“ = Aufgabe | Issue-Typ |
| **Status, Workflow** | Bearbeitungsstand · erlaubte Wechsel je Typ und Rolle | Neu → In Bearbeitung | Status, Workflow |
| **Eltern-, Kind-Arbeitspaket** | Sammelpaket mit Unteraufgaben, summiert den Aufwand | „Aufbau Rechenzentrum“ mit 4 Aufgaben | Epic mit Stories |
| **Meilenstein** | Stichtag ohne Dauer, im Gantt als Raute | „Go-Live Infrastruktur“ 12.02.2027 | kein eigener Typ |
| **Gantt-Diagramm** | Balkenplan: Arbeitspakete auf der Zeitachse | „Zeitplan Infrastruktur“ | Timeline, Plans |
| **Board** | Karten in Spalten, Ziehen ändert ein Feld | „Stand-up Infrastruktur“ | Board |
| **Wiki** | Textseiten im Projekt mit Live-Listen | „Anforderungen Portal“ | Confluence |
| **Zeitbuchung** | Stunden mit Datum an einem Arbeitspaket | 3,5 h auf „Racks und Netzwerk installieren“ | Log work, Tempo |
| **Community, Enterprise** | kostenlose Ausgabe · Zusatzfunktionen per Lizenz | Teamplaner nur Enterprise | Free · Standard, Premium |
| **Vorgänger, Nachfolger** | B beginnt erst nach dem Ende von A | „Server-Hardware bestellen“ → „Racks und Netzwerk“ | blocks, is blocked by |
| **Automatische Planung** | Termin folgt dem Vorgänger | Go-Live verschiebt sich mit | Plans (ab Premium) |
| **Auslastung** | geplante Stunden je Person im Zeitraum | Lena Berger: 116 h im Januar und Februar | Kapazität in Plans |
| **Aktions-Board** | Ziehen einer Karte ändert Status, Person oder Projekt | Karte nach „In Bearbeitung“ | Spalte = Status |
| **Wiki-Verweis `###12`** | Link mit Live-Status des Arbeitspakets 12 | Anforderung zeigt den Status von #12 | Jira-Makro in Confluence |
| **Aktivität** | Art der Arbeit bei einer Zeitbuchung, nicht der Reiter „Aktivität“ | Entwicklung, Test | Tempo-Attribute (ähnlich) |
| **Bericht „Zeit und Kosten“** | Buchungen gruppiert auswerten | 7 h, davon Infrastruktur 5,5 h | Tempo-Berichte |
| **Projektvorlage** | Projekt als Kopiervorlage | „Infrastruktur Standort B“ | Projektvorlage |
| **API** | Schnittstelle: Programme lesen und schreiben statt Klicks | Arbeitspaket per curl anlegen | REST API |
| **Webhook** | meldet Änderungen von sich aus an andere Systeme | Chat-Nachricht bei „Erledigt“ | Webhook |

Alle Begriffe mit Lab: [Glossar](glossary.md)

## Warum OpenProject?

| Frage | Excel + Jira + Confluence + Stundenzettel | OpenProject |
| --- | --- | --- |
| Wo steht der Plan? | Excel oder Microsoft Project | Gantt-Diagramm (Balkenplan) im Projekt |
| Wo stehen die Aufgaben? | Jira | Arbeitspakete im selben Projekt |
| Wo steht die Doku? | Confluence | Wiki mit Live-Verweisen auf Arbeitspakete |
| Wo stehen die Stunden? | Stundenzettel, Tempo (Zeiterfassungs-App für Jira) | Zeiterfassung am Arbeitspaket |
| Wer führt alles zusammen? | jemand am Monatsende, von Hand | der Bericht über das Programm |

> **Leitmotiv:** Erst die Struktur, dann der Plan, dann die Zahlen.

## Ziel und Ergebnis

- Eigenes Programm „Plattform <Kürzel>“ mit Teilprojekten „Infrastruktur“ und „Self-Service-Portal“.
- Arbeitspakete mit Aufwand, Team, verketteten Terminen und Meilensteinen.
- Board, Wiki-Seite mit Anforderungen, gebuchte Stunden.
- Bericht „Stunden je Teilprojekt und Aktivität“ und ein neues Teilprojekt aus einer Vorlage.

## Tagesablauf

| Zeit | Block | Stand danach |
| --- | --- | --- |
| 09:00–10:30 | Auftakt, Modul 1 Überblick und Struktur | Programm mit Teilprojekten |
| 10:30–10:45 | Pause | |
| 10:45–12:15 | Modul 2 Arbeitspakete und Rollen, Modul 3 Gantt | Aufgabenliste, Team, Zeitplan |
| 12:15–13:15 | Mittag | |
| 13:15–14:45 | Modul 3 Abhängigkeiten und Ressourcen, Modul 4 Boards und Wiki | Terminkette, Boards, Wiki |
| 14:45–15:00 | Pause | |
| 15:00–16:30 | Modul 5 Zeit, Bericht, Vorlage, Modul 6 API (Programmierschnittstelle) und GitLab, Abschluss | Auswertung, Vorlage |

## Arbeitsweise

- Jedes Lab: Leitfragen, kurze Demo, dieselben Schritte im eigenen Programm, kurzer Check.
- Jede Übung führt Klick für Klick, mit Bild aus der OpenProject-Dokumentation (englische Oberfläche; englische Beschriftungen stehen in Klammern).
- Jede Übung hat eine Lösungsseite mit den erwarteten Werten im selben Ordner.
- Wer zurückfällt, bekommt den Stand per [Skript](../project/stand/README.md) nachgezogen.

## Voraussetzungen

- Browser und eigener Zugang zur OpenProject-Instanz.
- Recht, Projekte anzulegen (globale Rolle, vergibt die Administration der Instanz).
- Erfahrung mit Projektplanung; OpenProject-Kenntnisse nicht nötig.
