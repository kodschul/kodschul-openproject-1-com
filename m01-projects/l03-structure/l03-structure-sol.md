# Lab 1.3 – Lösung: Eigenes Programm mit Teilprojekten

Beispiel mit dem Kürzel „AB“. Der gleiche Stand entsteht per Skript mit `stand.py --kuerzel AB --nach 1.3` ([stand/README.md](../../project/stand/README.md)).

## Aufgabe 1: Programm „Plattform <Kürzel>“ als oberstes Projekt anlegen

| Feld | Wert |
| --- | --- |
| Name | Plattform AB |
| Übergeordnetes Projekt | keines |
| Vorlage | keine (leeres Projekt) |
| Kennung (vom Skript gesetzt) | `plattform-ab` |

Grund: Ohne Enterprise Premium ist das oberste Projekt die Klammer, über die später alle Berichte laufen.

## Aufgabe 2: Teilprojekt „Infrastruktur“ anlegen

| Feld | Wert |
| --- | --- |
| Name | Infrastruktur |
| Übergeordnetes Projekt | Plattform AB |
| Kennung (vom Skript gesetzt) | `infra-ab` |

Grund: Eigenes Team und getrennte Stunden für das Rechenzentrum, deshalb eigenes Projekt.

## Aufgabe 3: Teilprojekt „Self-Service-Portal“ anlegen

| Feld | Wert |
| --- | --- |
| Name | Self-Service-Portal |
| Übergeordnetes Projekt | Plattform AB |
| Kennung (vom Skript gesetzt) | `portal-ab` |

## Aufgabe 4: Module in Teilprojekten und Programm aktivieren

| Modul | Plattform AB | Infrastruktur | Self-Service-Portal |
| --- | --- | --- | --- |
| Arbeitspakete | aktiv | aktiv | aktiv |
| Gantt-Diagramme | aktiv | aktiv | aktiv |
| Boards | aktiv | aktiv | aktiv |
| Wiki | aktiv | aktiv | aktiv |
| Zeit und Kosten | aktiv | aktiv | aktiv |

Weitere Module, die die Administration als Standard aktiviert, dürfen aktiv bleiben.

## Aufgabe 5: Hierarchie in der Projektliste prüfen

```text
Plattform AB
├── Infrastruktur
└── Self-Service-Portal
```

Die Projektliste zeigt die Teilprojekte eingerückt unter dem Programm; die Projektauswahl zeigt denselben Baum.

![Projekt-Hierarchie in der Projektauswahl](https://www.openproject.org/docs/getting-started/projects/openproject_getting_started_project_hierarchy-153f0974.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/projects/), abgerufen am 16.12.2026 · englische Oberfläche, Beispielprojekte statt Plattform AB._

## Häufige Abweichungen

| Abweichung | Grund | Korrektur |
| --- | --- | --- |
| Teilprojekt steht auf oberster Ebene | übergeordnetes Projekt vergessen | `Projekteinstellungen → Information → Projektbeziehungen → Unterprojekt von` (Subproject of) nachtragen |
| Menüpunkt „Gantt-Diagramme“ fehlt | Modul nur in einem Projekt aktiviert | Aufgabe 4 im betroffenen Projekt wiederholen |
| Teilprojekt heißt „Infrastruktur AB“ | Kürzel an den Namen gehängt, um die Kennung frei zu bekommen | zulässig; die Kennung mit Kürzel reicht |
