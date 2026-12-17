# Lab 3.2: Abhängigkeiten und automatische Terminplanung

**Leitfragen:**

<details>
<summary>Eine Lieferung kommt eine Woche später: wie viele Termine im Excel-Plan müssen von Hand angepasst werden?</summary>

Alle Nachfolger bis zum Go-Live, jede Zeile einzeln; Fehler sind programmiert. Mit verketteten Arbeitspaketen verschiebt OpenProject die Kette selbst.

</details>

<details>
<summary>Welche Termine dürfen sich nie automatisch verschieben?</summary>

Fest zugesagte Termine, z. B. eine Abnahme mit dem Auftraggeber. Sie bleiben in manueller Terminplanung und werden nur bewusst geändert.

</details>

- Eine Beziehung verbindet zwei Arbeitspakete. Nur zwei Arten wirken auf Termine: Vorgänger/Nachfolger und Eltern/Kind.
- Verschoben wird nur, was auf automatische Terminplanung steht. Standard ist manuell.

## Steckbrief Beziehungen und automatische Planung

| Frage | Antwort |
| --- | --- |
| Was ist es? | Eine Beziehung verbindet zwei Arbeitspakete. Bei Vorgänger und Nachfolger verschiebt sich der Nachfolger mit, sobald er automatisch geplant ist. |
| Wann einsetzen? | Wenn Aufgaben aufeinander aufbauen und sich etwas verzögern kann. Fest zugesagte Termine bleiben manuell, damit sie nicht wandern. |
| Typische Einsätze | Lieferkette bis zum Go-Live, Aufbau vor Test, Abnahme nach Umsetzung, Puffer für Lieferzeiten über den Abstand. |
| So funktioniert es | Arbeitspaket öffnen → Reiter Beziehungen → + Beziehung → Vorgänger. Danach im Datum des Nachfolgers „Automatisch“ wählen: Er beginnt am Arbeitstag nach dem Ende des Vorgängers. |
| Alternativen | MS Project (Ende-Anfang-Beziehungen, aber eine Datei bei einer Person), Excel (jede Zeile von Hand nachziehen), Jira Plans (ab Premium). |
| Best Practices | Nachfolger automatisch, Zusagen manuell planen. Wartezeiten als Abstand statt als Handdatum eintragen. „Blockiert“ und „Verwandt“ verschieben keine Termine. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Beziehung | Verbindung zwischen zwei Arbeitspaketen, angelegt im Reiter „Beziehungen“ des Arbeitspakets. |
| Vorgänger / Nachfolger | Der Nachfolger beginnt erst nach dem Ende des Vorgängers; entspricht der Ende-Anfang-Beziehung (EA) aus Microsoft Project (MS Project). |
| Manuelle Terminplanung | Start und Ende sind frei wählbar; Beziehungen verschieben nichts. Standard für neue Arbeitspakete seit Version 15.4 (März 2025); Arbeitspakete mit Kindern, z. B. Phasen, stehen standardmäßig auf automatisch. |
| Automatische Terminplanung | Der Start ergibt sich aus dem Vorgänger (oder bei einer Phase aus den Kindern) und lässt sich nicht von Hand eingeben. |
| Abstand (Lag) | Puffer zwischen Vorgänger und Nachfolger in Arbeitstagen, Standard 0, auch negativ möglich. |
| Baseline-Vergleich | Vergleich des aktuellen Plans mit dem Stand zu einem früheren Zeitpunkt (Baseline = eingefrorener Planstand, wie der Basisplan in MS Project). |
| Kritischer Pfad | längste Kette abhängiger Arbeitspakete; sie bestimmt das früheste Projektende. |

## Beziehungen zwischen Arbeitspaketen

| Beziehung (englische Oberfläche) | Bedeutung | Wirkt auf Termine |
| --- | --- | --- |
| Vorgänger / Nachfolger (Predecessor (before) / Successor (after)) | B beginnt nach dem Ende von A | ja, bei automatischer Planung |
| Eltern / Kind (Parent / Child) | Phase und ihre Aufgaben (Lab 2.1) | ja, die Phase umfasst alle Kinder |
| Blockiert (Blocks / Blocked by) | B kann erst geschlossen werden, wenn A erledigt ist | nein, nur Status |
| Verwandt mit (Related to) | thematischer Bezug | nein |
| Dupliziert (Duplicates) | dieselbe Sache zweimal erfasst | nein |

Ein Verweis wie `#123` im Beschreibungstext ist nur ein Link, keine Beziehung.

