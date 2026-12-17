# Lab 3.3 – Lösung: Überlastung finden und ausgleichen

## Aufgabe 1: Arbeitspaketliste im Programm mit Unterprojekten öffnen

- Elf Arbeitspakete beider Teilprojekte: zwei Phasen, sieben Aufgaben, zwei Meilensteine.
- Im Programm selbst liegen keine Arbeitspakete.
- Ohne eingeschlossene Unterprojekte fehlen deshalb die Pakete der Teilprojekte.

## Aufgabe 2: Liste nach zugewiesener Person gruppieren

| Block | Inhalt |
| --- | --- |
| Lena Berger, Tom Krause, Aylin Demir | je ihre Aufgaben |
| ohne Zuweisung | Phasen „Aufbau Rechenzentrum“, „Portal umsetzen“; Meilensteine „Go-Live Infrastruktur“, „Go-Live Portal“ |

## Aufgabe 3: Summen je Person einblenden

| Person | Arbeitspakete | Aufwand |
| --- | --- | --- |
| Lena Berger | I1 Server-Hardware bestellen (4 h), I2 Racks und Netzwerk installieren (40 h), I3 Virtualisierung einrichten (32 h), P2 Prototyp bauen (40 h) | **116 h** |
| Aylin Demir | P1 Anforderungen aufnehmen (16 h), P3 Anmeldung über zentrales Konto anbinden (24 h) | 40 h |
| Tom Krause | I4 Sicherheitsabnahme (12 h) | 12 h |
| ohne Zuweisung | Phasen, Meilensteine | kein eigener Aufwand |
| **Programm gesamt** | sieben Aufgaben | **168 h** |

- h = Stunden.
- Summe im Block ohne Zuweisung: stammt aus den Phasen, die den Aufwand ihrer Kinder anzeigen; keine Arbeit einer Person.

## Aufgabe 4: Überlastete Person finden

Lena Berger trägt 116 von 168 Stunden. Das Gantt zeigt, warum der Januar nicht reicht:

| Aufgabe | Termine (nach Lab 3.2) | Aufwand | Stunden pro Arbeitstag |
| --- | --- | --- | --- |
| I2 Racks und Netzwerk installieren | 21.01.–03.02.2027, 10 Tage | 40 h | 4 h |
| P2 Prototyp bauen | 25.01.–05.02.2027, 10 Tage | 40 h | 4 h |
| I3 Virtualisierung einrichten | 04.02.–15.02.2027, 8 Tage | 32 h | 4 h |

- Vom 25.01. bis 05.02.2027 laufen an jedem Arbeitstag zwei Aufgaben von Lena parallel.
- Das ergibt 8 Stunden pro Tag nur für dieses Programm, ohne Luft für Besprechungen, Betrieb oder Ausfälle.
- Ohne die Verlängerung aus Lab 3.2 (Skriptstand) gilt dasselbe: I2 (bis 27.01.) und I3 (ab 28.01.) überlappen ebenfalls mit P2.
- P2 liegt in einem anderen Teilprojekt als I2 und I3.
- Erst die Programmsicht über beide Teilprojekte macht den Konflikt sichtbar.

## Aufgabe 5: „Prototyp bauen“ an Tom Krause übergeben

| Person | vorher | nachher |
| --- | --- | --- |
| Lena Berger | 116 h | 76 h |
| Tom Krause | 12 h | 52 h |
| Aylin Demir | 40 h | 40 h |

- Tom passt fachlich (Sicherheit und Entwicklung) und zeitlich: Seine Sicherheitsabnahme beginnt erst nach dem Ende von P2 am 05.02.2027.
- Lena hat jetzt höchstens eine Aufgabe gleichzeitig, rechnerisch höchstens 4 Stunden pro Tag in diesem Programm.
- Termine und Aufwand von P2 bleiben gleich; nur das Feld Zugewiesen ändert sich.

![Arbeitspaketliste mit Summenzeile (Beispiel aus der Dokumentation, nicht das Nordwind-Programm)](https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/openproject_user_guide_wp_table_display_sums-28a52c63.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/), abgerufen am 16.12.2026 · englische Oberfläche, Oberflächenstand 2024/25._

Gültige Alternative:

- Aylin Demir ist vom 25.01. bis 05.02.2027 ebenfalls frei (P1 endet am 22.01., P3 beginnt am 08.02.).
- Ihre Rolle ist aber das Fachkonzept.
- Wer das Paket bekommt, entscheidet die Programm- oder Linienleitung; die Liste liefert die Zahlen dafür.

## Häufige Abweichungen

| Abweichung | Ursache | Korrektur |
| --- | --- | --- |
| Lena hat 76 h schon vor dem Umverteilen | nur „Infrastruktur“ geöffnet statt Programm | Liste im Programm öffnen, Unterprojekte einbeziehen |
| Tom Krause nicht auswählbar | Tom ist nicht Mitglied im „Self-Service-Portal“ | Mitglied aufnehmen (Lab 2.2), dann zuweisen |
| Summen fehlen nach dem Neuladen | Ansicht nicht gespeichert | ⋯ → Speichern unter …, z. B. „Auslastung Programm“ |
| Summe von Lena höher als 116 h | Aufwand auch auf der Phase eingetragen | Aufwand der Phase leeren, nur Aufgaben schätzen |
