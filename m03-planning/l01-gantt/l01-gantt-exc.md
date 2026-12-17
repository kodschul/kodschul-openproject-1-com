# Lab 3.1 – Übung: Zeitplan Infrastruktur

**Ändert die Nordwind-Projektbasis?** Ja — Termine und Meilensteine sind die Grundlage für die Terminkette in Lab 3.2 und für die Auslastung in Lab 3.3.

## Ausgangslage

Die Infrastruktur von Nordwind soll im Februar 2027 live gehen. Im eigenen Programm „Plattform <Kürzel>“ steht im Teilprojekt „Infrastruktur“ die Phase „Aufbau Rechenzentrum“ mit vier Aufgaben, Aufwand und Personen (aus Lab 2.1 und 2.2). Termine fehlen noch.

Die Termine stammen aus der Aufgabenliste in [szenario-plattform-2027.md](../../project/szenario-plattform-2027.md). Die Nummern (I1 bis I5) sind die Zeilennummern dieser Liste; in OpenProject trägt jedes Arbeitspaket eine eigene Nummer.

| Nr. | Arbeitspaket | Start | Ende | Dauer |
| --- | --- | --- | --- | --- |
| I1 | Server-Hardware bestellen | Mo 11.01.2027 | Mi 13.01.2027 | 3 Arbeitstage |
| I2 | Racks und Netzwerk installieren | Do 14.01.2027 | Mi 27.01.2027 | 10 Arbeitstage |
| I3 | Virtualisierung einrichten | Do 28.01.2027 | Mo 08.02.2027 | 8 Arbeitstage |
| I4 | Sicherheitsabnahme | Di 09.02.2027 | Do 11.02.2027 | 3 Arbeitstage |
| I5 | Go-Live Infrastruktur (Meilenstein für die Inbetriebnahme, neu) | Fr 12.02.2027 | – | 1 Tag |

Termine im Teilprojekt „Self-Service-Portal“ (für Aufgabe 6):

| Nr. | Arbeitspaket | Start | Ende | Dauer |
| --- | --- | --- | --- | --- |
| P1 | Anforderungen aufnehmen | Mo 18.01.2027 | Fr 22.01.2027 | 5 Arbeitstage |
| P2 | Prototyp bauen | Mo 25.01.2027 | Fr 05.02.2027 | 10 Arbeitstage |
| P3 | Anmeldung über zentrales Konto anbinden | Mo 08.02.2027 | Fr 12.02.2027 | 5 Arbeitstage |
| P4 | Go-Live Portal (Meilenstein, neu) | Fr 05.03.2027 | – | 1 Tag |

Ein falsch gesetztes Datum lässt sich jederzeit korrigieren: Datum erneut anklicken und neu wählen. Ein Rückgängig-Knopf für einzelne Änderungen existiert nicht; was sich geändert hat, zeigt der Reiter „Aktivität“ (Activity) im Arbeitspaket.

## Aufgaben

### Aufgabe 1: Gantt-Diagramm im Teilprojekt „Infrastruktur“ öffnen

1. Wechsle in das Teilprojekt „Infrastruktur“.
2. Klicke im Projektmenü auf **Gantt-Diagramme** (Gantt charts).

