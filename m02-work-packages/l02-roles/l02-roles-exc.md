# Lab 2.2 – Übung: Team aufnehmen und Aufgaben verteilen

**Ändert die Nordwind-Projektbasis?** Ja — drei Mitglieder in beiden Teilprojekten, alle Aufgaben zugewiesen; Lab 3.3 baut auf dieser Verteilung auf.

## Ausgangslage

Für Nordwind arbeiten Lena Berger, Tom Krause und Aylin Demir. Die drei Personen sind erfunden und als Benutzerkonten auf der Schulungsinstanz angelegt. Die Phasen und Aufgaben aus Lab 2.1 stehen in beiden Teilprojekten.

- Material: [Szenario „Plattform 2027“](../../project/szenario-plattform-2027.md), Abschnitte „Personen“ und Spalte „Zugewiesen (ab Lab 2.2)“ der Aufgabenlisten.
- Die Übung funktioniert allein mit den drei fiktiven Personen. Zu zweit kommt die Person am Nachbarplatz dazu (Schritte „Zu zweit“); so lässt sich die Wirkung der Rolle Leser auch aus deren Sicht sehen.
- Die Bilder stammen aus der OpenProject-Dokumentation und zeigen die englische Oberfläche mit Beispieldaten. Beschriftungen, die nur englisch angegeben sind, heißen in der deutschen Oberfläche ähnlich (deutsche Beschriftung in der Instanz prüfen).

## Aufgaben

### Aufgabe 1: Drei Personen als Mitglied in „Infrastruktur“ aufnehmen

1. Öffne **Projektauswahl → Plattform <Kürzel> → Infrastruktur**.
2. Klicke im Projektmenü auf **Mitglieder** (Members).
3. Klicke **+ Mitglied** (+ Member).
4. Tippe im Suchfeld `Lena` und wähle **Lena Berger**.
5. Wähle ebenso **Tom Krause** und **Aylin Demir**.
6. Wähle unter „Assign role to new members“ die Rolle **Mitglied** (Member).
7. Klicke **Hinzufügen** (Add).
8. Zu zweit: Nimm zusätzlich die Person am Nachbarplatz mit der Rolle **Mitglied** auf.

