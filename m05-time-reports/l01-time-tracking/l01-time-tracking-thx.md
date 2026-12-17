# Lab 5.1: Zeit erfassen

**Leitfragen:**

<details>
<summary>Wann im Alltag werden Stunden heute tatsächlich aufgeschrieben?</summary>

Oft am Freitag oder am Monatsende aus dem Gedächtnis. Wird direkt am Arbeitspaket gebucht, passiert es nebenbei und zeitnah.

</details>

<details>
<summary>Welche Leistungsarten muss die Abrechnung unterscheiden?</summary>

Zum Beispiel Beratung, Umsetzung, Projektleitung, Reise. In OpenProject heißt die Leistungsart „Aktivität“; die Liste legt die Administration fest.

</details>

- Stunden werden in OpenProject direkt am Arbeitspaket gebucht, nicht in einem getrennten Stundenzettel.
- Jede Buchung trägt Datum, Stunden, Aktivität und Kommentar und zählt automatisch für Teilprojekt und Programm mit.

## Steckbrief Zeiterfassung

| Frage | Antwort |
| --- | --- |
| Was ist es? | Stunden werden direkt am Arbeitspaket gebucht, mit Datum, Stunden, Aktivität (Leistungsart) und Kommentar. Enthalten in der kostenlosen Community-Edition. |
| Wann einsetzen? | Wenn Stunden abgerechnet oder mit dem geplanten Aufwand verglichen werden. Überflüssig, wenn niemand die Zahlen auswertet. |
| Typische Einsätze | Kundenabrechnung je Leistungsart, Projektcontrolling, gebuchte gegen geschätzte Stunden, Stundenzettel als PDF-Nachweis (Lab 5.2). |
| So funktioniert es | `Arbeitspaket → ⋯ → Zeit buchen` oder die Stoppuhr im Arbeitspaket. Eingabe nur in Stunden (`1.5h`, `90m`, `1:30`); „Meine Zeiterfassung“ zeigt alle eigenen Buchungen als Kalender. |
| Alternativen | Jira mit der Zusatz-App Tempo (Zeiterfassung für Jira), Excel-Stundenzettel (Abtippen am Monatsende), eigenständige Zeiterfassung wie Toggl oder Clockify (Daten getrennt vom Projektplan). |
| Best Practices | Auf das unterste Arbeitspaket buchen, täglich oder mit der Stoppuhr, mit einem Kommentar, den die Abrechnung versteht. Abgerechnete Monate sperrt die Administration (Enterprise ab Professional). |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Zeit und Kosten | Projektmodul für Zeitbuchungen, Kosten und Berichte; in Lab 1.3 in allen drei Projekten aktiviert. |
| Zeitbuchung | Ein Eintrag „so viele Stunden an diesem Tag an diesem Arbeitspaket“, vergleichbar mit einer Zeile im Stundenzettel. |
| Aktivität | Leistungsart einer Buchung, z. B. Umsetzung oder Beratung; die Auswahl kommt aus einer Liste der Administration. Nicht zu verwechseln mit dem Reiter „Aktivität“ im Arbeitspaket, der den Änderungsverlauf zeigt (Lab 4.1). |
| Stoppuhr (Timer) | Misst die Zeit an einem Arbeitspaket live mit; beim Stoppen entsteht daraus eine Zeitbuchung. |
| Meine Zeiterfassung (My time) | Persönliche Übersicht aller eigenen Buchungen als Kalender oder Liste, über alle Projekte. |
| Gebuchte Zeit (Spent time) | Feld im Arbeitspaket mit der Summe aller Buchungen darauf (deutsche Beschriftung in der Instanz prüfen). |
| Stundensatz | Preis je Stunde (h) einer Person; Stunden mal Stundensatz ergibt die Arbeitskosten. |
| Budget | Geplante Kosten eines Projekts im eigenen Modul Budgets (im Kurs nicht aktiviert), gegen die gebuchte Kosten laufen. |
| Sperrfrist (Karenzzeit) | Anzahl Tage nach Monatsende, in denen Buchungen für den Vormonat noch erlaubt sind; danach ist der Monat gesperrt. |

## Zeitbuchung am Arbeitspaket

Gebucht wird dort, wo die Arbeit beschrieben ist: im Arbeitspaket. Drei Wege führen zum selben Dialog:

