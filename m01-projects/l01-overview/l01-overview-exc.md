# Lab 1.1 – Übung: Rundgang durch das Referenzprogramm

**Ändert die Nordwind-Projektbasis?** Nein — Trainer-Demo; das eigene Programm entsteht in Lab 1.3.

## Ausgangslage

- Auf der OpenProject-Instanz liegt das fertige Referenzprogramm „Plattform DEMO“: das Programm „Plattform 2027“ des fiktiven IT-Dienstleisters (IT = Informationstechnik) Nordwind im Stand am Ende des Tages, angelegt per Skript (siehe [Szenario](../../project/szenario-plattform-2027.md)).
- Der Rundgang wird vorgeführt. Nach Lab 1.2 (Anmelden) lässt er sich mit denselben Schritten im eigenen Browser wiederholen; Begriffe wie Arbeitspaket, Phase und Meilenstein erklären die Labs 2.1 und 3.1 im Detail.
- Die Bilder stammen aus der OpenProject-Dokumentation und zeigen Beispieldaten in englischer Oberfläche, nicht das Nordwind-Programm.

## Aufgaben

### Aufgabe 1: „Plattform DEMO“ in der Projektliste aufklappen

1. Klicke oben links auf die **Projektauswahl**.
2. Klicke auf **Alle Projekte**.
3. Klappe „Plattform DEMO“ auf.

![Projektauswahl mit Eintrag für alle Projekte](https://www.openproject.org/docs/getting-started/projects/openproject_getting_started_all_projects_menu-7f17582f.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/projects/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Unter dem Programm hängen die Teilprojekte „Infrastruktur“ und „Self-Service-Portal“.

### Aufgabe 2: Arbeitspakete von „Infrastruktur“ ansehen

1. Öffne das Teilprojekt „Infrastruktur“.
2. Klicke im Projektmenü links auf **Arbeitspakete** (Work packages).

Ergebnis: Die Phase „Aufbau Rechenzentrum“ enthält vier Aufgaben; jede Zeile zeigt Typ, Titel, Zugewiesen und Termine.

### Aufgabe 3: Gantt-Diagramm von „Infrastruktur“ ansehen

1. Klicke im Projektmenü von „Infrastruktur“ auf **Gantt-Diagramme** (Gantt charts).

![Gantt-Diagramm mit Balken, Meilensteinen und Abhängigkeiten über mehrere Projekte](https://www.openproject.org/docs/user-guide/gantt-chart/OpenProject-overarching-project-planning-5f83c833.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/gantt-chart/), abgerufen am 16.12.2026 · englische Oberfläche, ältere Version._

Ergebnis: ein Balken je Aufgabe, die Phase als Sammelbalken darüber, der Meilenstein „Go-Live Infrastruktur“ als Raute.

Hinweis: Pfeile zwischen den Aufgaben zeigen Vorgänger und Nachfolger.

### Aufgabe 4: Arbeitspaket „Racks und Netzwerk installieren“ öffnen

1. Öffne in „Infrastruktur“ die **Arbeitspakete**.
2. Klicke auf die Zeile „Racks und Netzwerk installieren“.

![Arbeitspaketliste mit geöffneter Detailansicht rechts](https://www.openproject.org/docs/user-guide/work-packages/work-package-views/openproject-user-guide-work-packages-split-screen-view-22df10af.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-views/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Rechts öffnet sich die Detailansicht mit Aufwand 40 h, Zugewiesen Lena Berger und gebuchter Zeit 3,5 h.

Hinweis: Diese geteilte Ansicht zeigt die Liste links und die Details rechts.

### Aufgabe 5: Stundenauswertung des Programms ansehen

1. Öffne das Programm „Plattform DEMO“.
2. Klicke im Projektmenü auf **Zeit und Kosten** (Time and costs).

![Modul Zeit und Kosten mit Bericht der gebuchten Stunden](https://www.openproject.org/docs/user-guide/time-and-costs/reporting/openproject_userguide_timeandcosts_module-83c6689e.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/reporting/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Ein Bericht zeigt die Stunden beider Teilprojekte, zusammen 7 h (Infrastruktur 5,5 h, Portal 1,5 h).

Hinweis: Fehlen die Stunden der Teilprojekte, schließt der Filter „Projekt“ die Unterprojekte noch nicht ein (Lab 5.2).

## Checkpoint

- Die Hierarchie Programm → Teilprojekt → Phase → Aufgabe ist an „Plattform DEMO“ gesehen.
- Gantt, Arbeitspaket und Stundenbericht zeigen dieselben Arbeitspakete in drei Ansichten.

## Abschlusskriterien

- Der Weg vom Programm bis zur Stundenauswertung ist bekannt: Projektliste → Arbeitspakete → Gantt → Arbeitspaket → Zeit und Kosten.

## Fallback

- „Plattform DEMO“ fehlt auf der Instanz: Das Programm lässt sich mit dem Skript neu anlegen, `python3 stand.py --url <Adresse> --token <API-Token> --kuerzel DEMO --nach 9` (API-Token = persönlicher Zugangsschlüssel für Skripte über die API, die Programmierschnittstelle; Rechte zum Anlegen von Projekten nötig). Anleitung: [stand/README.md](../../project/stand/README.md).
- Boards, Wiki-Seite, gespeicherter Bericht und Vorlage legt das Skript nicht an; sie entstehen in den Übungen der Module 4 und 5.
