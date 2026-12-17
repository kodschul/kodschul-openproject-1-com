# Lab 1.2: Anmelden und zurechtfinden

**Leitfragen:**

<details>
<summary>Was soll beim Öffnen eines Projektwerkzeugs als Erstes zu sehen sein?</summary>

Die eigenen Aufgaben und Termine. In OpenProject zeigt das die „Meine Seite“ mit frei wählbaren Widgets (Bausteinen).

</details>

<details>
<summary>Wie erfährt jemand, dass sich an der eigenen Aufgabe etwas geändert hat?</summary>

Über eine Benachrichtigung im Posteingang oben rechts, auf Wunsch zusätzlich per E-Mail.

</details>

- Die Kopfleiste ist auf jeder Seite gleich: Projektauswahl, globale Module, Suche, Posteingang, Konto.
- Links steht das Projektmenü des gerade geöffneten Projekts, z. B. Arbeitspakete, Gantt-Diagramme, Wiki.

## Steckbrief Benachrichtigungen und Meine Seite

| Frage | Antwort |
| --- | --- |
| Was ist es? | Der Posteingang oben rechts sammelt Benachrichtigungen zu den eigenen Arbeitspaketen (Aufgaben). „Meine Seite“ ist die persönliche Startseite aus Widgets (Bausteinen wie Aufgabenliste oder Kalender). |
| Wann einsetzen? | Täglich als Einstieg: was ist neu, was ist fällig. Nicht für Projektzahlen; dafür dienen Projektübersicht und Berichte. |
| Typische Einsätze | Zuweisungen, Kommentare und @Erwähnungen (`@Name` im Kommentar) sehen, eigene Aufgaben und Termine im Blick behalten, gebuchte Zeit der Woche prüfen. |
| So funktioniert es | Eine Änderung am Arbeitspaket erzeugt eine Meldung im Posteingang, auf Wunsch zusätzlich per E-Mail. Widgets auf „Meine Seite“ kommen über **+** dazu und lassen sich frei anordnen. |
| Alternativen | Jira-Dashboard (gleiches Prinzip), reine E-Mail-Benachrichtigung (geht im Postfach leicht unter), Termine per Kalender-Abo in Outlook (seit Version 13.0). |
| Best Practices | Benachrichtigungseinstellungen anpassen, auch je Projekt; E-Mails als Tageszusammenfassung statt Einzelmails; `@Name` für gezielte Fragen nutzen, weil @Erwähnungen immer ankommen. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| Instanz | eine installierte OpenProject-Umgebung mit eigener Adresse, z. B. der Server im eigenen Haus |
| Kopfleiste | Leiste oben auf jeder Seite mit Projektauswahl, Suche, Posteingang und Avatar |
| Projektauswahl | Liste oben links, um ein Projekt zu öffnen oder alle Projekte anzuzeigen |
| Globale Module | Funktionen über alle Projekte hinweg, z. B. alle Arbeitspakete oder „Meine Seite“; erreichbar über das Raster-Symbol |
| Projektmenü | linke Seitenleiste mit den Funktionen des geöffneten Projekts |
| Posteingang | Sammelstelle für Benachrichtigungen, z. B. Zuweisung, Kommentar, @Erwähnung |
| Meine Seite | persönliche Startseite mit Widgets, wie ein eigenes Dashboard (Übersichtsseite) |
| Widget | Baustein auf einer Seite, z. B. Liste der eigenen Aufgaben, Kalender, gebuchte Zeit |
| Avatar | rundes Bild oder Initialen oben rechts; öffnet das Konto |
| @Erwähnung | `@` plus Name in einem Kommentar; die genannte Person bekommt eine Benachrichtigung |

## Startseite und Kopfleiste

Nach der Anmeldung erscheint die Startseite der Instanz. Die Kopfleiste bleibt auf allen Seiten gleich.

