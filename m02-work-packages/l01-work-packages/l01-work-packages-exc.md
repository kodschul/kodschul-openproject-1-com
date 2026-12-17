# Lab 2.1 – Übung: Aufgabenliste anlegen

**Ändert die Nordwind-Projektbasis?** Ja — beide Teilprojekte erhalten Phasen und Aufgaben; Lab 2.2 weist sie Personen zu, Lab 3.1 setzt die Termine.

## Ausgangslage

Die Aufgabenliste von Nordwind liegt vor: zwei Phasen mit zusammen sieben Aufgaben und geschätztem Aufwand. Das eigene Programm „Plattform <Kürzel>“ mit den Teilprojekten „Infrastruktur“ und „Self-Service-Portal“ steht aus Lab 1.3.

- Material: [Szenario „Plattform 2027“](../../project/szenario-plattform-2027.md), Abschnitte „Aufgabenliste Teilprojekt …“.
- In diesem Lab zählen Typ, Titel, Eltern und Aufwand. Termine (Start, Ende) und die Meilensteine folgen in Lab 3.1, Personen in Lab 2.2.
- Die Bilder stammen aus der OpenProject-Dokumentation und zeigen die englische Oberfläche mit Beispieldaten. Beschriftungen, die nur englisch angegeben sind, heißen in der deutschen Oberfläche ähnlich (deutsche Beschriftung in der Instanz prüfen).

## Aufgaben

### Aufgabe 1: Phase „Aufbau Rechenzentrum“ in „Infrastruktur“ anlegen

1. Öffne **Projektauswahl → Plattform <Kürzel> → Infrastruktur**.
2. Klicke im Projektmenü links auf **Arbeitspakete** (Work packages).
3. Klicke **+ Erstellen** (Create) und wähle den Typ **Sammelvorgang** (ältere Instanzen: **Phase**).
4. Gib als Titel (Subject) `Aufbau Rechenzentrum` ein.
5. Klicke **Speichern** (Save).

