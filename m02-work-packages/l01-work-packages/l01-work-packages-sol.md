# Lab 2.1 – Lösung: Aufgabenliste anlegen

Fertiger Stand nach diesem Lab; per Skript reproduzierbar mit `--nach 2.1` ([stand/README.md](../../project/stand/README.md)). Werte aus dem [Szenario „Plattform 2027“](../../project/szenario-plattform-2027.md).

## Aufgabe 1: Phase „Aufbau Rechenzentrum“ in „Infrastruktur“ anlegen

| Feld | Wert |
| --- | --- |
| Projekt | Infrastruktur (unter „Plattform <Kürzel>“) |
| Typ | Phase |
| Titel | Aufbau Rechenzentrum |
| Aufwand, Start, Ende | leer |

- Die Phase steht als eigene Zeile in der Arbeitspaketliste von „Infrastruktur“, mit Status Neu (Standard der Instanz).
- Kein Aufwand auf der Phase: Sie sammelt nur die Summe ihrer Kinder.

## Aufgabe 2: Vier Aufgaben mit Aufwand unter der Phase anlegen

```text
Aufbau Rechenzentrum                 Phase      Σ 88 h
├── Server-Hardware bestellen        Aufgabe      4 h
├── Racks und Netzwerk installieren  Aufgabe     40 h
├── Virtualisierung einrichten       Aufgabe     32 h
└── Sicherheitsabnahme               Aufgabe     12 h
```

- In den Details jeder Aufgabe steht die Phase „Aufbau Rechenzentrum“ als Eltern-Arbeitspaket (engl. Parent).
- Der Aufwand steht im Feld **Aufwand** (Work) der Aufgabe; die Phase zeigt die Summe 88 h mit dem Zeichen Σ.
- Ein Klappsymbol vor der Phase blendet die vier Aufgaben aus und ein.

![Arbeitspaketliste mit geöffneter Detailansicht rechts, darin Felder wie Work und Parent](https://www.openproject.org/docs/user-guide/work-packages/work-package-views/openproject-user-guide-work-packages-split-screen-view-22df10af.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-views/), abgerufen am 16.12.2026 · englische Oberfläche, Beispieldaten der Dokumentation._

## Aufgabe 3: Phase „Portal umsetzen“ mit drei Aufgaben im „Self-Service-Portal“ anlegen

```text
Portal umsetzen                              Phase      Σ 80 h
├── Anforderungen aufnehmen                  Aufgabe     16 h
├── Prototyp bauen                           Aufgabe     40 h
└── Anmeldung über zentrales Konto anbinden  Aufgabe     24 h
```

- Gleicher Aufbau wie in „Infrastruktur“; jedes Teilprojekt hat genau eine Phase.

## Aufgabe 4: Arbeitspakete im Programm nach Phase gliedern und Aufwand summieren

Einstellungen in `Plattform <Kürzel> → Arbeitspakete → ⋯ → Ansicht konfigurieren (Configure view)`:

| Reiter | Einstellung |
| --- | --- |
| Filter (Filters) | Status offen (open), aus der Standardansicht übernommen |
| Spalten (Columns) | zusätzlich Aufwand (Work) und Projekt (Project) |
| Anzeigeeinstellungen (Display settings) | Hierarchie (Hierarchy), Summen anzeigen (Display sums) angehakt |
| Projekte einbeziehen (Include projects) | Alle Unterprojekte einbeziehen (Include all sub-projects), falls die Teilprojekte fehlten |

Ergebnis in der Liste des Programms:

```text
Titel                                        Typ       Projekt              Aufwand
Aufbau Rechenzentrum                         Phase     Infrastruktur        Σ 88 h
  Server-Hardware bestellen                  Aufgabe   Infrastruktur          4 h
  Racks und Netzwerk installieren            Aufgabe   Infrastruktur         40 h
  Virtualisierung einrichten                 Aufgabe   Infrastruktur         32 h
  Sicherheitsabnahme                         Aufgabe   Infrastruktur         12 h
Portal umsetzen                              Phase     Self-Service-Portal  Σ 80 h
  Anforderungen aufnehmen                    Aufgabe   Self-Service-Portal   16 h
  Prototyp bauen                             Aufgabe   Self-Service-Portal   40 h
  Anmeldung über zentrales Konto anbinden    Aufgabe   Self-Service-Portal   24 h
Summenzeile                                                                 168 h
```

- Die Hierarchie gliedert nach Phase, weil jede Aufgabe ihre Phase als Eltern hat.
- Die Summenzeile unter der Tabelle zählt den Aufwand aller Aufgaben: 88 h + 80 h = 168 h.

![Arbeitspaketliste mit Summenzeile unter der Tabelle](https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/openproject_user_guide_wp_table_display_sums-28a52c63.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/), abgerufen am 16.12.2026 · englische Oberfläche, Beispieldaten der Dokumentation._

Gültige Alternative: **Gruppieren nach** (Group by) Projekt statt Hierarchie liefert hier je Teilprojekt eine Gruppe mit Zwischensumme (88 h und 80 h), weil jedes Teilprojekt genau eine Phase hat. Bei mehreren Phasen je Teilprojekt gliedert nur die Hierarchie nach Phase.

## Aufgabe 5: Ansicht „Offene Aufgaben nach Phase“ speichern

| Feld | Wert |
| --- | --- |
| Name | Offene Aufgaben nach Phase |
| Favorit (Favorited) | angehakt |
| Öffentlich (Public) | optional; angehakt sehen alle Mitglieder des Programms die Ansicht |

- Die Ansicht steht in der linken Spalte der Arbeitspakete unter den Favoriten (öffentlich gespeichert: unter den öffentlichen Ansichten).
- Beim Öffnen kommen Filter, Spalten, Hierarchie und Summen zurück.
- Spätere Änderungen speichert das Disketten-Symbol neben dem Ansichtsnamen.

## Häufige Abweichungen

| Abweichung | Wirkung | Korrektur |
| --- | --- | --- |
| Aufgaben ohne Eltern angelegt | stehen nicht unter der Phase, Σ fehlt | Rechtsklick → Hierarchie einrücken (Indent hierarchy), wenn die Phase direkt darüber steht, oder Eltern-Arbeitspaket in den Details setzen |
| Aufwand auf der Phase eingetragen | Phase zeigt mehr als die Summe der Aufgaben | Aufwand der Phase leeren |
| Aufgabe als Typ Sammelvorgang (Phase) oder Meilenstein angelegt | falsches Symbol, später falsche Auswertung | Typ in der Zeile auf Aufgabe ändern |
| Aufgaben im Programm statt im Teilprojekt angelegt | Stunden landen später nicht beim Teilprojekt | Rechtsklick → In anderes Projekt verschieben (Move to another project) → Teilprojekt wählen |
| Summenzeile fehlt | Summen anzeigen nicht angehakt | Anzeigeeinstellungen → Summen anzeigen |
| Ansicht in einem Teilprojekt gespeichert | Ansicht zeigt nur dieses Teilprojekt | im Programm erneut speichern |