![OpenProject-Startseite nach der Anmeldung](https://www.openproject.org/docs/user-guide/home/openproject_user_guide_home_page-7550d6cb.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/home/), abgerufen am 16.12.2026 · englische Oberfläche._

| Element | Ort | Wofür |
| --- | --- | --- |
| Projektauswahl | oben links | Projekt öffnen, „Alle Projekte“ anzeigen |
| Raster-Symbol | oben links | globale Module, z. B. „Meine Seite“ |
| Suche | in der Kopfleiste | Projekte, Arbeitspakete, Wiki-Seiten finden |
| Posteingang | oben rechts | Benachrichtigungen |
| Avatar | ganz rechts | Konto, Sprache, Zugriffstoken (Zugangsschlüssel für Skripte, Lab 6.1), Abmelden |

![Kopfleiste von OpenProject mit ihren Bereichen](https://www.openproject.org/docs/user-guide/home/openproject_user_guide_home_header_navigation-28cda2dd.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/home/), abgerufen am 16.12.2026 · englische Oberfläche._

Seit Version 18.0 hat die Kopfleiste ein neues Design; ältere Instanzen sehen etwas anders aus (Release Notes 18.0.0, abgerufen am 16.12.2026).

## Globale Module über das Raster-Symbol

Das Raster-Symbol öffnet Funktionen, die nicht an ein Projekt gebunden sind: z. B. „Meine Seite“, Projekte, Arbeitspakete aller Projekte.

![Menü der globalen Module über das Raster-Symbol](https://www.openproject.org/docs/user-guide/home/global-modules/open_project_user_guide_global_modules_menu_grid_icon-d2102a28.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/home/global-modules/), abgerufen am 16.12.2026 · englische Oberfläche._

## Benachrichtigungen im Posteingang

- Eine Benachrichtigung entsteht, wenn jemand ein Arbeitspaket zuweist, kommentiert, ändert oder eine Person mit `@Name` erwähnt.
- Welche Ereignisse melden und ob zusätzlich E-Mails kommen, steht im Konto unter den Benachrichtigungseinstellungen (engl. „Notification settings“). @Erwähnungen lassen sich nicht abschalten.
- Quelle: [Notification settings](https://www.openproject.org/docs/user-guide/notifications/notification-settings/), abgerufen am 16.12.2026.

![Benachrichtigungscenter mit Liste der Meldungen](https://www.openproject.org/docs/user-guide/notifications/openproject-notification-center-inbox-d485849c.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/notifications/), abgerufen am 16.12.2026 · englische Oberfläche, ältere Kopfleiste mit Glocke statt Posteingang-Symbol._

## Meine Seite mit Widgets

„Meine Seite“ ist die persönliche Übersicht. Widgets lassen sich hinzufügen, verschieben und entfernen, z. B. eigene Aufgaben, Kalender, gebuchte Zeit.

![Meine Seite mit Widgets für Arbeitspakete und Kalender](https://www.openproject.org/docs/getting-started/my-page/openproject_getting_started_my_page_default_view-8c5820f5.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/my-page/), abgerufen am 16.12.2026 · englische Oberfläche._

## Konto: Sprache und Zeitzone

- Avatar → Konto (engl. „Account settings“) öffnet die persönlichen Einstellungen.
- Dort stehen Sprache der Oberfläche und Zeitzone (Bild in der Übung, Aufgabe 1).

## Tastenkürzel in Jira und OpenProject

| Aktion | Jira | OpenProject |
| --- | --- | --- |
| Alle Kürzel anzeigen | `?` | `?` |
| Suche | `/` | `s` |
| Neues Arbeitspaket / Issue | `c` | `n w p` |
| Zur Arbeitspaketliste | `g` dann Board/Backlog | `g w p` |
| Detailansicht ein/aus | – | `d w p` |
| Zeile vor / zurück | `j` / `k` | `j` / `k` |
| Projekt wählen | – | `p` |
| Befehlspalette (Suchfeld für alle Befehle) | Strg/Cmd + K | gibt es nicht |

- Kürzel aus mehreren Buchstaben nacheinander tippen, nicht gleichzeitig: `g`, dann `w`, dann `p`. Sie wirken nur, wenn der Cursor nicht in einem Eingabefeld steht.
- Mehrere Zeilen mit Strg/Cmd-Klick markieren, dann Rechtsklick: Massenbearbeitung (viele Arbeitspakete auf einmal ändern, z. B. Status oder Person); unten im Dialog lässt sich abwählen, dass dabei Benachrichtigungen verschickt werden.

 Quellen: [Keyboard shortcuts](https://www.openproject.org/docs/user-guide/keyboard-shortcuts-access-keys/), [Jira: Use keyboard shortcuts](https://support.atlassian.com/jira-software-cloud/docs/use-keyboard-shortcuts/) (Jira Cloud = Jira beim Hersteller Atlassian; Jira Data Center, die selbst betriebene Fassung, kann abweichen), abgerufen am 16.12.2026.

## Für Jira-Erfahrene

| Jira | OpenProject |
| --- | --- |
| Dashboard | „Meine Seite“, Projektübersicht mit Widgets |
| Schnellsuche `/` | Suche `s` |
| Watchers, @mention | Beobachter (Personen, die bei jeder Änderung des Arbeitspakets benachrichtigt werden), @Erwähnung |

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Oberfläche auf Englisch | Sprache im Konto nicht gesetzt | `Avatar → Konto → Sprache` auf Deutsch stellen |
| Projekt nicht in der Projektauswahl | Person ist nicht Mitglied, oder das Projekt ist ein Teilprojekt und eingeklappt | Suche nutzen oder `Projektauswahl → Alle Projekte` |
| Kein Menüpunkt „Gantt-Diagramme“ links | Modul im Projekt nicht aktiviert | Modul aktivieren (Lab 1.3) |
| Posteingang läuft voll | Standard meldet viele Ereignisse | `Avatar → Konto → Benachrichtigungseinstellungen` (Notification settings) anpassen, auch je Projekt |
| Avatar-Menü zeigt kein „Administration“ | Konto hat keine Administrationsrechte | normal für Anwender; Einstellungen der Instanz übernimmt die Administration |

## Fazit

- Kopfleiste oben für alles Globale, Projektmenü links für das geöffnete Projekt.
- Suche (`s`) ist der schnellste Weg zu Projekt oder Arbeitspaket.
- „Meine Seite“ und der Posteingang zeigen, was die eigene Arbeit betrifft.

Die Übung: anmelden, Sprache prüfen, das Referenzprogramm finden und „Meine Seite“ einrichten.