![Reiter Beziehungen mit Auswahl der Beziehungsart](https://www.openproject.org/docs/user-guide/work-packages/work-package-relations-hierarchies/openproject_user_guide_wp_add_relations_form-09d530d9.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-relations-hierarchies/), abgerufen am 16.12.2026 · englische Oberfläche._

Anlegen: Arbeitspaket öffnen → Reiter Beziehungen → + Beziehung → Vorgänger → anderes Arbeitspaket suchen → Speichern. Im Gantt geht es auch per Rechtsklick auf den Balken (Add predecessor / Add successor; deutsche Beschriftung in der Instanz prüfen).

## Manuelle und automatische Terminplanung

| | Manuell (Standard) | Automatisch |
| --- | --- | --- |
| Start | frei wählbar | Arbeitstag nach dem Ende des Vorgängers (plus Abstand) |
| Verfügbar | immer | nur mit Vorgänger oder Kindern |
| Vorgänger wird länger | nichts passiert | Start und Ende rutschen mit |
| Dauer | frei | frei, das Ende folgt der Dauer |

Umschalten: Datum im Arbeitspaket anklicken → Schalter Manuell / Automatisch in der Datumsauswahl. Danach meldet ein Hinweis, dass Vorgänger oder Kinder die Termine bestimmen.

![Datumsauswahl mit Umschalter zwischen manueller und automatischer Planung](https://www.openproject.org/docs/user-guide/gantt-chart/scheduling/openproject_user_guide_gantt_chart_scheduling_mode_switch-04dd26c6.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/gantt-chart/scheduling/), abgerufen am 16.12.2026 · englische Oberfläche._

Puffer zwischen zwei Paketen, z. B. zwei Tage Lieferzeit, trägt der Abstand (Lag) in der Beziehung: Er zählt nur Arbeitstage.

![Beziehung im Reiter Beziehungen mit bearbeitbarem Abstand (Lag)](https://www.openproject.org/docs/user-guide/work-packages/work-package-relations-hierarchies/openproject_user_guide_relations_tab_edit_lag-b12f0278.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-relations-hierarchies/), abgerufen am 16.12.2026 · englische Oberfläche._

## Überschreitung in einer Terminkette

Wird ein Vorgänger länger, schiebt er jeden automatisch geplanten Nachfolger und darüber die ganze Kette bis zum Meilenstein:

```mermaid
flowchart LR
  A["Hardware<br/>3 → 8 Tage"] --> B["Netzwerk<br/>startet 5 Tage später"] --> C["Virtualisierung<br/>rutscht mit"] --> D["Abnahme<br/>rutscht mit"] --> E["Go-Live<br/>neues Datum"]
```

![Abhängigkeiten als Pfeile zwischen Balken im Gantt-Diagramm](https://www.openproject.org/docs/user-guide/gantt-chart/gantt-chart-a9fd5943.gif)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/gantt-chart/), abgerufen am 16.12.2026 · englische Oberfläche, Animation, älterer Oberflächenstand._

- Fest zugesagte Termine bleiben manuell; dann verschiebt sie keine Verzögerung, und die Projektleitung entscheidet bewusst.
- Eine eigene Anzeige des kritischen Pfads ist in der Dokumentation nicht beschrieben (Stand 16.12.2026); die Wirkung einer Verzögerung zeigt die verschobene Kette.

## Plan gegen Ist mit dem Baseline-Vergleich

Der Baseline-Vergleich zeigt in der Arbeitspaketliste, was sich seit einem Zeitpunkt geändert hat, z. B. alte und neue Termine nebeneinander. Damit lässt sich im Statusbericht belegen, welche Termine seit der letzten Freigabe gerutscht sind. Aufruf über die Schaltfläche „Baseline“ über der Arbeitspaketliste (deutsche Beschriftung in der Instanz prüfen). Vergleich mit einem frei gewählten Datum: Enterprise Basic (kostenpflichtige Stufe der Enterprise-Edition); der Vergleich mit „gestern“ auch in der kostenlosen Community-Edition. Stand 16.12.2026, in der Instanz prüfen.

![Baseline-Vergleich: geänderte Werte in der Arbeitspaketliste markiert](https://www.openproject.org/docs/user-guide/work-packages/baseline-comparison/13-0_Baseline_table-f684d689.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/baseline-comparison/), abgerufen am 16.12.2026 · englische Oberfläche, Version 13.0 (2023)._

## Für Jira- und MS-Project-Erfahrene

| Bisher | In OpenProject |
| --- | --- |
| Anordnungsbeziehung Ende-Anfang (EA) in MS Project | Vorgänger / Nachfolger |
| Jira (Aufgabenverwaltung von Atlassian) Issue Links: blocks, relates, duplicates | Blockiert, Verwandt mit, Dupliziert; verschieben keine Termine |
| Jira Timeline / Plans | Gantt mit Beziehungen und automatischer Terminplanung |
| Termine einer Kette von Hand nachziehen (Excel) | Kette einmal verknüpfen, Nachfolger auf „Automatisch“ |

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Nachfolger bewegt sich nicht | Nachfolger steht auf manuell | Datum anklicken → Automatisch |
| Schalter „Automatisch“ fehlt oder ist gesperrt | Arbeitspaket hat keinen Vorgänger | zuerst die Beziehung anlegen |
| Start des Nachfolgers lässt sich nicht eintippen | automatische Planung bestimmt den Start | Abstand in der Beziehung setzen oder auf manuell zurückstellen |
| Kette verschiebt nichts, obwohl verknüpft | „Blockiert“ statt „Vorgänger“ gewählt | Beziehung löschen, als Vorgänger neu anlegen |
| Go-Live landet vor der Abnahme | Richtung vertauscht: Nachfolger statt Vorgänger | Beziehung löschen, im späteren Paket den früheren als Vorgänger setzen |
| Beziehung lässt sich nicht anlegen | Rolle ohne Recht, Beziehungen zu verwalten (z. B. Leser) oder die Beziehung würde einen Kreis bilden | Rolle beim Projektadmin prüfen lassen; Kette nur in eine Richtung bauen |
| Baseline mit frei gewähltem Datum fehlt | Enterprise-Funktion | ohne Lizenz nur der Vergleich mit dem Vortag (in der Instanz prüfen) |

## Fazit

- Vorgänger/Nachfolger plus automatische Planung ersetzen das Nachziehen von Hand.
- Standard ist manuell; automatisch geht nur mit Vorgänger oder Kindern.
- Abstände und Dauer zählen Arbeitstage.

In der Übung entsteht die Terminkette der Infrastruktur, und eine Lieferverzögerung zeigt, wohin der Go-Live rutscht.
