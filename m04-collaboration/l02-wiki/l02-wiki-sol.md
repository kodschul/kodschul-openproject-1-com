# Lab 4.2 – Lösung: Anforderungsseite mit Live-Status

Fertiger Stand: Im Teilprojekt „Self-Service-Portal“ liegt die Wiki-Seite „Anforderungen Portal“ mit drei Verweisen und einer eingebetteten Tabelle; „Prototyp bauen“ verlinkt zurück auf die Seite.

## Platzhalter-IDs

Die IDs unten sind Beispiele. Jede Instanz vergibt eigene Nummern; die echten IDs stehen in der Arbeitspaketliste des Teilprojekts in der Spalte „ID“.

| Szenario | Arbeitspaket | ID im Beispiel |
| --- | --- | --- |
| P1 | Anforderungen aufnehmen | `41` |
| P2 | Prototyp bauen | `42` |
| P3 | Anmeldung über zentrales Konto anbinden | `43` |

## Aufgabe 1: Wiki-Seite „Anforderungen Portal“ anlegen

| Feld | Wert |
| --- | --- |
| Projekt | Self-Service-Portal |
| Titel | Anforderungen Portal |
| Übergeordnete Seite | keine |

Die Seite liegt im Teilprojekt, weil dort die umsetzenden Arbeitspakete und das Team sind.

## Aufgabe 2: Anforderungen mit Verweisen auf die Arbeitspakete schreiben

Vollständiger Text der Seite, so wie er im Editor eingegeben wird (Überschriften optional über die Formatauswahl links in der Werkzeugleiste):

```markdown
Anforderungen des Fachbereichs an das Self-Service-Portal. Der Umsetzungsstand kommt live aus den Arbeitspaketen.

## Anforderungen

1. Die Anforderungen des Fachbereichs sind aufgenommen und abgestimmt. ###41
2. Ein klickbarer Prototyp zeigt den Aufbau des Portals. ###42
3. Die Anmeldung läuft über das zentrale Konto. ###43

## Offene Aufgaben im Portal

[Makro Arbeitspaket-Tabelle, siehe Aufgabe 3]
```

- `###41`, `###42`, `###43` durch die echten IDs ersetzen; am einfachsten `###` tippen, den Titel weiterschreiben und den Vorschlag wählen.
- `###` statt `##`, weil der Fachbereich den Status sehen will; `##41` zeigt nur Typ, Nummer und Titel.
- `## Anforderungen` mit Leerzeichen ist eine Überschrift, `###41` ohne Leerzeichen ein Verweis.
- Die letzte Zeile ist kein Text zum Tippen, sondern steht für das Makro aus Aufgabe 3.

## Aufgabe 3: Arbeitspaket-Tabelle mit den offenen Aufgaben einbetten

| Einstellung | Wert |
| --- | --- |
| Makro | Arbeitspaket-Tabelle einbetten (Embed work package table) |
| Filter | Status: offen · Typ: Aufgabe |
| Spalten | Standard der Instanz, z. B. ID, Titel, Typ, Status, Zugewiesen |

Der Filter Typ „Aufgabe“ blendet Phase „Portal umsetzen“ und Meilenstein „Go-Live Portal“ aus, damit nur die umsetzenden Pakete erscheinen.

## Aufgabe 4: Seite speichern und Anzeige prüfen

So sieht die gespeicherte Seite aus (Status im Stand nach Lab 4.1):

| Zeile | Anzeige |
| --- | --- |
| Anforderung 1 | … abgestimmt. ● Neu AUFGABE #41: Anforderungen aufnehmen |
| Anforderung 2 | … Aufbau des Portals. ● Neu AUFGABE #42: Prototyp bauen |
| Anforderung 3 | … zentrale Konto. ● Neu AUFGABE #43: Anmeldung über zentrales Konto anbinden |

Typname und Schreibweise folgen der Instanz; bei Arbeitspaketen mit Termin zeigt OpenProject je nach Version zusätzlich ein Datum.

Die eingebettete Tabelle darunter:

| ID | Titel | Status | Zugewiesen |
| --- | --- | --- | --- |
| 41 | Anforderungen aufnehmen | Neu | Aylin Demir |
| 42 | Prototyp bauen | Neu | Tom Krause (seit Lab 3.3) |
| 43 | Anmeldung über zentrales Konto anbinden | Neu | Aylin Demir |

![Verweise im Editor: nur Nummer, mit Typ und Titel, mit Status, Typ, Titel und Datum](https://www.openproject.org/docs/user-guide/wysiwyg/openproject_user_guide_workpackage_mentions-24f0a885.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/wysiwyg/), abgerufen am 16.12.2026 · englische Oberfläche._

Wechselt „Prototyp bauen“ später auf „In Bearbeitung“, zeigen Verweis und Tabelle das nach dem Neuladen, ohne dass jemand die Seite bearbeitet.

## Aufgabe 5: Rückverweis in „Prototyp bauen“ setzen und testen

Text in der Beschreibung von „Prototyp bauen“:

```markdown
Anforderungen: [[Anforderungen Portal]]
```

- Der Wiki-Link sucht die Seite im Wiki desselben Projekts, deshalb reicht der Titel.
- Nötig ist er, weil der Verweis `###42` auf der Wiki-Seite keine Beziehung ist: Das Arbeitspaket kennt die Seite sonst nicht.

## Häufige Abweichungen

| Abweichung | Ursache | Korrektur |
| --- | --- | --- |
| Verweis zeigt nur Nummer oder Titel ohne Status | `#` oder `##` statt `###` getippt | Verweis löschen, mit `###` neu setzen |
| Verweis zeigt ein Arbeitspaket aus einem anderen Programm | ID aus dem Referenzprogramm oder vom Nachbarplatz | ID in der eigenen Arbeitspaketliste nachsehen |
| Tabelle zeigt auch Phase und Meilenstein | Filter Typ fehlt | Seite bearbeiten, Makro anklicken, Filter Typ „Aufgabe“ setzen |
| Seite liegt im Programm statt im Teilprojekt | Wiki im falschen Projekt geöffnet | Seite im Teilprojekt neu anlegen, die Seite im Programm löschen (`⋯ → Löschen (Delete)`) |
| Leere Seite „Anforderungen-Portal“ durch Tippfehler entstanden | Rückverweis mit abweichendem Titel angeklickt und gespeichert | leere Seite über `⋯ → Löschen` entfernen |
| Rückverweis öffnet eine neue, leere Seite | Titel in `[[…]]` weicht ab, z. B. „Anforderungen-Portal“ | Titel exakt wie die Seite schreiben |
| Rückverweis zeigt keinen Link | Instanz wertet `[[…]]` in diesem Feld nicht aus | Adresse der Wiki-Seite kopieren und mit dem Link-Symbol einfügen |
