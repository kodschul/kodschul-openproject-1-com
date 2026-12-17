# Lab 3.3 – Übung: Überlastung finden und ausgleichen

**Ändert die Nordwind-Projektbasis?** Ja — „Prototyp bauen“ wechselt die Person; die Zeiterfassung in Modul 5 baut auf dieser Verteilung auf.

## Ausgangslage

Lena Berger meldet, dass sie im Januar nicht alles schafft. Im Programm „Plattform <Kürzel>“ sind alle Aufgaben beider Teilprojekte mit Aufwand, Terminen und Personen geplant (Lab 2.1 bis 3.2; die Portal-Termine aus Lab 3.1, Aufgabe 6). Wie viel auf wen entfällt, steht bisher nirgends zusammen.

- Ausgangswerte: Lena Berger 116 h, Aylin Demir 40 h, Tom Krause 12 h (Zuweisung aus Lab 2.2).
- Fehlen die Termine im „Self-Service-Portal“, zuerst Lab 3.1, Aufgabe 6 nachholen; sonst zeigt das Gantt in Aufgabe 4 keine Überschneidung.
- Ändern lassen sich Zuweisungen nur mit der Rolle Mitglied oder Projektadmin (Lab 2.2).

Die Personen und ihre Rollen stehen in [szenario-plattform-2027.md](../../project/szenario-plattform-2027.md): Lena Berger (Systemtechnik, in beiden Teilprojekten), Tom Krause (Sicherheit und Entwicklung), Aylin Demir (Fachkonzept). Alle drei sind fiktive Konten auf der Schulungsinstanz.

## Aufgaben

### Aufgabe 1: Arbeitspaketliste im Programm mit Unterprojekten öffnen

1. Wechsle in das Programm „Plattform <Kürzel>“.
2. Klicke im Projektmenü auf **Arbeitspakete**.
3. Klicke **Projekte einbeziehen** (Include projects).
4. Setze den Haken **Alle Unterprojekte einbeziehen** (Include all sub-projects).

Ergebnis: Die Liste zeigt die Arbeitspakete aus „Infrastruktur“ und „Self-Service-Portal“ zusammen.

Hinweis: Deutsche Beschriftung in der Instanz prüfen.

### Aufgabe 2: Liste nach zugewiesener Person gruppieren

1. Klicke **⋯** → **Anzeigeeinstellungen** (Configure view → Display settings).
2. Wähle bei **Gruppieren nach** (Group by) den Eintrag **Zugewiesen**.
3. Klicke **Anwenden**.

![Dialog der Anzeigeeinstellungen mit Gruppierung und Summen](https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/openproject_user_guide_wp_table_display_settings-c49ea5a6.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/), abgerufen am 16.12.2026 · englische Oberfläche._

### Aufgabe 3: Summen je Person einblenden

1. Klicke **⋯** → **Anzeigeeinstellungen**.
2. Setze den Haken **Summen anzeigen** (Display sums).
3. Klicke **Anwenden**.

![Arbeitspaketliste mit Summenzeile](https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/openproject_user_guide_wp_table_display_sums-28a52c63.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-table-configuration/), abgerufen am 16.12.2026 · englische Oberfläche, Oberflächenstand 2024/25._

Ergebnis: Unter jeder Person steht ihr Aufwand addiert.

### Aufgabe 4: Überlastete Person finden

1. Vergleiche die Summen der drei Personen.
2. Klicke im Programm im Projektmenü auf **Gantt-Diagramme**.
3. Beziehe die Unterprojekte ein (Schritte 3 und 4 aus Aufgabe 1).
4. Gruppiere nach **Zugewiesen** (Schritte aus Aufgabe 2).
5. Suche die Person, deren Aufgaben gleichzeitig laufen.

Hinweis: Stunden pro Tag = Aufwand ÷ Arbeitstage, z. B. P2 „Prototyp bauen“: 40 h ÷ 10 = 4 h pro Tag.

Hinweis: Annahme 8 Stunden pro Arbeitstag für alle Aufgaben einer Person zusammen.

Ergebnis: Lena Berger hat vom 25.01. bis 05.02.2027 zwei Aufgaben gleichzeitig (I2 oder I3 in „Infrastruktur“, P2 im „Self-Service-Portal“).

### Aufgabe 5: „Prototyp bauen“ an Tom Krause übergeben

1. Öffne das Arbeitspaket „Prototyp bauen“ (P2).
2. Wähle im Feld **Zugewiesen** „Tom Krause“.
3. Klicke **Speichern**.
4. Prüfe die Summen in der gruppierten Liste erneut.

![Arbeitspaket in der geteilten Ansicht mit den Feldern rechts](https://www.openproject.org/docs/user-guide/work-packages/work-package-views/openproject-user-guide-work-packages-split-screen-view-22df10af.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-views/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Lena Berger 116 → 76 h, Tom Krause 12 → 52 h, Aylin Demir bleibt bei 40 h.

## Checkpoint

- Die Liste zeigt je Person einen Block mit Summe, dazu einen Block ohne Zuweisung (Phasen und Meilensteine).
- Eine Person trägt vor dem Umverteilen deutlich mehr Aufwand als die anderen zusammen.
- Nach dem Umverteilen steht „Prototyp bauen“ im Block von Tom Krause: Lena Berger 76 h, Tom Krause 52 h, Aylin Demir 40 h.

## Abschlusskriterien

- Die überlastete Person und die parallel laufenden Aufgaben sind benannt.
- „Prototyp bauen“ ist Tom Krause zugewiesen; Termine und Aufwand sind unverändert.
- Die Summen vor und nach dem Umverteilen sind verglichen (116 h → 76 h bei Lena Berger).

## Fallback

Fehlt der Stand aus Lab 3.2, lässt er sich per Skript nachziehen: `python3 stand.py … --kuerzel <neues Kürzel> --nach 3.2` (Startstand dieses Labs, ohne die Verlängerung aus Lab 3.2; die Termine von Lena überlappen trotzdem) oder `--nach 3.3` (fertiger Stand, „Prototyp bauen“ bei Tom Krause). Das Skript legt ein neues Programm unter einem neuen Kürzel an und braucht ein API-Token (persönlicher Zugangsschlüssel für die API, die Programmierschnittstelle der Instanz). Anleitung: [stand/README.md](../../project/stand/README.md).

Ohne Enterprise-Lizenz zeigen Teamplaner und Ressourcenmanagement nur die Bilder aus der Theorie; die Übung braucht sie nicht.

## Wenn etwas fehlt

| Problem | Lösung |
| --- | --- |
| Spalte Aufwand fehlt in der Liste | Über **⋯** → **Anzeigeeinstellungen** → Reiter **Spalten** ergänzen |
| Zurück zum alten Stand | Feld **Zugewiesen** von „Prototyp bauen“ wieder auf Lena Berger setzen |
