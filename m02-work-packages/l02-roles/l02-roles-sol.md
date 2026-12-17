# Lab 2.2 – Lösung: Team aufnehmen und Aufgaben verteilen

Fertiger Stand nach diesem Lab; per Skript reproduzierbar mit `--nach 2.2` ([stand/README.md](../../project/stand/README.md)). Personen und Zuweisungen aus dem [Szenario „Plattform 2027“](../../project/szenario-plattform-2027.md).

## Aufgabe 1: Drei Personen als Mitglied in „Infrastruktur“ aufnehmen

Mitgliederliste von „Infrastruktur“:

| Person | Rolle |
| --- | --- |
| eigene Person | Rolle für Projektersteller (meist Projektadmin), aus Lab 1.3 |
| Lena Berger | Mitglied |
| Tom Krause | Mitglied |
| Aylin Demir | Mitglied |
| Nachbarperson (nur zu zweit) | Mitglied |

- Rolle Mitglied, weil alle drei im Teilprojekt arbeiten, Aufgaben übernehmen und später Stunden buchen.

![Mitgliederliste eines Projekts mit Namen und Rollen](https://www.openproject.org/docs/user-guide/members/openproject_user_guide_members_overview-80465f55.png)
_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/members/), abgerufen am 16.12.2026 · englische Oberfläche, Beispieldaten der Dokumentation._

## Aufgabe 2: Dieselben Personen im „Self-Service-Portal“ aufnehmen

- Mitgliederliste wie in Aufgabe 1, jetzt im Teilprojekt „Self-Service-Portal“.
- Eigens nötig, weil Mitgliedschaft je Projekt gilt: Die Aufnahme in „Infrastruktur“ wirkt nicht im Portal.

## Aufgabe 3: Aufgaben nach der Aufgabenliste zuweisen

Liste im Programm (Ansicht „Offene Aufgaben nach Phase“ mit Spalte Zugewiesen):

```text
Titel                                        Projekt              Aufwand   Zugewiesen
Aufbau Rechenzentrum                         Infrastruktur        Σ 88 h    –
  Server-Hardware bestellen                  Infrastruktur          4 h     Lena Berger
  Racks und Netzwerk installieren            Infrastruktur         40 h     Lena Berger
  Virtualisierung einrichten                 Infrastruktur         32 h     Lena Berger
  Sicherheitsabnahme                         Infrastruktur         12 h     Tom Krause
Portal umsetzen                              Self-Service-Portal  Σ 80 h    –
  Anforderungen aufnehmen                    Self-Service-Portal   16 h     Aylin Demir
  Prototyp bauen                             Self-Service-Portal   40 h     Lena Berger
  Anmeldung über zentrales Konto anbinden    Self-Service-Portal   24 h     Aylin Demir
```

| Person | Aufgaben | Aufwand gesamt |
| --- | --- | --- |
| Lena Berger | I1, I2, I3, P2 | 116 h |
| Aylin Demir | P1, P3 | 40 h |
| Tom Krause | I4 | 12 h |

- Lena Berger trägt den größten Teil, in beiden Teilprojekten; diese Verteilung wird in Lab 3.3 ausgeglichen.
- Die Phasen bleiben ohne Person: Gearbeitet und gebucht wird auf den Aufgaben.
- Spalte Zugewiesen nur für die Zuweisung ergänzt: Ansicht geändert, aber nicht gespeichert.
- Speichern über das Disketten-Symbol ist optional.

## Aufgabe 4: Tom Krause im „Self-Service-Portal“ auf Leser stellen und Rollen vergleichen

- Mitgliederliste im Portal: Tom Krause mit der Rolle Leser.
- Rechte im Vergleich (Info-Symbol neben der Rolle oder View permissions), üblicher Zuschnitt:

| Recht | Mitglied | Leser |
| --- | --- | --- |
| Arbeitspakete ansehen | ja | ja |
| Arbeitspakete anlegen und bearbeiten | ja | nein |
| Zeit buchen | ja | nein |
| Mitglieder verwalten | nein | nein |

- Zu zweit: Die Nachbarperson sieht Teilprojekt und Aufgaben, kann aber keinen Status ändern.
- Zu zweit: „+ Erstellen“ fehlt für die Nachbarperson oder ist gesperrt.
- Die genauen Rechte legt die Administration der Instanz fest; die Tabelle zeigt den üblichen Zuschnitt.

## Aufgabe 5: Tom Krause wieder auf Mitglied stellen

- Mitgliederliste im Portal: Lena Berger, Tom Krause, Aylin Demir mit der Rolle Mitglied, wie nach Aufgabe 2.
- Grund: In Lab 3.3 übernimmt Tom Krause „Prototyp bauen“ im Portal; als Leser wäre das nicht möglich.

## Häufige Abweichungen

| Abweichung | Wirkung | Korrektur |
| --- | --- | --- |
| Personen nur im Programm aufgenommen | im Teilprojekt nicht zuweisbar | in beiden Teilprojekten aufnehmen |
| Rolle Leser statt Mitglied gewählt | Person nicht zuweisbar oder kann nichts ändern | Rollen verwalten (Manage roles) → Mitglied |
| Phase einer Person zugewiesen | Person erscheint doppelt verplant, Stunden landen später auf der falschen Ebene | Zuweisung der Phase leeren |
| Tom Krause nach Aufgabe 4 nicht zurückgestellt | Lab 3.3 kann ihm keine Portal-Aufgabe geben | Aufgabe 5 nachholen |
