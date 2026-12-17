# Lab 4.2 – Übung: Anforderungsseite mit Live-Status

**Ändert das Programm „Plattform <Kürzel>“?** Ja — im Teilprojekt „Self-Service-Portal“ entsteht die Wiki-Seite „Anforderungen Portal“, „Prototyp bauen“ bekommt einen Link darauf.

## Ausgangslage

Der Fachbereich will die Anforderungen an das Portal auf einer Seite lesen, mit aktuellem Umsetzungsstand, ohne dass jemand den Stand von Hand nachträgt.

- Eigenes Programm „Plattform <Kürzel>“ im Stand nach Lab 4.1, Modul Wiki im Teilprojekt „Self-Service-Portal“ aktiviert (Lab 1.3).
- Die drei Aufgaben der Phase „Portal umsetzen“ aus dem [Szenario](../../project/szenario-plattform-2027.md) setzen je eine Anforderung um:

| Anforderung | Umsetzendes Arbeitspaket |
| --- | --- |
| Die Anforderungen des Fachbereichs sind aufgenommen und abgestimmt | P1 „Anforderungen aufnehmen“ |
| Ein klickbarer Prototyp zeigt den Aufbau des Portals | P2 „Prototyp bauen“ |
| Die Anmeldung läuft über das zentrale Konto | P3 „Anmeldung über zentrales Konto anbinden“ |

- Die Nummern P1 bis P3 stammen aus dem Szenario; in OpenProject hat jedes Arbeitspaket eine eigene ID (Identifikationsnummer), z. B. `#41`. Die ID steht in der Arbeitspaketliste in der Spalte „ID“; sie ist in jeder Instanz anders.
- Die Screenshots zeigen die englische Oberfläche der OpenProject-Dokumentation; englische Beschriftungen stehen in Klammern (deutsche Beschriftung in der Instanz prüfen).

## Aufgaben

### Aufgabe 1: Wiki-Seite „Anforderungen Portal“ anlegen

1. Wechsle über die Projektauswahl in das Teilprojekt „Self-Service-Portal“.
2. Klicke im Projektmenü auf **Wiki**.
3. Klicke **+ Wiki-Seite**.
4. Gib den Titel „Anforderungen Portal“ ein.
5. Lass das Feld **Übergeordnete Seite** (Parent page) leer.

![Formular „Create new wiki page“ mit Titel, Parent page, Editor und Kommentar](https://www.openproject.org/docs/user-guide/wiki/create-edit-wiki/openproject_user_guide_create_wiki_page_form-b2d425f8.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/wiki/create-edit-wiki/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Ist das Wiki noch leer, öffnet sich das Formular direkt; dann nur den Titel ändern.

Hinweis: Ein Kommentar ist nicht nötig, er erscheint nur im Verlauf der Seite.

### Aufgabe 2: Anforderungen mit Verweisen auf die Arbeitspakete schreiben

1. Schreibe eine Anforderung aus der Tabelle oben als eigene Zeile in den Editor.
2. Tippe am Zeilenende ein Leerzeichen und `###`.
3. Schreibe den Titel des umsetzenden Arbeitspakets weiter, z. B. „Prototyp“.
4. Wähle das Arbeitspaket aus der Vorschlagsliste.
5. Wiederhole die Schritte 1 bis 4 für die beiden anderen Anforderungen.

![Editor mit Vorschlagsliste nach Eingabe eines Rautezeichens](https://www.openproject.org/docs/user-guide/wysiwyg/openproject_user_guide_macros_autocompletion-fc990d79.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/wysiwyg/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: Die Vorschlagsliste zeigt alle sichtbaren Projekte; das richtige Paket liegt im „Self-Service-Portal“.

Hinweis: Den fertigen Text zeigt die Lösung.

### Aufgabe 3: Arbeitspaket-Tabelle mit den offenen Aufgaben einbetten

1. Setze den Cursor unter die Anforderungen.
2. Klicke im Editor **⋮** → **+ Einfügen** (Insert).
3. Wähle **Arbeitspaket-Tabelle einbetten** (Embed work package table).
4. Setze den Filter Status auf „offen“.
5. Setze den Filter Typ auf „Aufgabe“.
6. Klicke **Übernehmen** (Apply).

![Editor-Menü „Insert“ mit dem Eintrag Embed work package table](https://www.openproject.org/docs/user-guide/wiki/openproject_user_guide_wiki_macros-3b9a9f3c.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/wiki/), abgerufen am 16.12.2026 · englische Oberfläche._

Hinweis: In älteren Versionen steht das Makro in der Auswahl **Makros** (Macros) der Werkzeugleiste.

### Aufgabe 4: Seite speichern und Anzeige prüfen

1. Klicke **Erstellen** (Create).
2. Lies die Seite „Anforderungen Portal“.

![Drei Verweise auf ein Arbeitspaket: nur Nummer, mit Typ und Titel, mit Status, Typ, Titel und Datum](https://www.openproject.org/docs/user-guide/wysiwyg/openproject_user_guide_workpackage_mentions-24f0a885.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/wysiwyg/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Jede Anforderung endet wie „● Neu AUFGABE #41: Anforderungen aufnehmen“, darunter eine Tabelle mit drei Zeilen.

Hinweis: Später ändern über **Bearbeiten** (Edit).

### Aufgabe 5: Rückverweis in „Prototyp bauen“ setzen und testen

1. Klicke im Projektmenü auf **Arbeitspakete**.
2. Öffne „Prototyp bauen“.
3. Klicke in das Feld **Beschreibung**.
4. Gib `[[Anforderungen Portal]]` ein.
5. Klicke **Speichern** (Save).
6. Klicke den Link an.

Hinweis: Den Titel exakt wie die Seite schreiben, sonst öffnet der Link eine neue, leere Seite.

## Checkpoint

- Das Wiki des Teilprojekts „Self-Service-Portal“ enthält die Seite „Anforderungen Portal“.
- Jede der drei Anforderungen endet mit Status, Typ, Nummer und Titel des umsetzenden Arbeitspakets.
- Unter den Anforderungen steht eine Tabelle mit den Aufgaben „Anforderungen aufnehmen“, „Prototyp bauen“ und „Anmeldung über zentrales Konto anbinden“.

## Abschlusskriterien

- Ein Klick auf einen Verweis öffnet das richtige Arbeitspaket im eigenen Teilprojekt.
- Die Beschreibung von „Prototyp bauen“ enthält einen Link, der die Seite „Anforderungen Portal“ öffnet.
- Wird der Status eines der drei Arbeitspakete geändert, zeigt die Wiki-Seite nach dem Neuladen den neuen Status, ohne dass die Seite bearbeitet wurde.

## Fallback

Fehlt der Stand nach Lab 4.1, legt das Skript ihn unter einem neuen Kürzel an. Nötig ist ein API-Token (Zugangsschlüssel für die API, Application Programming Interface = Programmierschnittstelle); Anleitung: [stand/README.md](../../project/stand/README.md).

```bash
python3 stand.py --url https://openproject.example --token "$TOKEN" --kuerzel AB2 --nach 4.1
```

Boards und Wiki-Seiten legt das Skript nicht an; für diese Übung genügen die Arbeitspakete. Zeigt `[[Anforderungen Portal]]` in der Beschreibung keinen Link, die Adresse der Wiki-Seite aus der Adresszeile des Browsers kopieren und mit dem Link-Symbol des Editors einfügen.
