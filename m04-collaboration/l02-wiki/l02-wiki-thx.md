# Lab 4.2: Wiki mit Arbeitspaketen verknüpfen

**Leitfragen:**

<details>
<summary>Wie oft ist eine Confluence-Seite veraltet, weil der Stand im Ticket steht?</summary>

Ständig: Der Text wird einmal geschrieben, der Status ändert sich woanders. Confluence ist das Wiki-Werkzeug des Softwareherstellers Atlassian, das Ticket die Aufgabe in Jira, dem Aufgabenwerkzeug desselben Herstellers.

</details>

<details>
<summary>Wo soll eine Anforderung stehen: im Text oder als Aufgabe?</summary>

Beides: Der Text erklärt das Warum, das Arbeitspaket trägt den Stand, ein Verweis verbindet beide.

</details>

- Jedes Projekt in OpenProject hat ein eigenes Wiki, also eine Sammlung verlinkter Textseiten, die Mitglieder gemeinsam bearbeiten (das Wort stammt vom hawaiianischen „wiki“ = schnell; bekanntestes Beispiel ist Wikipedia).
- Verweise und eingebettete Tabellen zeigen in der Wiki-Seite immer den aktuellen Stand der Arbeitspakete.

## Steckbrief Wiki

| Frage | Antwort |
| --- | --- |
| Was ist es? | Sammlung verlinkter Textseiten je Projekt (hawaiianisch „wiki“ = schnell). Verweise auf Arbeitspakete zeigen deren aktuellen Stand live in der Seite. |
| Wann einsetzen? | Für Hintergrund, Anforderungen und Abläufe, die dauerhaft nachlesbar sein sollen. Nicht für Status, Person oder Termin: Diese Felder trägt das Arbeitspaket. |
| Typische Einsätze | Anforderungsseite, Projekthandbuch, Glossar, Statusseite mit eingebetteter Arbeitspaket-Tabelle. |
| So funktioniert es | `Projektmenü → Wiki → + Wiki-Seite`. `###12` zeigt Status, Typ und Titel des Arbeitspakets 12, das Makro „Arbeitspaket-Tabelle“ bettet eine gefilterte Liste ein, `[[Seitenname]]` verlinkt eine andere Wiki-Seite. |
| Alternativen | Confluence (Wiki von Atlassian mit mehr Makros und Zusatz-Apps), Modul „Dokumente“ in OpenProject (gemeinsames Schreiben in Echtzeit, seit 17.0), Word-Dokumente (ohne Live-Stand der Arbeitspakete). |
| Best Practices | Der Text erklärt das Warum, das Arbeitspaket trägt den Stand. Den Rückweg schafft ein Wiki-Link in der Beschreibung des Arbeitspakets; eingebettete Tabellen immer filtern. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Wiki-Seite | Textseite im Modul „Wiki“ eines Projekts; Unterseiten hängen unter einer übergeordneten Seite (Parent page) |
| ID | Identifikationsnummer eines Arbeitspakets, z. B. `#41`; steht in der Arbeitspaketliste in der Spalte „ID“ und in der Detailansicht vor dem Titel |
| Verweis | Link auf ein Arbeitspaket im Text, geschrieben mit `#` und der ID |
| Wiki-Link | Link auf eine andere Wiki-Seite, geschrieben in doppelten eckigen Klammern |
| Makro | Baustein, den der Editor in die Seite setzt und der beim Anzeigen Inhalte erzeugt, z. B. eine Tabelle |
| Arbeitspaket-Tabelle | Makro, das eine gefilterte Arbeitspaketliste live in die Seite einbettet |
| Markdown | einfache Textauszeichnung mit Zeichen wie `#` oder `**`; so speichert OpenProject Wiki-Texte |
| Projektkennung | Kurzname eines Projekts in der Webadresse, z. B. `portal-ab` (vergeben beim Anlegen in Lab 1.3) |

## Wiki-Seite anlegen

