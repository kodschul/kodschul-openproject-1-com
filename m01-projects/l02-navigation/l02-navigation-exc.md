# Lab 1.2 – Übung: Anmelden und zurechtfinden

**Ändert die Nordwind-Projektbasis?** Nein — nur Anmeldung und persönliche Einstellungen.

## Ausgangslage

- Der Zugang zur OpenProject-Instanz ist eingerichtet: Adresse, Benutzername und Passwort liegen vor.
- Das Referenzprogramm „Plattform DEMO“ ist auf der Instanz angelegt (Lab 1.1).
- Die Bilder zeigen die englische Oberfläche der OpenProject-Dokumentation; die englischen Beschriftungen stehen in Klammern. Deutsche Beschriftungen, die nicht im Handout stehen, in der Instanz prüfen.

## Aufgaben

### Aufgabe 1: Anmelden und Sprache auf Deutsch stellen

1. Öffne die Adresse der Instanz im Browser.
2. Trage Benutzername und Passwort ein.
3. Klicke auf **Anmelden** (Sign in).
4. Klicke oben rechts auf den Avatar → **Konto** (Account settings).
5. Öffne den Bereich **Sprache** (Language and region).
6. Wähle die Sprache **Deutsch**.
7. Wähle die Zeitzone des eigenen Standorts.
8. Speichere die Einstellungen.

![Anmeldeformular von OpenProject](https://www.openproject.org/docs/getting-started/sign-in-registration/openproject_user_guide_sign_in-620fbb99.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/sign-in-registration/), abgerufen am 16.12.2026 · englische Oberfläche._

![Konto-Einstellungen über das Avatar-Menü öffnen](https://www.openproject.org/docs/getting-started/account-settings/openproject_open_account_settings_avatar-8c13916a.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/account-settings/), abgerufen am 16.12.2026 · englische Oberfläche._

![Einstellungen für Sprache und Zeitzone](https://www.openproject.org/docs/user-guide/account-settings/language-and-region/openproject_account_settings_language_and_regions-380c5e52.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/account-settings/language-and-region/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Menüs und Schaltflächen sind deutsch beschriftet.

Hinweis: Die Zeitzone bestimmt, welche Uhrzeit bei Änderungen und Kommentaren angezeigt wird.

### Aufgabe 2: „Plattform DEMO“ über die Suche finden

1. Klicke oben in die **Suche** oder drücke `s`.
2. Tippe `Plattform DEMO`.
3. Klicke auf den Treffer „Plattform DEMO“.

![Projektauswahl mit Eintrag für alle Projekte](https://www.openproject.org/docs/getting-started/projects/openproject_getting_started_all_projects_menu-7f17582f.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/projects/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Die Übersichtsseite des Programms öffnet sich.

Hinweis: Anderer Weg (Bild): `Projektauswahl oben links → Alle Projekte → Plattform DEMO`.

### Aufgabe 3: Arbeitspaketliste des Programms öffnen

1. Klicke im Projektmenü links von „Plattform DEMO“ auf **Arbeitspakete** (Work packages).

![Modul Arbeitspakete im Projektmenü links](https://www.openproject.org/docs/user-guide/work-packages/create-work-package/openproject_user_guide_work_package_module-27d34421.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/work-packages/create-work-package/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Die Liste zeigt die Arbeitspakete aus „Infrastruktur“ und „Self-Service-Portal“.

Hinweis: Fehlen die Teilprojekte, über **Projekte einbeziehen** (Include projects) dazunehmen.

### Aufgabe 4: Widget auf „Meine Seite“ ergänzen

1. Klicke oben auf das Raster-Symbol → **Meine Seite**.
2. Klicke auf **+**.
3. Wähle ein Widget aus der Liste, z. B. Kalender oder gebuchte Zeit.

![Raster-Symbol mit dem Menü der globalen Module](https://www.openproject.org/docs/user-guide/home/global-modules/open_project_user_guide_global_modules_menu_grid_icon-d2102a28.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/home/global-modules/), abgerufen am 16.12.2026 · englische Oberfläche._

![Liste der Widgets zum Hinzufügen auf Meine Seite](https://www.openproject.org/docs/getting-started/my-page/openproject_getting_started_my_page_widget_list-96a2d5d2.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/getting-started/my-page/), abgerufen am 16.12.2026 · englische Oberfläche._

Ergebnis: Das Widget erscheint auf der Seite und bleibt gespeichert.

Hinweis: Wieder entfernen: Menü ⋯ des Widgets → **Entfernen** (Remove).

## Checkpoint

- Die Oberfläche ist auf Deutsch, der Avatar oben rechts zeigt das eigene Konto.
- Die Arbeitspaketliste von „Plattform DEMO“ zeigt die Aufgaben aus „Infrastruktur“ und „Self-Service-Portal“.
- „Meine Seite“ zeigt ein zusätzliches Widget, auch nach dem Neuladen der Seite.

## Abschlusskriterien

- Angemeldet, Sprache Deutsch.
- Referenzprogramm gefunden und seine Arbeitspakete geöffnet.
- „Meine Seite“ mit einem neuen Widget.

## Fallback

| Problem | Ausweg |
| --- | --- |
| Anmeldung schlägt fehl | Zugangsdaten bei der Administration der Instanz prüfen lassen; bis dahin am Nachbarplatz mitlesen |
| „Deutsch“ fehlt in der Sprachliste | Die Administration hat die Sprache nicht freigeschaltet: dort nachfragen |
| „Plattform DEMO“ wird nicht gefunden | Konto ist nicht Mitglied und das Programm nicht öffentlich: Freigabe bei der Administration erfragen; Inhalt steht in [Lab 1.1 – Lösung](../l01-overview/l01-overview-sol.md) |
| „Plattform DEMO“ fehlt ganz | mit dem Skript anlegen: `python3 stand.py --url <Adresse> --token <API-Token> --kuerzel DEMO --nach 9` (API-Token = persönlicher Zugangsschlüssel für Skripte über die API, die Programmierschnittstelle; Rechte zum Anlegen von Projekten nötig), siehe [stand/README.md](../../project/stand/README.md) |
| Teilprojekte lassen sich in der Programmliste nicht einbeziehen | `Infrastruktur → Arbeitspakete` direkt öffnen |
