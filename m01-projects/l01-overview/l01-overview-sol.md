# Lab 1.1 – Lösung: Rundgang durch das Referenzprogramm

Das Referenzprogramm „Plattform DEMO“ ist der komplette Tagesstand aus dem Skript (`stand.py --kuerzel DEMO --nach 9`). Werte aus dem [Szenario](../../project/szenario-plattform-2027.md).

## Aufgabe 1: „Plattform DEMO“ in der Projektliste aufklappen

```text
Plattform DEMO                  Programm (oberstes Projekt)
├── Infrastruktur               Teilprojekt
└── Self-Service-Portal         Teilprojekt
```

Programm und Teilprojekte sind eigene Projekte: eigene Mitglieder, eigene Module, eigene Auswertung (Lab 1.3).

![Projekt-Hierarchie in der Projektauswahl](https://www.openproject.org/docs/getting-started/projects/openproject_getting_started_project_hierarchy-153f0974.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/projects/), abgerufen am 16.12.2026 · englische Oberfläche, Beispielprojekte._

## Aufgabe 2: Arbeitspakete von „Infrastruktur“ ansehen

| Nr. | Typ | Titel | Aufwand | Start | Ende | Zugewiesen |
| --- | --- | --- | --- | --- | --- | --- |
| I0 | Phase | Aufbau Rechenzentrum | Σ 88 h | 11.01.2027 (aus den Aufgaben) | 11.02.2027 (aus den Aufgaben) | – |
| I1 | Aufgabe | Server-Hardware bestellen | 4 h | 11.01.2027 | 13.01.2027 | Lena Berger |
| I2 | Aufgabe | Racks und Netzwerk installieren | 40 h | 14.01.2027 | 27.01.2027 | Lena Berger |
| I3 | Aufgabe | Virtualisierung einrichten | 32 h | 28.01.2027 | 08.02.2027 | Lena Berger |
| I4 | Aufgabe | Sicherheitsabnahme | 12 h | 09.02.2027 | 11.02.2027 | Tom Krause |
| I5 | Meilenstein | Go-Live Infrastruktur | – | 12.02.2027 | 12.02.2027 | – |

Teilprojekt „Self-Service-Portal“, zusammen 80 h Aufwand:

| Nr. | Typ | Titel | Zugewiesen |
| --- | --- | --- | --- |
| P0 | Phase | Portal umsetzen | – |
| P1 | Aufgabe | Anforderungen aufnehmen | Aylin Demir |
| P2 | Aufgabe | Prototyp bauen | Tom Krause (aus Lab 3.3 umverteilt) |
| P3 | Aufgabe | Anmeldung über zentrales Konto anbinden | Aylin Demir |
| P4 | Meilenstein | Go-Live Portal, 05.03.2027 | – |

Alle Werte: [Szenario](../../project/szenario-plattform-2027.md).

## Aufgabe 3: Gantt-Diagramm von „Infrastruktur“ ansehen

- Fünf Balken in einer Kette: I1 → I2 → I3 → I4 → Meilenstein I5.
- Die Pfeile sind Vorgänger/Nachfolger mit automatischer Terminplanung (Lab 3.2).
- Die Phase „Aufbau Rechenzentrum“ liegt als Sammelbalken über ihren Aufgaben; der Meilenstein erscheint als Raute am 12.02.2027.
- Grund: Verschiebt sich I1, rutschen Nachfolger und Go-Live automatisch mit.

## Aufgabe 4: Arbeitspaket „Racks und Netzwerk installieren“ öffnen

| Feld | Wert |
| --- | --- |
| Typ | Aufgabe, Kind von „Aufbau Rechenzentrum“ |
| Aufwand | 40 h |
| Zugewiesen | Lena Berger |
| Termine | 14.01.2027 – 27.01.2027 |
| Gebuchte Zeit | 3,5 h, Kommentar „Racks aufgebaut“ |

## Aufgabe 5: Stundenauswertung des Programms ansehen

| Arbeitspaket | Teilprojekt | Stunden | Kommentar |
| --- | --- | --- | --- |
| I2 Racks und Netzwerk installieren | Infrastruktur | 3,5 | Racks aufgebaut |
| I3 Virtualisierung einrichten | Infrastruktur | 2,0 | Cluster eingerichtet |
| P1 Anforderungen aufnehmen | Self-Service-Portal | 1,5 | Workshop Fachbereich |
| **Summe Programm** | | **7,0** | Infrastruktur 5,5 · Portal 1,5 |

Die Buchungen tragen das Datum des Tages, an dem das Skript lief, und die Standard-Aktivität der Instanz. Der gespeicherte Bericht „Stunden je Teilprojekt und Aktivität“ entsteht in Lab 5.2.

## Häufige Abweichungen

| Abweichung | Grund |
| --- | --- |
| Keine Boards und keine Wiki-Seite in „Plattform DEMO“ | Das Skript legt nur Struktur, Arbeitspakete, Mitglieder, Abhängigkeiten und Buchungen an; Boards und Wiki entstehen in Modul 4 |
| Menünamen auf Englisch | Sprache im Konto steht auf Englisch, Umstellung in Lab 1.2 |
| Go-Live Infrastruktur am 12.02. statt 19.02.2027 | Das Skript verkettet die Termine, verlängert aber „Server-Hardware bestellen“ nicht; die Verschiebung zeigt Lab 3.2 |
| Bericht zeigt nur 0 h oder nur einen Teil | Unterprojekte im Filter „Projekt“ nicht eingeschlossen (Lab 5.2) |