![Projektmenü mit dem Modul Gantt-Diagramme](https://www.openproject.org/docs/getting-started/gantt-chart-introduction/openproject-user-guide-select-gantt-charts-module-9823132f.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/gantt-chart-introduction/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Links stehen die Phase „Aufbau Rechenzentrum“ und ihre vier Aufgaben, die Zeitachse ist noch leer.

### Aufgabe 2: Termine für I1 bis I4 setzen

1. Klicke links auf die Zeile „Server-Hardware bestellen“ (I1).
2. Klicke in den Details auf das Feld **Datum**.
3. Lass den Schalter **Nur Arbeitstage** (Working days only) eingeschaltet.
4. Wähle Start und Ende nach der Tabelle oben.
5. Klicke **Speichern**.
6. Wiederhole die Schritte 1 bis 5 für I2, I3 und I4.

![Datumsauswahl mit Schalter „Working days only“](https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/openproject_user_guide_date_picker_working_days_only-dd218c26.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Kleine Korrekturen auch im Gantt: Balken in der Mitte ziehen verschiebt, am Ende ziehen ändert die Dauer.

### Aufgabe 3: Meilenstein „Go-Live Infrastruktur“ anlegen

1. Klicke im Gantt auf **+ Erstellen** (Create).
2. Wähle den Typ **Meilenstein** (Milestone).
3. Gib den Titel „Go-Live Infrastruktur“ ein.
4. Setze das Datum auf 12.02.2027.
5. Klicke **Speichern**.

![Datumsauswahl eines Meilensteins mit einem einzigen Datum](https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/openproject_user_guide_date_picker_milestone-dcee5e55.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/set-change-dates/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Der Meilenstein bekommt keine Eltern-Phase.

### Aufgabe 4: Zoom auf Wochen stellen

1. Klicke über dem Gantt auf **+** oder **−**, bis die Zeitachse Wochen zeigt.
2. Prüfe den Sammelbalken der Phase „Aufbau Rechenzentrum“.

![Gantt-Diagramm mit Zoom-Schaltflächen](https://www.openproject.org/docs/user-guide/gantt-chart/openproject-user-guide-gantt-charts-zoom-8ce2ddb8.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/gantt-chart/), abgerufen am 16.12.2026 · englische Oberfläche, älterer Oberflächenstand (2024)._

Ergebnis: Der Sammelbalken reicht vom ersten bis zum letzten Balken (11.01. bis 11.02.2027).

### Aufgabe 5: Ansicht „Zeitplan Infrastruktur“ speichern

1. Klicke **⋯** → **Speichern unter …** (Save as).
2. Gib den Namen „Zeitplan Infrastruktur“ ein.
3. Klicke **Speichern**.

![Dialog zum Speichern einer Ansicht unter neuem Namen](https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/openproject_user_guide_wp_table_save_as_form-625b13f0.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/), abgerufen am 16.12.2026 · englische Oberfläche._

### Aufgabe 6: Termine im „Self-Service-Portal“ eintragen

1. Wechsle über die Projektauswahl zu **Plattform <Kürzel>** → **Self-Service-Portal**.
2. Klicke im Projektmenü auf **Gantt-Diagramme**.
3. Setze die Termine von P1 bis P3 nach der Tabelle oben (Schritte wie in Aufgabe 2).
4. Lege den Meilenstein „Go-Live Portal“ am 05.03.2027 an (Schritte wie in Aufgabe 3).

Hinweis: Lab 3.3 vergleicht die Termine beider Teilprojekte und braucht dafür die Portal-Termine.

Hinweis: Eine eigene gespeicherte Ansicht ist hier nicht nötig.

## Checkpoint

- Vier Balken liegen lückenlos hintereinander vom 11.01. bis 11.02.2027.
- Der Sammelbalken der Phase reicht vom ersten bis zum letzten Balken.
- Am 12.02.2027 steht eine Raute „Go-Live Infrastruktur“.
- Links im Menü des Gantt-Moduls steht die Ansicht „Zeitplan Infrastruktur“.
- Im „Self-Service-Portal“ reicht der Sammelbalken der Phase „Portal umsetzen“ vom 18.01. bis 12.02.2027; am 05.03.2027 steht die Raute „Go-Live Portal“.

## Abschlusskriterien

- Alle vier Aufgaben haben Start und Ende wie in der Tabelle, keine endet an einem Wochenende.
- „Go-Live Infrastruktur“ ist vom Typ Meilenstein und hat genau ein Datum.
- Die gespeicherte Ansicht öffnet sich wieder in Wochen-Zoom.
- P1 bis P3 haben ihre Termine, „Go-Live Portal“ ist ein Meilenstein am 05.03.2027.

## Fallback

Fehlt der Stand aus Lab 2.2 (Phase, Aufgaben, Personen), lässt er sich per Skript nachziehen: `python3 stand.py … --kuerzel <neues Kürzel> --nach 2.2` (Startstand dieses Labs) oder `--nach 3.1` (fertiger Stand mit den Terminen beider Teilprojekte und beiden Meilensteinen). Das Skript legt ein neues Programm unter einem neuen Kürzel an, z. B. „Plattform AB2“; es braucht ein API-Token (persönlicher Zugangsschlüssel für die API, die Programmierschnittstelle der Instanz). Anleitung: [stand/README.md](../../project/stand/README.md).

## Wenn etwas fehlt

| Problem | Lösung |
| --- | --- |
| Meilenstein hängt als Kind unter der Phase | Feld **Eltern-Arbeitspaket** (Parent) in den Details leeren |
| Datum falsch gesetzt | Datum erneut anklicken und neu wählen; Änderungen zeigt der Reiter **Aktivität** (Activity) |