| Weg | Klickpfad |
| --- | --- |
| Im geöffneten Arbeitspaket | ⋯ (More functions) oben rechts → Zeit buchen (Log time) |
| Am Feld „Gebuchte Zeit“ | Symbol „Zeit buchen“ neben Spent time |
| In der Arbeitspaketliste | Rechtsklick auf die Zeile → Zeit buchen |

![Dialog Zeit buchen mit Datum, Stunden, Aktivität und Kommentar](https://www.openproject.org/docs/user-guide/time-and-costs/time-tracking/openproject_user_guide_log_time_form-98cc258f.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/time-tracking/), abgerufen am 16.12.2026 · englische Oberfläche._

| Feld | Inhalt |
| --- | --- |
| Datum (Date) | Tag, an dem gearbeitet wurde; Standard ist heute |
| Stunden (Hours) | nur Stunden, mit Dezimalstellen (0,25 h = 15 Minuten); Eingabe z. B. `1.5h`, `90m` oder `1:30` (prüfen: akzeptierte Schreibweisen je Version) |
| Aktivität (Activity) | Leistungsart aus der Liste der Administration |
| Kommentar (Comment) | was getan wurde, kurz und für andere verständlich |
| Person (User) | nur sichtbar mit dem Recht, für andere zu buchen |

Tage als Einheit gibt es nicht: `1d` oder „2 Tage“ funktionieren nicht ([Time and costs FAQ](https://www.openproject.org/docs/user-guide/time-and-costs/time-and-costs-faq/), abgerufen am 16.12.2026). Buchen darf, wessen Rolle das Recht „Zeit buchen“ hat, z. B. Mitglied oder Projektadmin; ein Leser (Lab 2.2) bucht nicht.

## Buchung ändern oder löschen

- Im Arbeitspaket auf den Wert im Feld „Gebuchte Zeit“ (Spent time) klicken: Es öffnet sich die Liste der Buchungen darauf.
- Je Zeile Bearbeiten (Edit, Stift-Symbol) oder Löschen (Delete, Papierkorb); ein Rückgängig-Knopf existiert nicht.
- In „Meine Zeiterfassung“ (unten) öffnet ein Klick auf den Eintrag im Kalender denselben Dialog (prüfen).

Quelle: [Time tracking](https://www.openproject.org/docs/user-guide/time-and-costs/time-tracking/), abgerufen am 16.12.2026.

## Stoppuhr im Arbeitspaket

- Im Arbeitspaket **Zeiterfassung starten** (Start time tracking) klicken; die Stoppuhr gibt es seit Version 13.0 (2023). Nutzen: Die Zeit wird gemessen, während gearbeitet wird, statt abends geschätzt.
- Solange sie läuft, steht ein Uhr-Symbol oben rechts neben dem eigenen Profilbild. Darüber lässt sie sich von jeder Seite aus stoppen.
- Beim Stoppen öffnet sich ein Dialog mit der gemessenen Zeit: Zeit anpassen, Aktivität und Kommentar ergänzen, speichern. Abbrechen lässt die Uhr weiterlaufen, Löschen verwirft die Messung.

![Schaltfläche zum Starten der Zeiterfassung im Arbeitspaket](https://www.openproject.org/docs/user-guide/time-and-costs/time-tracking/openproject_user_guide_time_tracking_button-29d63868.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/time-tracking/), abgerufen am 16.12.2026 · englische Oberfläche._

## Meine Zeiterfassung mit Kalender und Liste

Seit Version 16.0 (21.05.2025) zeigt „Meine Zeiterfassung“ alle eigenen Buchungen über alle Projekte. Aufruf: Raster-Symbol oben links → Meine Zeiterfassung.

- Ansichten: Kalender, Liste, Stapel (Stack); Zeitraum Tag, Arbeitswoche, Woche, Monat.
- Unter jedem Tag steht die Summe, z. B. „9h/8h“ gegen die eigene Arbeitszeit; Lücken fallen sofort auf.
- Neue Einträge über **+ Zeit buchen** (+ Log time) oder durch Markieren eines Zeitraums im Kalender; Einträge lassen sich per Ziehen verschieben.
- Vergangene Monate kann die Administration sperren; danach lassen sich Einträge dort nicht mehr ändern (Enterprise ab Stufe Professional, siehe unten).

![Kalenderansicht der eigenen Zeitbuchungen einer Woche](https://www.openproject.org/docs/user-guide/time-and-costs/my-time/openproject_user_guide_my_time_tracking_module_overview-9842b791.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/time-and-costs/my-time/), abgerufen am 16.12.2026 · englische Oberfläche._

## Einstellungen der Administration für die Zeiterfassung

| Einstellung | Wo | Edition (Stand 16.12.2026) |
| --- | --- | --- |
| Aktivitäten anlegen, sortieren, deaktivieren | Administration → Zeit und Kosten → Time tracking activities | Community (kostenlose Edition) |
| Aktivitäten je Projekt freischalten | Projekteinstellungen → Zeit und Kosten | Community |
| Vergangene Monate sperren, mit Karenzzeit in Tagen; verhindert, dass abgerechnete Monate nachträglich geändert werden | Administration → Zeit und Kosten → Defaults and limits | Enterprise (kostenpflichtige Edition), Stufen Professional, Premium, Corporate |
| Start- und Endzeit statt nur Dauer, z. B. für Nachweise „von 9:00 bis 11:30“ | Administration → Zeit und Kosten → Start and finish times | Enterprise |
| Für andere Personen buchen | Rolle mit Recht „Log time for other users“ | Community |

Quelle: [Time and costs (Administration)](https://www.openproject.org/docs/system-admin-guide/time-and-costs/), abgerufen am 16.12.2026. Welche Stufe eine Instanz hat, steht unter Administration → Enterprise-Edition.

## Ebene der Stundenbuchung

| Do | Don't |
| --- | --- |
| Stunden auf das **unterste** Arbeitspaket buchen, an dem die Arbeit passiert (I2, I3, P1) | Stunden auf die Phase „Aufbau Rechenzentrum“ oder auf das Programm buchen |
| Stoppuhr nutzen statt am Freitag nachzutragen | Stunden aus dem Gedächtnis gesammelt am Monatsende |
| Kommentar so schreiben, dass die Abrechnung ihn versteht | leere oder „s. o.“-Kommentare |

Die Phase zeigt die Summe ihrer Kinder ohnehin an. Buchungen auf Phasen lassen sich technisch nicht verhindern, auch nicht durch Ausblenden der Felder; die Regel gilt also per Absprache im Team ([Time and costs FAQ](https://www.openproject.org/docs/user-guide/time-and-costs/time-and-costs-faq/), abgerufen am 16.12.2026).

## Zeiterfassung in OpenProject und Jira

Jira ist die Aufgabenverwaltung von Atlassian; Tempo ist eine verbreitete Zeiterfassungs-App für Jira.

| Jira | OpenProject |
| --- | --- |
| Log work (Arbeit protokollieren) am Issue | Zeit buchen am Arbeitspaket |
| Eingabe in Tagen und Stunden (`2d 4h 30m`) | nur Stunden: `1.5h`, `90m`, `1:30` |
| Stundenzettel und Berichte meist über eine App wie Tempo | Zeit und Kosten eingebaut, mit Stundensätzen, Budgets und Berichten |
| Worklogs (gebuchte Zeiten) bei einer Migration | kommen als Zeitbuchungen an; Tempo-Daten nicht (Modul 6) |

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| „Zeit buchen“ fehlt im Arbeitspaket | Modul Zeit und Kosten im Projekt nicht aktiv oder Rolle ohne Buchungsrecht, z. B. Leser | Projekteinstellungen → Module prüfen (Lab 1.3), sonst Projektadministration fragen |
| Falsche Stunden oder falsches Arbeitspaket gebucht | Tippfehler | Wert bei „Gebuchte Zeit“ anklicken → Bearbeiten, dort auch das Arbeitspaket ändern |
| Aktivitätsliste leer oder ohne passende Leistungsart | Aktivität nicht für das Projekt freigeschaltet | Projekteinstellungen → Zeit und Kosten; neue Aktivität legt die Administration an |
| Eingabe `1d` wird abgelehnt | Tage gibt es nicht | in Stunden eingeben, z. B. `8h` |
| Buchung im Vormonat nicht änderbar | Monat durch die Administration gesperrt (Enterprise) | Administration um Korrektur bitten |
| Stoppuhr läuft seit Stunden | Stoppen vergessen | über das Uhr-Symbol stoppen, Zeit im Dialog korrigieren |

## Fazit

- Stunden gehören an das unterste Arbeitspaket, mit Aktivität und Kommentar.
- Stoppuhr und „Meine Zeiterfassung“ machen das Buchen zur Nebensache.
- Aktivitäten und Sperrfristen legt die Administration fest.

In der Übung entstehen drei Buchungen in beiden Teilprojekten, eine davon mit der Stoppuhr.
