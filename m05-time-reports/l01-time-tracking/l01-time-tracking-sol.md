# Lab 5.1 – Lösung: Drei Buchungen

Annahme für die Aktivitäten: Die Instanz bietet eine Aktivität für Umsetzung und eine für Beratung. In anderen Instanzen heißen sie anders; die Liste legt die Administration fest.

## Aufgabe 1: 3,5 h auf „Racks und Netzwerk installieren“ buchen

| Feld | Wert |
| --- | --- |
| Arbeitspaket | I2 Racks und Netzwerk installieren (Teilprojekt Infrastruktur) |
| Datum | heute |
| Stunden | 3,5 h (Stunden); Eingabe `3.5h` oder `3:30` |
| Aktivität | Umsetzung (Annahme) |
| Kommentar | Racks aufgebaut |

Gebucht wird auf der Aufgabe I2, nicht auf der Phase „Aufbau Rechenzentrum“: Die Phase summiert ihre Kinder ohnehin, die Zahl bleibt eindeutig zuordenbar.

## Aufgabe 2: „Virtualisierung einrichten“ mit der Stoppuhr messen

- Nach Zeiterfassung starten (Start time tracking) steht oben rechts neben dem Profilbild ein Uhr-Symbol.
- Die Uhr läuft auch beim Wechsel auf andere Seiten weiter.

## Aufgabe 3: Stoppuhr stoppen und die Zeit auf 2 h setzen

| Feld | Wert |
| --- | --- |
| Arbeitspaket | I3 Virtualisierung einrichten (Teilprojekt Infrastruktur) |
| Stunden | gemessen ca. 0,02 h, geändert auf 2 h |
| Aktivität | Umsetzung (Annahme) |
| Kommentar | Cluster eingerichtet |

Die gemessene Zeit ist ein Vorschlag; im Dialog nach dem Stoppen lässt sie sich korrigieren, bevor die Buchung entsteht.

## Aufgabe 4: 1,5 h auf „Anforderungen aufnehmen“ buchen

| Feld | Wert |
| --- | --- |
| Arbeitspaket | P1 Anforderungen aufnehmen (Teilprojekt Self-Service-Portal) |
| Datum | heute |
| Stunden | 1,5 h; Eingabe `1.5h` oder `90m` |
| Aktivität | Beratung (Annahme) |
| Kommentar | Workshop Fachbereich |

## Aufgabe 5: Woche in „Meine Zeiterfassung“ prüfen

Am heutigen Tag stehen drei Einträge, zusammen 7 h:

| Arbeitspaket | Teilprojekt | Stunden | Aktivität (Annahme) | Kommentar |
| --- | --- | --- | --- | --- |
| I2 Racks und Netzwerk installieren | Infrastruktur | 3,5 | Umsetzung | Racks aufgebaut |
| I3 Virtualisierung einrichten | Infrastruktur | 2,0 | Umsetzung | Cluster eingerichtet |
| P1 Anforderungen aufnehmen | Self-Service-Portal | 1,5 | Beratung | Workshop Fachbereich |
| **Summe** | | **7,0** | | |

![Kalender in Meine Zeiterfassung mit Einträgen und Tagessummen](https://www.openproject.org/docs/user-guide/time-and-costs/my-time/openproject_user_guide_my_time_tracking_module_overview-9842b791.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/my-time/), abgerufen am 16.12.2026 · englische Oberfläche. Das Bild zeigt eine Beispielwoche der Dokumentation, nicht die Nordwind-Buchungen._

Im Feld „Gebuchte Zeit“ (Spent time) zeigen die Arbeitspakete: I2 3,5 h, I3 2 h, P1 1,5 h. Die Phase „Aufbau Rechenzentrum“ zeigt die Summe ihrer Kinder, 5,5 h.

## Häufige Abweichungen

| Abweichung | Folge | Korrektur |
| --- | --- | --- |
| 3,5 h auf die Phase „Aufbau Rechenzentrum“ statt auf I2 gebucht | Bericht in Lab 5.2 stimmt in der Summe, aber nicht je Aufgabe | Klick auf die gebuchte Zeit der Phase → Eintrag bearbeiten → Arbeitspaket I2 wählen |
| Stoppuhr-Buchung mit ca. 0,02 h gespeichert | Summe 5,02 h statt 7 h | in I3 auf die gebuchte Zeit klicken → Bearbeiten (Edit) → Stunden auf 2 setzen |
| Buchung auf ein anderes Datum gesetzt | Eintrag fehlt in der aktuellen Woche, im Bericht von Lab 5.2 eventuell außerhalb des Zeitraums | Datum auf heute korrigieren |
| Alle drei Buchungen mit derselben Aktivität | kein Fehler; der Bericht in Lab 5.2 zeigt dann nur eine Aktivitätsspalte | optional eine Buchung umstellen |
