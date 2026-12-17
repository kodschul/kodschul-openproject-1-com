# Lab 3.1 – Lösung: Zeitplan Infrastruktur

## Aufgabe 1: Gantt-Diagramm im Teilprojekt „Infrastruktur“ öffnen

- Links: die Arbeitspakete aus Lab 2.1, Phase „Aufbau Rechenzentrum“ mit den vier Aufgaben darunter.
- Rechts: Zeitachse noch leer, weil kein Arbeitspaket Termine hat.

## Aufgabe 2: Termine für I1 bis I4 setzen

| Nr. | Arbeitspaket | Start | Ende | Dauer | Zugewiesen |
| --- | --- | --- | --- | --- | --- |
| I1 | Server-Hardware bestellen | 11.01.2027 | 13.01.2027 | 3 Tage | Lena Berger |
| I2 | Racks und Netzwerk installieren | 14.01.2027 | 27.01.2027 | 10 Tage | Lena Berger |
| I3 | Virtualisierung einrichten | 28.01.2027 | 08.02.2027 | 8 Tage | Lena Berger |
| I4 | Sicherheitsabnahme | 09.02.2027 | 11.02.2027 | 3 Tage | Tom Krause |

- Die Dauer zählt nur Arbeitstage: I2 läuft über zwei Wochenenden und hat deshalb 10 statt 14 Tage.
- Jede Aufgabe beginnt am Arbeitstag nach dem Ende der vorigen.
- Diese lückenlose Folge ist die Grundlage für die Terminkette in Lab 3.2.

## Aufgabe 3: Meilenstein „Go-Live Infrastruktur“ anlegen

- Typ: Meilenstein.
- Datum: Freitag, 12.02.2027, Arbeitstag nach dem Ende der Sicherheitsabnahme.
- Keine Eltern-Phase: Der Go-Live ist das Ergebnis des Teilprojekts, keine Arbeit innerhalb der Phase.
- Darum verlängert er die Phase nicht.

## Aufgabe 4: Zoom auf Wochen stellen

Fertiger Zeitplan in Wochen (KW = Kalenderwoche 2027):

```text
                                   KW 2   KW 3   KW 4   KW 5   KW 6
Aufbau Rechenzentrum (Phase)       [=================================]      11.01.–11.02.
  I1 Server-Hardware bestellen     ===                                       11.01.–13.01.
  I2 Racks und Netzwerk                ==============                        14.01.–27.01.
  I3 Virtualisierung einrichten                      ===========             28.01.–08.02.
  I4 Sicherheitsabnahme                                         ====         09.02.–11.02.
Go-Live Infrastruktur                                               ◆        12.02.
```

- Die Phase übernimmt ihre Termine automatisch aus den Kindern: 11.01. bis 11.02.2027.
- Ein eigenes Datum für die Phase ist nicht nötig.
- Die Raute steht direkt hinter dem letzten Balken.

![Gantt-Diagramm mit Zoom-Schaltflächen, Balken und Rauten (Beispiel aus der Dokumentation, nicht das Nordwind-Programm)](https://www.openproject.org/docs/user-guide/gantt-chart/openproject-user-guide-gantt-charts-zoom-8ce2ddb8.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/gantt-chart/), abgerufen am 16.12.2026 · englische Oberfläche, älterer Oberflächenstand (2024)._

## Aufgabe 5: Ansicht „Zeitplan Infrastruktur“ speichern

- Die Ansicht steht im linken Menü des Gantt-Moduls unter den privaten Ansichten.
- Sie speichert Filter, Spalten und Zoom.
- Für das ganze Projekt sichtbar: beim Speichern den Haken „Öffentlich“ (Public) setzen.

## Aufgabe 6: Termine im „Self-Service-Portal“ eintragen

| Nr. | Arbeitspaket | Start | Ende | Dauer | Zugewiesen |
| --- | --- | --- | --- | --- | --- |
| P1 | Anforderungen aufnehmen | 18.01.2027 | 22.01.2027 | 5 Tage | Aylin Demir |
| P2 | Prototyp bauen | 25.01.2027 | 05.02.2027 | 10 Tage | Lena Berger |
| P3 | Anmeldung über zentrales Konto anbinden | 08.02.2027 | 12.02.2027 | 5 Tage | Aylin Demir |
| P4 | Go-Live Portal (Meilenstein) | 05.03.2027 | – | – | – |

- Die Phase „Portal umsetzen“ übernimmt 18.01. bis 12.02.2027 aus ihren Kindern.
- Der Go-Live Portal liegt drei Wochen nach dem Ende von P3 (Puffer im Szenario).
- Er hängt nicht an einer Kette und verschiebt sich nicht von selbst.
- P2 läuft vom 25.01. bis 05.02.2027 parallel zu I2 und I3 von Lena Berger; diesen Konflikt deckt Lab 3.3 auf.

Der Skriptstand `--nach 3.1` enthält beide Zeitpläne und beide Meilensteine ([stand/README.md](../../project/stand/README.md)).

## Häufige Abweichungen

| Abweichung | Ursache | Korrektur |
| --- | --- | --- |
| I2 hat 14 Tage statt 10 | „Nur Arbeitstage“ ausgeschaltet | Datum öffnen, Schalter einschalten, Termine neu setzen |
| Phase reicht bis zum 12.02. | Meilenstein als Kind der Phase angelegt | im Meilenstein das Eltern-Arbeitspaket entfernen |
| Raute fehlt, stattdessen ein kurzer Balken | Typ Aufgabe statt Meilenstein | Typ auf Meilenstein ändern |
| Ansicht zeigt beim Öffnen wieder Tage | Zoom nach dem Speichern geändert und nicht gesichert | Zoom setzen, Speichern-Symbol klicken |
| „Go-Live Portal“ fehlt in Lab 3.3 | Aufgabe 6 ausgelassen | Aufgabe 6 nachholen oder Stand `--nach 3.1` per Skript |
