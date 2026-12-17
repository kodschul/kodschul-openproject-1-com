# Lab 4.1 – Übung: Zwei Boards, zwei Wirkungen

**Ändert das Programm „Plattform <Kürzel>“?** Ja — zwei Boards kommen dazu, ein Arbeitspaket in „Infrastruktur“ wechselt den Status.

## Ausgangslage

Die Programmleitung will alle Teilprojekte auf einen Blick sehen, das Team „Infrastruktur“ braucht ein Board für das tägliche Stand-up (kurzes tägliches Treffen, meist 15 Minuten).

- Eigenes Programm „Plattform <Kürzel>“ im Stand nach Lab 3.3: Teilprojekte „Infrastruktur“ und „Self-Service-Portal“ mit Phasen und Aufgaben aus dem [Szenario](../../project/szenario-plattform-2027.md), Modul Boards aktiviert (Lab 1.3).
- Alle Aufgaben stehen noch im Status „Neu“.
- Nötig ist eine Rolle mit dem Recht, Boards zu verwalten, z. B. Projektadmin aus Lab 2.2; als Leser fehlt „+ Board“.
- Die Screenshots zeigen die englische Oberfläche der OpenProject-Dokumentation; englische Beschriftungen stehen in Klammern (deutsche Beschriftung in der Instanz prüfen).

## Aufgaben

### Aufgabe 1: Unterprojekt-Board „Programmsicht“ im Programm anlegen

1. Wechsle über die Projektauswahl in das Programm „Plattform <Kürzel>“.
2. Klicke im Projektmenü auf **Boards**.
3. Klicke **+ Board**.
4. Gib den Titel „Programmsicht“ ein.
5. Wähle den Board-Typ **Unterprojekt** (Subproject).
6. Klicke **Erstellen** (Create).

![Boards-Modul mit dem Button „+ Board“ oben rechts und unten in der Seitenleiste](https://www.openproject.org/docs/user-guide/agile-boards/create-a-new-board-in-the-boards-module-56dce9ae.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/agile-boards/), abgerufen am 16.12.2026 · englische Oberfläche._

![Dialog „Create new board“ mit Titel und Board-Typ](https://www.openproject.org/docs/user-guide/agile-boards/choose-board-type-a0fb43e9.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/agile-boards/), abgerufen am 16.12.2026 · englische Oberfläche._

### Aufgabe 2: Spalten „Infrastruktur“ und „Self-Service-Portal“ ergänzen

1. Klicke im Board „Programmsicht“ rechts oben auf **+ Liste** (Add list).
2. Wähle „Infrastruktur“.
3. Wiederhole die Schritte 1 und 2 für „Self-Service-Portal“.
4. Sieh die Karten an, ohne sie zwischen den Spalten zu verschieben.

![Unterprojekt-Board mit einer Spalte je Teilprojekt und dem Plus für eine weitere Liste rechts oben](https://www.openproject.org/docs/user-guide/agile-boards/create-subproject-board-53888d31.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/agile-boards/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Eine Karte in die andere Spalte ziehen hängt das Arbeitspaket in das andere Teilprojekt um.

### Aufgabe 3: Status-Board „Stand-up Infrastruktur“ im Teilprojekt anlegen

1. Wechsle über die Projektauswahl in das Teilprojekt „Infrastruktur“.
2. Klicke im Projektmenü auf **Boards**.
3. Klicke **+ Board**.
4. Gib den Titel „Stand-up Infrastruktur“ ein.
5. Wähle den Board-Typ **Kanban**.
6. Klicke **Erstellen** (Create).
7. Klicke **+ Liste** (Add list) → **In Bearbeitung**.

Hinweis: Die Spalte „Neu“ legt OpenProject beim Status-Board selbst an.

Hinweis: Heißt der Typ in der deutschen Oberfläche anders (z. B. „Status“), den Typ mit einer Spalte je Status wählen.

### Aufgabe 4: Karte „Server-Hardware bestellen“ nach „In Bearbeitung“ ziehen

1. Halte die Karte „Server-Hardware bestellen“ in der Spalte „Neu“ mit der Maustaste fest.
2. Ziehe sie in die Spalte „In Bearbeitung“.
3. Lass die Maustaste los.

![Status-Board mit Karten in den Spalten New, Specified, In progress und Scheduled](https://www.openproject.org/docs/user-guide/agile-boards/openproject_userguide_boards_kanban-5c74ecc4.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/agile-boards/), abgerufen am 16.12.2026 · englische Oberfläche._

### Aufgabe 5: Status und Verlauf im Arbeitspaket prüfen

1. Klicke die Karte „Server-Hardware bestellen“ an.
2. Prüfe in der Detailansicht das Feld **Status**.
3. Öffne den Reiter **Aktivität** (Activity).

Hinweis: Der Reiter „Aktivität“ ist der Änderungsverlauf des Arbeitspakets.

## Checkpoint

- Das Programm hat ein Board „Programmsicht“ mit den Spalten „Infrastruktur“ und „Self-Service-Portal“.
- Das Teilprojekt „Infrastruktur“ hat ein Board „Stand-up Infrastruktur“ mit den Spalten „Neu“ und „In Bearbeitung“.
- „Server-Hardware bestellen“ steht in der Spalte „In Bearbeitung“.

## Abschlusskriterien

- Im Arbeitspaket „Server-Hardware bestellen“ steht der Status „In Bearbeitung“.
- Der Reiter „Aktivität“ zeigt die Statusänderung von „Neu“ zu „In Bearbeitung“ mit eigenem Namen und Uhrzeit.
- Alle Arbeitspakete stehen noch in ihrem ursprünglichen Teilprojekt.

## Fallback

Fehlt der Stand nach Lab 3.3, legt das Skript ihn unter einem neuen Kürzel an. Nötig ist ein API-Token (Zugangsschlüssel für die API, Application Programming Interface = Programmierschnittstelle); Anleitung: [stand/README.md](../../project/stand/README.md).

```bash
python3 stand.py --url https://openproject.example --token "$TOKEN" --kuerzel AB2 --nach 3.3
```

Boards legt das Skript nicht an; die Aufgaben 1 bis 5 laufen danach im Programm „Plattform AB2“. Bietet die Instanz nur den Board-Typ „Basic“ (Community-Edition vor 17.3), Aufgabe 3 als Basis-Board mit den Spalten „Neu“ und „In Bearbeitung“ anlegen und in Aufgabe 5 beobachten, dass sich der Status nicht ändert.

## Wenn etwas fehlt

| Problem | Lösung |
| --- | --- |
| Karte springt zurück | Der Workflow verbietet den Wechsel für die eigene Rolle; die Administration fragen |
| Karte wieder nach „Neu“ bringen | Karte zurück in die Spalte „Neu“ ziehen |
