# Lab 3.2 – Lösung: Terminkette, die sich selbst verschiebt

## Aufgabe 1: Vorgänger für „Racks und Netzwerk installieren“ (I2) setzen

- Reiter Beziehungen von I2, unter Vorgänger: „Server-Hardware bestellen“ (I1).
- Im Arbeitspaket I1 erscheint dieselbe Beziehung umgekehrt als Nachfolger.
- Eine Beziehung wird nur auf einer Seite angelegt.

## Aufgabe 2: Kette bis „Go-Live Infrastruktur“ (I5) verlängern

| Arbeitspaket | Vorgänger | Nachfolger |
| --- | --- | --- |
| I1 Server-Hardware bestellen | – | I2 |
| I2 Racks und Netzwerk installieren | I1 | I3 |
| I3 Virtualisierung einrichten | I2 | I4 |
| I4 Sicherheitsabnahme | I3 | I5 |
| I5 Go-Live Infrastruktur | I4 | – |

- Vier Beziehungen, im Gantt vier Pfeile.
- Die Termine sind unverändert: Im manuellen Modus verschieben Beziehungen nichts.

## Aufgabe 3: I2 bis I5 auf automatische Terminplanung stellen

- I2, I3, I4 und I5 stehen auf „Automatisch“; in der Datumsauswahl meldet ein Hinweis, dass der Vorgänger die Termine bestimmt.
- I1 bleibt manuell: Der Bestelltermin ist eine bewusste Entscheidung und hat keinen Vorgänger.
- Keine Verschiebung beim Umschalten, weil jeder Nachfolger schon am Arbeitstag nach seinem Vorgänger beginnt (Abstand 0).

![Datumsauswahl im automatischen Modus mit Hinweis, dass Vorgänger die Termine bestimmen](https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/openproject_user_guide_date_picker_banner_automatic_mode-6c936157.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/), abgerufen am 16.12.2026 · englische Oberfläche._

## Aufgabe 4: „Server-Hardware bestellen“ (I1) um fünf Arbeitstage verlängern

- I1 läuft jetzt vom Montag, 11.01., bis Mittwoch, 20.01.2027 (8 Arbeitstage statt 3).
- Das Wochenende 16./17.01. zählt nicht: I1 endet sieben Kalendertage, aber genau fünf Arbeitstage später.

## Aufgabe 5: Neuen Go-Live im Gantt prüfen

Gerechnet mit Arbeitstagen Montag bis Freitag, ohne Feiertage (in der Instanz prüfen):

| Nr. | Arbeitspaket | Dauer | vorher | nachher |
| --- | --- | --- | --- | --- |
| I1 | Server-Hardware bestellen | 3 → 8 Tage | 11.01.–13.01. | 11.01.–20.01. |
| I2 | Racks und Netzwerk installieren | 10 Tage | 14.01.–27.01. | Do 21.01.–Mi 03.02. |
| I3 | Virtualisierung einrichten | 8 Tage | 28.01.–08.02. | Do 04.02.–Mo 15.02. |
| I4 | Sicherheitsabnahme | 3 Tage | 09.02.–11.02. | Di 16.02.–Do 18.02. |
| I5 | Go-Live Infrastruktur | Meilenstein | Fr 12.02.2027 | **Fr 19.02.2027** |
| I0 | Phase „Aufbau Rechenzentrum“ | aus den Kindern | 11.01.–11.02. | 11.01.–18.02. |

- Rechenweg: Jeder Nachfolger beginnt am Arbeitstag nach dem Ende seines Vorgängers und behält seine Dauer.
- Fünf Arbeitstage Verzug am Anfang ergeben fünf am Ende: Go-Live genau eine Woche später, 12.02. → 19.02.2027.
- Von Hand geändert wurde nur ein einziges Datum; vier Arbeitspakete und die Phase haben sich selbst verschoben.
- Die Dauer jeder Aufgabe bleibt gleich; Aufwand und Zuweisung ändern sich nicht.

Zeitplan nach der Verschiebung (KW = Kalenderwoche 2027):

```text
                                   KW 2  KW 3  KW 4  KW 5  KW 6  KW 7
  I1 Server-Hardware bestellen     ========                                11.01.–20.01.
  I2 Racks und Netzwerk                    ============                    21.01.–03.02.
  I3 Virtualisierung einrichten                        ==========          04.02.–15.02.
  I4 Sicherheitsabnahme                                          ===       16.02.–18.02.
  Go-Live Infrastruktur                                             ◆      19.02.
```

## Häufige Abweichungen

| Abweichung | Ursache | Korrektur |
| --- | --- | --- |
| Go-Live bleibt am 12.02. | Nachfolger noch manuell | I2 bis I5 auf „Automatisch“ stellen |
| Nur I2 verschiebt sich, der Rest nicht | I3, I4 oder I5 manuell | betroffene Pakete auf „Automatisch“ stellen |
| Go-Live am 17.02. statt am 19.02. | I1 um fünf Kalendertage verlängert (Ende 18.01.) statt um fünf Arbeitstage | Dauer von I1 auf 8 Tage setzen |
| Go-Live nach dem 19.02. | arbeitsfreier Tag in der Instanz im Zeitraum, oder Abstand in einer Beziehung | Feiertage bei der Administration erfragen; Abstand in den Beziehungen auf 0 prüfen |
| Pfeile fehlen im Gantt | „Verwandt mit“ oder „Blockiert“ statt „Vorgänger“ gewählt | Beziehung löschen, als Vorgänger neu anlegen |
