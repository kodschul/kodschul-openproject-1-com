# Lab 4.1 – Lösung: Zwei Boards, zwei Wirkungen

Fertiger Stand: Programm „Plattform <Kürzel>“ mit zwei Boards, „Server-Hardware bestellen“ im Status „In Bearbeitung“. Die Bilder stammen aus der OpenProject-Dokumentation und zeigen andere Beispielprojekte in englischer Oberfläche; Aufbau und Verhalten entsprechen dem fertigen Stand.

## Aufgabe 1: Unterprojekt-Board „Programmsicht“ im Programm anlegen

| Feld | Wert |
| --- | --- |
| Projekt | Plattform <Kürzel> (Programm) |
| Titel | Programmsicht |
| Board-Typ | Unterprojekt (Subproject), ein Aktions-Board |

Das Board gehört ins Programm, weil nur dort beide Teilprojekte darunterliegen.

## Aufgabe 2: Spalten „Infrastruktur“ und „Self-Service-Portal“ ergänzen

| Spalte | Karten (die Arbeitspakete des Teilprojekts) |
| --- | --- |
| Infrastruktur | Aufbau Rechenzentrum, Server-Hardware bestellen, Racks und Netzwerk installieren, Virtualisierung einrichten, Sicherheitsabnahme, Go-Live Infrastruktur |
| Self-Service-Portal | Portal umsetzen, Anforderungen aufnehmen, Prototyp bauen, Anmeldung über zentrales Konto anbinden, Go-Live Portal |

- Die Programmleitung sieht so beide Teilprojekte nebeneinander.
- Zwischen den Spalten wird nichts gezogen: Das würde das Arbeitspaket in das andere Teilprojekt umhängen.

![Fertiges Unterprojekt-Board: eine Spalte je Teilprojekt mit den Karten der Arbeitspakete](https://www.openproject.org/docs/user-guide/agile-boards/create-subproject-board-53888d31.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/agile-boards/), abgerufen am 16.12.2026 · englische Oberfläche._

## Aufgabe 3: Status-Board „Stand-up Infrastruktur“ im Teilprojekt anlegen

| Feld | Wert |
| --- | --- |
| Projekt | Infrastruktur |
| Titel | Stand-up Infrastruktur |
| Board-Typ | Kanban (Status), ein Aktions-Board |
| Spalten | Neu (von OpenProject angelegt), In Bearbeitung (über „+ Liste“ ergänzt) |

- Vor dem Verschieben stehen alle Aufgaben, Phase und Meilenstein in der Spalte „Neu“.
- Das Board liegt im Teilprojekt, weil das Stand-up dem Team „Infrastruktur“ gehört.

## Aufgabe 4: Karte „Server-Hardware bestellen“ nach „In Bearbeitung“ ziehen

| Spalte „Neu“ | Spalte „In Bearbeitung“ |
| --- | --- |
| Aufbau Rechenzentrum, Racks und Netzwerk installieren, Virtualisierung einrichten, Sicherheitsabnahme, Go-Live Infrastruktur | Server-Hardware bestellen |

![Status-Board mit Karten in mehreren Status-Spalten](https://www.openproject.org/docs/user-guide/agile-boards/openproject_userguide_boards_kanban-5c74ecc4.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/agile-boards/), abgerufen am 16.12.2026 · englische Oberfläche._

## Aufgabe 5: Status und Verlauf im Arbeitspaket prüfen

| Wo | Was steht dort |
| --- | --- |
| Feld Status | In Bearbeitung |
| Reiter „Aktivität“ | Eintrag mit eigenem Namen, Zeitpunkt und „Status geändert von Neu zu In Bearbeitung“ (Wortlaut je nach Version) |
| Liste und Gantt des Teilprojekts | derselbe neue Status, weil Board, Liste und Gantt dieselben Arbeitspakete zeigen |

Ein Aktions-Board ändert also das Arbeitspaket selbst, nicht nur die Anzeige.

## Häufige Abweichungen

| Abweichung | Ursache | Korrektur |
| --- | --- | --- |
| Board „Programmsicht“ liegt im Teilprojekt | beim Anlegen im falschen Projekt gestanden | Board löschen (`⋯ oben rechts im Board → Löschen`, prüfen), im Programm neu anlegen; Arbeitspakete bleiben erhalten |
| Spalte „In Bearbeitung“ fehlt im Board | Status-Board legt nur „Neu“ selbst an | `+ Liste (Add list) → In Bearbeitung` |
| Arbeitspaket steht im Teilprojekt „Self-Service-Portal“ | Karte im Board „Programmsicht“ in die andere Spalte gezogen | Karte zurück in die Spalte „Infrastruktur“ ziehen |
| Status bleibt „Neu“ | Board als Basis-Board (Basic) angelegt | neues Board mit Typ „Kanban“ anlegen |
| Karte springt zurück | Workflow erlaubt den Wechsel für die eigene Rolle nicht | Status im Arbeitspaket prüfen, Administration fragen |
| „+ Board“ fehlt | Rolle ohne Recht „Boards verwalten“, z. B. Leser | Rolle im Projekt prüfen lassen (Lab 2.2) |