![Dialog zum Hinzufügen eines vorhandenen Benutzers mit Suchfeld, Rollenauswahl, View permissions und Add](https://www.openproject.org/docs/getting-started/invite-members/openproject_getting_started_add_existing_user_as_member-06828270.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/invite-members/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Die Mitgliederliste zeigt Lena Berger, Tom Krause und Aylin Demir mit der Rolle Mitglied.

Hinweis: Person nicht gefunden oder **+ Mitglied** fehlt: siehe „Wenn etwas fehlt“ am Ende.

### Aufgabe 2: Dieselben Personen im „Self-Service-Portal“ aufnehmen

1. Öffne **Projektauswahl → Plattform <Kürzel> → Self-Service-Portal**.
2. Wiederhole die Schritte 2–7 aus Aufgabe 1.
3. Zu zweit: Nimm auch hier die Nachbarperson als **Mitglied** auf.

Ergebnis: Dieselben drei Personen sind im Portal Mitglied.

### Aufgabe 3: Aufgaben nach der Aufgabenliste zuweisen

| Nr. | Teilprojekt | Aufgabe | Zugewiesen |
| --- | --- | --- | --- |
| I1 | Infrastruktur | Server-Hardware bestellen | Lena Berger |
| I2 | Infrastruktur | Racks und Netzwerk installieren | Lena Berger |
| I3 | Infrastruktur | Virtualisierung einrichten | Lena Berger |
| I4 | Infrastruktur | Sicherheitsabnahme | Tom Krause |
| P1 | Self-Service-Portal | Anforderungen aufnehmen | Aylin Demir |
| P2 | Self-Service-Portal | Prototyp bauen | Lena Berger |
| P3 | Self-Service-Portal | Anmeldung über zentrales Konto anbinden | Aylin Demir |

1. Öffne in „Infrastruktur“ die **Arbeitspakete**.
2. Klicke auf die Zeile von I1 (Details rechts).
3. Klicke auf das Feld **Zugewiesen** (Assignee) und wähle die Person laut Tabelle.
4. Wiederhole Schritte 2–3 für I2 bis I4.
5. Wiederhole Schritte 1–4 im „Self-Service-Portal“ für P1 bis P3.

![Arbeitspaket in der geteilten Ansicht mit dem Feld Assignee](https://www.openproject.org/docs/user-guide/work-packages/work-package-views/openproject-user-guide-work-packages-split-screen-view-22df10af.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/work-package-views/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Alle sieben Aufgaben haben eine Person; die Phasen bleiben ohne Person.

Hinweis: Schneller: In „Offene Aufgaben nach Phase“ (Lab 2.1) Spalte **Zugewiesen** ergänzen (`⋯ → Ansicht konfigurieren → Spalten`), dann direkt in die Zellen klicken.

### Aufgabe 4: Tom Krause im „Self-Service-Portal“ auf Leser stellen und Rollen vergleichen

1. Öffne in „Self-Service-Portal“ die **Mitglieder**.
2. Klicke **⋯** neben Tom Krause → **Rollen verwalten** (Manage roles).
3. Entferne die Rolle **Mitglied**.
4. Wähle **Leser** (Reader) und klicke **Ändern** (Change).
5. Öffne die Rechte der Rolle **Mitglied** über das Info-Symbol neben der Rolle.
6. Öffne ebenso die Rechte von **Leser**; vergleiche „Arbeitspakete bearbeiten“ und „Zeit buchen“.
7. Zu zweit: Stelle die Nachbarperson im „Self-Service-Portal“ ebenso auf **Leser**.
8. Zu zweit, Nachbarperson: Öffne „Self-Service-Portal“ über die Projektauswahl.
9. Zu zweit, Nachbarperson: Versuche, den Status einer Aufgabe zu ändern.
10. Zu zweit, Nachbarperson: Versuche, ein Arbeitspaket anzulegen.

![Mitgliederliste mit Dialog Manage roles](https://www.openproject.org/docs/user-guide/members/openproject_user_guide_members_manage_roles-673056c3.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/members/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Mitglied darf Arbeitspakete anlegen, bearbeiten und Zeit buchen; Leser darf nur ansehen (üblicher Zuschnitt).

Hinweis: Tom Krause hat im Portal keine Aufgabe; die Änderung stört dort nichts.

Hinweis: Rechte zeigt auch **View permissions** im Dialog **+ Mitglied**; den Zuschnitt stellt die Administration ein.

### Aufgabe 5: Tom Krause wieder auf Mitglied stellen

1. Öffne in „Self-Service-Portal“ die **Mitglieder**.
2. Klicke **⋯** neben Tom Krause → **Rollen verwalten** (Manage roles).
3. Entferne die Rolle **Leser**.
4. Wähle **Mitglied** (Member) und klicke **Ändern** (Change).

Ergebnis: Tom Krause ist im Portal wieder Mitglied; Lab 3.3 braucht das für seine Portal-Aufgabe.

Hinweis: Zu zweit: Die Nachbarperson darf Leser bleiben; kein späteres Lab braucht sie.

## Checkpoint

- Die Mitgliederliste beider Teilprojekte zeigt Lena Berger, Tom Krause und Aylin Demir mit der Rolle Mitglied, dazu die eigene Person (Rolle aus dem Anlegen des Projekts).
- Alle sieben Aufgaben haben eine Person im Feld „Zugewiesen“; Lena Berger hat vier (116 h), Aylin Demir zwei (40 h), Tom Krause eine (12 h).
- Während Tom Krause Leser war, zeigte die Mitgliederliste im Portal die Rolle Leser.
- Zu zweit: Als Leser ließ sich in der Aufgabe nichts ändern und kein Arbeitspaket anlegen.

## Abschlusskriterien

- Drei Mitglieder (zu zweit: vier) in beiden Teilprojekten.
- Aufgaben nach der Aufgabenliste zugewiesen.
- Unterschied zwischen Mitglied und Leser an den Rechten der Rollen gesehen; Tom Krause ist wieder Mitglied.

## Fallback

Fehlen die Aufgaben aus Lab 2.1 oder ist der Stand durcheinander geraten, erzeugt das Skript `stand.py` den Stand per API (Application Programming Interface, Programmierschnittstelle, über die andere Programme OpenProject lesen und schreiben; Zugang über ein persönliches API-Token):

- Startstand dieses Labs: `--nach 2.1` (Phasen und Aufgaben mit Aufwand, ohne Mitglieder).
- Fertiger Stand dieses Labs: `--nach 2.2` (die drei Personen als Mitglied in beiden Teilprojekten, Aufgaben zugewiesen).
- Das Skript legt ein neues Programm an; existiert „Plattform <Kürzel>“ schon, wähle ein anderes Kürzel (z. B. `AB2`).
- Die drei Personen müssen auf der Instanz existieren; sonst legt die Administration sie einmalig mit `--personen` an.
- Aufruf, API-Token und Voraussetzungen: [stand/README.md](../../project/stand/README.md).

Einschränkung: Die Nachbarperson und der Rollentausch aus Aufgabe 4 sind nicht Teil des Skripts.

## Wenn etwas fehlt

| Problem | Lösung |
| --- | --- |
| Suche findet eine Person nicht | Das Konto der Person ist auf der Instanz nicht angelegt: Administration fragen (einmalig per Skript `--personen`, siehe Fallback) |
| Menüpunkt **Mitglieder** oder Button **+ Mitglied** fehlt | Die eigene Rolle darf keine Mitglieder verwalten; wer das Projekt angelegt hat, ist normalerweise Projektadmin und hat dieses Recht |