![Projektmenü mit dem Modul Arbeitspakete](https://www.openproject.org/docs/user-guide/work-packages/create-work-package/openproject_user_guide_work_package_module-27d34421.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/create-work-package/), abgerufen am 16.12.2026 · englische Oberfläche._

![Button + Create über der Arbeitspaketliste mit der Liste der Typen](https://www.openproject.org/docs/user-guide/work-packages/create-work-package/openproject_user_guide_work_package_create_new_wp_button_wp_table-9f818d29.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/create-work-package/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Die Phase steht als eigene Zeile in der Liste.

Hinweis: Aufwand und Termine der Phase bleiben leer.

### Aufgabe 2: Vier Aufgaben mit Aufwand unter der Phase anlegen

| Nr. | Titel | Typ | Aufwand |
| --- | --- | --- | --- |
| I1 | Server-Hardware bestellen | Aufgabe | 4 h |
| I2 | Racks und Netzwerk installieren | Aufgabe | 40 h |
| I3 | Virtualisierung einrichten | Aufgabe | 32 h |
| I4 | Sicherheitsabnahme | Aufgabe | 12 h |

1. Rechtsklicke in der Liste auf „Aufbau Rechenzentrum“ → **Kind hinzufügen** (Create new child).
2. Gib den Titel `Server-Hardware bestellen` ein und drücke Enter.
3. Prüfe in der Spalte **Typ**: „Aufgabe“; sonst Typ anklicken → **Aufgabe**.
4. Öffne die Aufgabe per Klick auf die Zeile oder das Info-Symbol am Zeilenende (Details rechts).
5. Klicke auf **Aufwand** (Work), gib `4` ein und speichere.
6. Wiederhole Schritte 1–5 für I2 bis I4.

![Kontextmenü in der Arbeitspaketliste mit Create new child](https://www.openproject.org/docs/user-guide/work-packages/work-package-relations-hierarchies/openproject_user_guide_wp_table_add_child-fc8bc457.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-relations-hierarchies/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: vier Aufgaben unter der Phase, Σ Aufwand 88 h; der Aufwand erscheint als `4h`.

Hinweis: Gleicher Weg aus den Details der Phase: **Beziehungen** (Relations) → **Kind** (Child) → neues Kind.

![Reiter Relations eines Arbeitspakets mit dem Button für ein Kind-Arbeitspaket](https://www.openproject.org/docs/user-guide/work-packages/work-package-relations-hierarchies/openproject_user_guide_wp_relations_child_button-2f0aee2a.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-relations-hierarchies/), abgerufen am 16.12.2026 · englische Oberfläche._

### Aufgabe 3: Phase „Portal umsetzen“ mit drei Aufgaben im „Self-Service-Portal“ anlegen

| Nr. | Titel | Typ | Aufwand |
| --- | --- | --- | --- |
| P1 | Anforderungen aufnehmen | Aufgabe | 16 h |
| P2 | Prototyp bauen | Aufgabe | 40 h |
| P3 | Anmeldung über zentrales Konto anbinden | Aufgabe | 24 h |

1. Öffne **Projektauswahl → Plattform <Kürzel> → Self-Service-Portal → Arbeitspakete**.
2. Lege die Phase `Portal umsetzen` an wie in Aufgabe 1.
3. Lege darunter P1 bis P3 per **Kind hinzufügen** mit Aufwand an wie in Aufgabe 2.

Ergebnis: Phase „Portal umsetzen“ mit drei Aufgaben, Σ Aufwand 80 h.

### Aufgabe 4: Arbeitspakete im Programm nach Phase gliedern und Aufwand summieren

1. Öffne im Programm „Plattform <Kürzel>“ die **Arbeitspakete**.
2. Klicke über der Liste **Projekte einbeziehen** (Include projects), falls Teilprojekte fehlen.
3. Hake **Alle Unterprojekte einbeziehen** (Include all sub-projects) an und bestätige.
4. Öffne oben rechts **⋯ → Ansicht konfigurieren** (Configure view).
5. Ergänze im Reiter **Spalten** (Columns) die Spalten **Aufwand** (Work) und **Projekt** (Project).
6. Wähle im Reiter **Anzeigeeinstellungen** (Display settings) **Hierarchie** (Hierarchy).
7. Hake **Summen anzeigen** (Display sums) an.
8. Klicke **Anwenden** (Apply).

![Reiter Display settings mit Hierarchy, Group by und Display sums](https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/openproject_user_guide_wp_table_display_settings-c49ea5a6.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: jede Phase mit eingerückten Aufgaben (Hierarchie), unten eine Summenzeile mit 168 h.

### Aufgabe 5: Ansicht „Offene Aufgaben nach Phase“ speichern

1. Prüfe den Filter **Status**: offen (open), wie in der Standardansicht.
2. Öffne oben rechts **⋯ → Speichern unter …** (Save as …).
3. Gib als Namen `Offene Aufgaben nach Phase` ein.
4. Setze den Haken **Favorit** (Favorited).
5. Klicke **Speichern** (Save).

![Menü ⋯ der Arbeitspaketliste mit Save as](https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/openproject_user_guide_wp_table_save_as-452765c0.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/), abgerufen am 16.12.2026 · englische Oberfläche._

![Dialog Save as mit Name, Public und Favorited](https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/openproject_user_guide_wp_table_save_as_form-625b13f0.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Die Ansicht steht in der linken Spalte unter den Favoriten.

Hinweis: „Offen“ umfasst alle Status, die nicht als geschlossen gelten, z. B. Neu und In Bearbeitung.

Hinweis: **Öffentlich** (Public) ist optional: Dann sehen alle Mitglieder des Programms die Ansicht.

## Checkpoint

- „Infrastruktur“ zeigt die Phase „Aufbau Rechenzentrum“ mit vier eingerückten Aufgaben.
- „Self-Service-Portal“ zeigt die Phase „Portal umsetzen“ mit drei eingerückten Aufgaben.
- Jede Aufgabe trägt den Aufwand aus der Tabelle; die Phasen selbst haben keinen eigenen Aufwand.
- Die Liste im Programm zeigt beide Phasen mit ihren Aufgaben und unten eine Summenzeile mit 168 h (Phase „Aufbau Rechenzentrum“ Σ 88 h, „Portal umsetzen“ Σ 80 h).

## Abschlusskriterien

- Zwei Phasen mit zusammen sieben Kind-Arbeitspaketen vom Typ Aufgabe.
- Aufwand eingetragen: 88 h in „Infrastruktur“, 80 h im „Self-Service-Portal“.
- Die Ansicht „Offene Aufgaben nach Phase“ steht im Programm in der linken Spalte unter den Favoriten und öffnet sich wieder mit Hierarchie und Summen.

## Fallback

Fehlt das Programm aus Lab 1.3 oder ist der Stand durcheinander geraten, erzeugt das Skript `stand.py` den Stand per API (Application Programming Interface, Programmierschnittstelle, über die andere Programme OpenProject lesen und schreiben; Zugang über ein persönliches API-Token):

- Startstand dieses Labs: `--nach 1.3` (Programm mit Teilprojekten, ohne Arbeitspakete).
- Fertiger Stand dieses Labs: `--nach 2.1` (Phasen und Aufgaben mit Aufwand), zum Vergleichen oder Weiterarbeiten in Lab 2.2.
- Das Skript legt ein neues Programm an; existiert „Plattform <Kürzel>“ schon, wähle ein anderes Kürzel (z. B. `AB2`).
- Aufruf, API-Token und Voraussetzungen: [stand/README.md](../../project/stand/README.md).

Einschränkung: Die gespeicherte Ansicht aus Aufgabe 5 legt das Skript nicht an; sie entsteht nur in der Oberfläche.

## Wenn etwas fehlt

| Problem | Lösung |
| --- | --- |
| „Kind hinzufügen“ fehlt oder nichts lässt sich anlegen | Die eigene Rolle darf keine Arbeitspakete anlegen; als Ersteller des Programms ist sie normalerweise Projektadmin (Lab 2.2) |
| Tippfehler im Titel | Titel in der Zeile anklicken und überschreiben |
| Zeile falsch angelegt | Rechtsklick → **Löschen** (Delete); gelöschte Arbeitspakete lassen sich nicht wiederherstellen |