- Modul „Wiki“ im Projektmenü, aktiviert in Lab 1.3.
- Neue Seite über „+ Wiki-Seite“ unten in der Wiki-Seitenleiste; ist das Wiki noch leer, öffnet sich das Formular direkt.
- Formular: Titel, übergeordnete Seite (optional), Inhalt im Editor, Kommentar (erscheint nur im Verlauf der Seite), Anhänge; dann „Erstellen“ (Create).
- Der Editor formatiert sichtbar wie in Word und speichert im Hintergrund Markdown (seit Version 8.0, 2018).

## Wiki-Seite ändern, Verlauf, löschen

| Was | Klickpfad |
| --- | --- |
| Ändern | Seite öffnen → Bearbeiten (Edit) |
| Frühere Fassungen vergleichen | `⋯ (More) → Verlauf (History)` → zwei Fassungen wählen → Unterschiede anzeigen (View differences) |
| Löschen | `⋯ (More) → Löschen (Delete)`; gelöschte Seiten lassen sich nicht einfach wiederherstellen |

Bearbeiten dürfen Rollen mit Wiki-Rechten, z. B. Mitglied und Projektadmin; ein Leser (Lab 2.2) sieht die Seite nur. Quelle: [Create and edit wiki](https://www.openproject.org/docs/user-guide/wiki/create-edit-wiki/), abgerufen am 16.12.2026.

## Verweise auf Arbeitspakete

Der Verweis steht als eigenes Wort im Text, also mit Leerzeichen davor. Nach `#` öffnet sich eine Vorschlagsliste; den Titel weiterschreiben und das Arbeitspaket wählen.

| Eingabe | Ergebnis in der Seite |
| --- | --- |
| `#41` | Nummer als Link |
| `##41` | Typ, Nummer, Titel |
| `###41` | Status, Typ, Nummer, Titel (bei Terminen auch das Datum) |
| `####41` | Karte des Arbeitspakets als Block |
| `!#41` | kein Link, nur Text |
| `[[Anforderungen Portal]]` | Link auf die Wiki-Seite dieses Titels im selben Projekt |
| `[[Anforderungen Portal\|Anforderungen]]` | derselbe Link mit eigenem Linktext |
| `[[<Projektkennung>:Anforderungen Portal]]` | Link auf eine Wiki-Seite in einem anderen Projekt, z. B. `[[portal-ab:Anforderungen Portal]]` |

`41` steht hier für eine beliebige ID; jede Instanz vergibt eigene Nummern. Achtung bei Markdown: `## Titel` mit Leerzeichen am Zeilenanfang ist eine Überschrift, `##41` ohne Leerzeichen ein Verweis.

![Editor mit drei Verweisen auf dasselbe Arbeitspaket: als #120, mit Typ und Titel, mit Status, Typ, Titel und Datum](https://www.openproject.org/docs/user-guide/wysiwyg/openproject_user_guide_workpackage_mentions-24f0a885.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/wysiwyg/), abgerufen am 16.12.2026 · englische Oberfläche._

## Verweis und Beziehung

| | Verweis `#41` im Text | Beziehung (Lab 3.2) |
| --- | --- | --- |
| Entsteht | durch Tippen im Wiki, in Beschreibung oder Kommentar | im Reiter „Beziehungen“ des Arbeitspakets |
| Wirkt auf Termine | nein | ja, z. B. Vorgänger/Nachfolger |
| Sichtbar im Arbeitspaket | nein, das Arbeitspaket kennt die Wiki-Seite nicht | ja, im Reiter „Beziehungen“ |

Den Rückweg vom Arbeitspaket zur Seite schafft deshalb erst ein Wiki-Link in dessen Beschreibung.

## Arbeitspaket-Tabelle in der Wiki-Seite

- Einfügen im Editor über das Makro-Menü: in der aktuellen Oberfläche `⋮ → + Einfügen (Insert) → Arbeitspaket-Tabelle einbetten (Embed work package table)`, in älteren Versionen über die Auswahl „Makros“ (Macros); deutsche Beschriftung in der Instanz prüfen.
- Ein Dialog legt Filter, Spalten und Gruppierung fest, wie in der Arbeitspaketliste aus Lab 2.1.
- Die Tabelle zeigt beim Öffnen der Seite immer den aktuellen Stand.

![Editor-Menü „Insert“ mit Einträgen wie Table of contents, Embed work package table und List of sub-pages](https://www.openproject.org/docs/user-guide/wiki/openproject_user_guide_wiki_macros-3b9a9f3c.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/wiki/), abgerufen am 16.12.2026 · englische Oberfläche._

## Anforderungen zwischen Text und Arbeitspaket

| Wo | Was dort steht |
| --- | --- |
| Wiki-Seite | Warum, Hintergrund, Abnahmekriterien in Prosa, Verweis auf das Arbeitspaket |
| Arbeitspaket | Status, Person, Termin, Aufwand, gebuchte Stunden |
| Eigener Typ „Anforderung“ | Anforderung selbst als Arbeitspaket; Typen legt die Administration an (Lab 2.1) |
| Epic mit Kindern | Epic = großes Arbeitspaket, das mehrere kleinere bündelt (Begriff aus Jira, Typ aus Lab 2.1); die Anforderung ist das Eltern-Arbeitspaket, die Umsetzung hängt als Kinder darunter |

Welcher Weg passt: Der Text im Wiki genügt, solange der Fachbereich Hintergrund lesen will. Ein eigener Typ oder ein Epic lohnt sich, sobald Anforderungen selbst einen Status, eine Person oder Stunden brauchen, denn nur Arbeitspakete tragen diese Felder.

## Projektbezogene Nummern

Stand 16.12.2026: Seit Version 17.5 kann die Administration projektbezogene Nummern wie `PROJ-12` einschalten (Projektkürzel plus laufende Nummer je Projekt), wie sie Jira-Erfahrene kennen. Damit ist an der Nummer erkennbar, zu welchem Projekt ein Arbeitspaket gehört. Standard bleibt die instanzweite Nummer `#12`, die über alle Projekte hinweg fortlaufend vergeben wird.

## Für Jira- und Confluence-Erfahrene

| In Jira und Confluence | In OpenProject |
| --- | --- |
| Confluence-Seite | Wiki-Seite; seit 17.0 zusätzlich das Modul „Dokumente“, in dem mehrere Personen gleichzeitig am selben Text schreiben; das Wiki ist schlichter als Confluence: Textseiten mit Unterseiten, Verweisen und wenigen Makros, ohne Zusatz-Apps aus dem Atlassian Marketplace |
| Issue-Key `PROJ-123` im Text | `#123`, ab 17.5 optional `PROJ-123` |
| Issue Link (blocks, relates) | Beziehung im Reiter „Beziehungen“; `#123` im Text ist keine Beziehung |

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| `###41` bleibt einfacher Text | kein Leerzeichen davor oder ID gibt es nicht | Leerzeichen setzen, Arbeitspaket aus der Vorschlagsliste wählen |
| Verweis zeigt ein fremdes Arbeitspaket | ID aus dem Referenzprogramm oder einem anderen Programm übernommen | ID im eigenen Teilprojekt nachsehen |
| Zeile wird zur großen Überschrift | `## ` mit Leerzeichen getippt | Leerzeichen zwischen `##` und Zahl entfernen |
| Wiki-Link öffnet eine neue, leere Seite | Titel in den Klammern weicht ab | Titel exakt wie die Seite schreiben |
| Tabelle zeigt zu viele Arbeitspakete | Filter fehlt | Makro bearbeiten, Filter Status und Typ setzen |
| „Wiki“ fehlt im Projektmenü | Modul nicht aktiviert | `Projekteinstellungen → Module → Wiki` (Lab 1.3) |
| „Bearbeiten“ oder „+ Wiki-Seite“ fehlt | Rolle ohne Wiki-Rechte, z. B. Leser | Rolle im Projekt prüfen lassen (Lab 2.2) |
| Seite versehentlich überschrieben | Text gelöscht und gespeichert | `⋯ → Verlauf` öffnen, alte Fassung ansehen, Text zurückkopieren |

## Fazit

- Text im Wiki, Stand im Arbeitspaket, Verweis mit `###ID` dazwischen.
- Die eingebettete Arbeitspaket-Tabelle ersetzt den abgetippten Statusbericht.
- Ein Verweis ist keine Beziehung; den Rückweg schafft ein Wiki-Link im Arbeitspaket.

In der Übung entsteht im Teilprojekt „Self-Service-Portal“ die Seite „Anforderungen Portal“ mit Live-Status.
