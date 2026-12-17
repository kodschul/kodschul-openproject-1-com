# Szenario: Programm „Plattform 2027“ bei Nordwind

Nordwind ist ein fiktiver IT-Dienstleister. Das Programm „Plattform 2027“ bündelt zwei Teilprojekte: ein neues Rechenzentrum und ein Self-Service-Portal für Kundinnen und Kunden. Alle Namen, Personen und Zahlen sind erfunden.

Jede Person legt das Programm unter eigenem Kürzel an, z. B. „Plattform AB“, damit sich auf der gemeinsamen Instanz nichts überschneidet.

## Programmstruktur

```text
Plattform <Kürzel>                    Programm (oberstes Projekt)        Lab 1.3
├── Infrastruktur                     Teilprojekt                        Lab 1.3
│   ├── Aufbau Rechenzentrum          Phase mit 4 Aufgaben               Lab 2.1
│   └── Go-Live Infrastruktur         Meilenstein                        Lab 3.1
└── Self-Service-Portal               Teilprojekt                        Lab 1.3
    ├── Portal umsetzen               Phase mit 3 Aufgaben               Lab 2.1
    └── Go-Live Portal                Meilenstein                        Lab 3.1
```

Module in allen drei Projekten: Arbeitspakete, Gantt-Diagramme, Boards, Wiki, Zeit und Kosten.

## Personen

| Person | Rolle im Programm |
| --- | --- |
| Lena Berger | Systemtechnik, arbeitet in beiden Teilprojekten |
| Tom Krause | Sicherheit und Entwicklung |
| Aylin Demir | Fachkonzept, Anbindung an zentrale Konten |

Die drei Personen sind fiktive Konten auf der Schulungsinstanz. Dazu kommt die Person am Nachbarplatz (Lab 2.2).

## Aufgabenliste Teilprojekt „Infrastruktur“

Eine Phase mit Kind-Arbeitspaketen übernimmt Start und Ende automatisch von ihren Aufgaben (hier 11.01.–11.02.2027).

Aufwand gesamt: 88 h. Nummern (I0 …) sind Zeilennummern dieser Liste; OpenProject vergibt eigene Nummern.

| Nr. | Typ | Titel | Eltern | Aufwand (ab Lab 2.1) | Start (ab Lab 3.1) | Ende (ab Lab 3.1) | Zugewiesen (ab Lab 2.2) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| I0 | Sammelvorgang | Aufbau Rechenzentrum | – | – | aus den Aufgaben | aus den Aufgaben | – |
| I1 | Aufgabe | Server-Hardware bestellen | I0 | 4 h | 11.01.2027 | 13.01.2027 | Lena Berger |
| I2 | Aufgabe | Racks und Netzwerk installieren | I0 | 40 h | 14.01.2027 | 27.01.2027 | Lena Berger |
| I3 | Aufgabe | Virtualisierung einrichten | I0 | 32 h | 28.01.2027 | 08.02.2027 | Lena Berger |
| I4 | Aufgabe | Sicherheitsabnahme | I0 | 12 h | 09.02.2027 | 11.02.2027 | Tom Krause |
| I5 | Meilenstein | Go-Live Infrastruktur | – | – | 12.02.2027 | 12.02.2027 | – |

## Aufgabenliste Teilprojekt „Self-Service-Portal“

Die Phase übernimmt Start und Ende von ihren Aufgaben (hier 18.01.–12.02.2027).

Aufwand gesamt: 80 h.

| Nr. | Typ | Titel | Eltern | Aufwand (ab Lab 2.1) | Start (ab Lab 3.1) | Ende (ab Lab 3.1) | Zugewiesen (ab Lab 2.2) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | Sammelvorgang | Portal umsetzen | – | – | aus den Aufgaben | aus den Aufgaben | – |
| P1 | Aufgabe | Anforderungen aufnehmen | P0 | 16 h | 18.01.2027 | 22.01.2027 | Aylin Demir |
| P2 | Aufgabe | Prototyp bauen | P0 | 40 h | 25.01.2027 | 05.02.2027 | Lena Berger |
| P3 | Aufgabe | Anmeldung über zentrales Konto anbinden | P0 | 24 h | 08.02.2027 | 12.02.2027 | Aylin Demir |
| P4 | Meilenstein | Go-Live Portal | – | – | 05.03.2027 | 05.03.2027 | – |

## Was im Lauf des Tages passiert

| Lab | Ereignis im Szenario |
| --- | --- |
| 1.3 | Programm „Plattform <Kürzel>“ mit den Teilprojekten „Infrastruktur“ und „Self-Service-Portal“, Module aktiviert. |
| 2.1 | Phasen und Aufgaben mit Aufwand: Infrastruktur 88 h, Portal 80 h, zusammen 168 h; Ansicht „Offene Aufgaben nach Phase“. |
| 2.2 | Lena Berger, Tom Krause, Aylin Demir werden Mitglied in beiden Teilprojekten; Zuweisung nach Liste (Lena 116 h, Aylin 40 h, Tom 12 h). |
| 3.1 | Termine aller Aufgaben, Meilensteine „Go-Live Infrastruktur“ (12.02.2027) und „Go-Live Portal“ (05.03.2027); Ansicht „Zeitplan Infrastruktur“. |
| 3.2 | I1 → I2 → I3 → I4 → I5 werden als Vorgänger/Nachfolger verkettet. Die Hardware kommt eine Woche später: I1 wird um 5 Arbeitstage verlängert, der Go-Live rutscht vom 12.02. auf den 19.02.2027 (ohne Feiertage gerechnet). |
| 3.3 | Lena Berger ist im selben Zeitraum mit I2, I3 und P2 doppelt verplant. P2 „Prototyp bauen“ geht an Tom Krause (danach Lena 76 h, Tom 52 h). |
| 4.1 | Board „Programmsicht“ (Unterprojekte) im Programm und Status-Board „Stand-up Infrastruktur“; „Server-Hardware bestellen“ wechselt auf „In Bearbeitung“. |
| 4.2 | Wiki-Seite „Anforderungen Portal“ mit drei Anforderungen, jede verweist auf ihr Arbeitspaket. |
| 5.1 | Drei Buchungen: I2 3,5 h „Racks aufgebaut“, I3 2 h „Cluster eingerichtet“, P1 1,5 h „Workshop Fachbereich“. |
| 5.2 | Bericht „Stunden je Teilprojekt und Aktivität“ über das ganze Programm. |
| 5.3 | „Infrastruktur“ wird Vorlage, daraus entsteht „Infrastruktur Standort B“. |

## Stand nachholen

Wer einen Schritt verpasst, bekommt den Stand eines Labs per Skript nachgezogen: [stand/README.md](stand/README.md).
