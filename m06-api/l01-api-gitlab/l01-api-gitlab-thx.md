# Lab 6.1: OpenProject an GitLab und DevSecOps anbinden

**Leitfragen:**

<details>
<summary>Welche Information wird heute von einem Werkzeug ins andere abgetippt?</summary>

Typisch: Ticketnummern in Commits (gespeicherte Code-Änderungen), Status in Berichte, Stunden in die Abrechnung. Jede dieser Übertragungen lässt sich über eine Schnittstelle automatisieren.

</details>

<details>
<summary>Was soll passieren, wenn eine Pipeline fehlschlägt?</summary>

Eine Pipeline ist die automatische Abfolge aus Bauen, Testen und Ausliefern von Software. Schlägt sie fehl, entsteht im Idealfall automatisch ein Arbeitspaket mit Link zur Pipeline, zugewiesen an die zuständige Person.

</details>

- Andere Programme lesen und schreiben in OpenProject dasselbe, was in der Oberfläche steht: über die API (Application Programming Interface, Programmierschnittstelle).
- Webhooks melden Änderungen von OpenProject nach außen, die GitLab-Integration zeigt Merge Requests und Pipelines direkt im Arbeitspaket.

## Steckbrief API und Webhooks

| Frage | Antwort |
| --- | --- |
| Was ist es? | Die API (Programmierschnittstelle) lässt Programme lesen und schreiben, was in der Oberfläche steht; ein Webhook meldet Ereignisse von OpenProject aus an ein anderes System. Beides gehört zur kostenlosen Community-Edition. |
| Wann einsetzen? | Wenn Daten regelmäßig zwischen Systemen wandern und bisher abgetippt werden. Für eine einmalige Auswertung reicht der Export. |
| Typische Einsätze | Arbeitspaket bei fehlgeschlagener Pipeline, Befund eines Sicherheits-Scanners als Bug, Chat-Nachricht bei „Erledigt“, Stunden an die Buchhaltung. |
| So funktioniert es | Aufrufe an `/api/v3/…` mit einem API-Token, das die Rechte des eigenen Kontos hat; die Antwort kommt als JSON (Textformat für Daten). Webhooks richtet die Administration unter `Administration → API und Webhooks` ein. |
| Alternativen | Jira Automation (Regeln ohne Code), Automations in OpenProject (Felder per Knopfdruck setzen, nur Enterprise), Export und Import von Hand. |
| Best Practices | Token mit Ablaufdatum anlegen und nie in Chats, Mails oder Skriptdateien weitergeben. Erst lesend (`GET`) testen, dann schreiben; Test-Arbeitspakete schließen statt löschen. |

## Steckbrief GitLab-Integration

| Frage | Antwort |
| --- | --- |
| Was ist es? | Verknüpfung von GitLab und OpenProject: Merge Requests (Code-Änderungen zur Prüfung), Commits und Pipelines erscheinen im Reiter „Code“ des Arbeitspakets. Enthalten in der Community-Edition. |
| Wann einsetzen? | Wenn die Entwicklung in GitLab läuft und Planung und Steuerung in OpenProject. Ohne eigene Softwareentwicklung nicht nötig. |
| Typische Einsätze | Code-Stand am Arbeitspaket sehen, Pipeline-Status vor der Abnahme prüfen, Abnahme erst nach dem Zusammenführen (Merge). |
| So funktioniert es | `OP#123` im Titel oder in der Beschreibung des Merge Requests verknüpft ihn mit dem Arbeitspaket 123. Einmalige Einrichtung: in OpenProject `Administration → Repositories` (ab 18.0), in GitLab ein Webhook auf die OpenProject-Adresse. |
| Alternativen | GitHub-Integration von OpenProject (gleiches Prinzip für GitHub), Jira mit einer GitLab-App (prüfen), Link von Hand in der Beschreibung (veraltet schnell). |
| Best Practices | `OP` in Großbuchstaben schreiben, `op#123` verknüpft nicht. Die Nummer des Arbeitspakets in jeden Merge-Request-Titel aufnehmen. |

## Begriffe

| Begriff | Bedeutung |
| --- | --- |
| API (Application Programming Interface) | Programmierschnittstelle: feste Adressen, über die ein Programm Daten abfragt oder ändert, wie ein Bestellschalter statt Selbstbedienung im Lager |
| API v3 | aktuelle Version 3 der OpenProject-API; alle Adressen beginnen mit `/api/v3/` |
| REST (Representational State Transfer) | Bauart von Web-APIs: jede Sache (Projekt, Arbeitspaket) hat eine eigene Adresse, gelesen wird mit `GET`, angelegt mit `POST`, geändert mit `PATCH` |
| HTTP (Hypertext Transfer Protocol) | Protokoll, über das Browser und Programme mit Webservern sprechen; jede Antwort trägt einen Statuscode wie `200` (in Ordnung) oder `401` (nicht angemeldet) |
| JSON (JavaScript Object Notation) | Textformat für Daten aus Feldern und Werten (`"subject": "Racks installieren"`), lesbar für Mensch und Programm |
| API-Token | persönlicher Schlüssel, mit dem ein Programm im Namen eines Kontos arbeitet; hat dieselben Rechte wie das Konto, wird behandelt wie ein Passwort |
| curl | kostenloses Kommandozeilenprogramm, das Web-Anfragen sendet und die Antwort im Terminal ausgibt |
| URL (Uniform Resource Locator) | Webadresse, z. B. `https://openproject.example/api/v3/projects` |
| Webhook | OpenProject ruft bei einem Ereignis (z. B. Arbeitspaket angelegt) von sich aus eine Adresse eines anderen Systems auf, wie eine Push-Benachrichtigung zwischen Programmen |
| Git | verbreitetes Programm zur Versionsverwaltung: speichert jede Änderung am Code als Commit mit Autor und Zeitpunkt |
| GitLab | Plattform des gleichnamigen US-Unternehmens, auf der Teams Quellcode in Git-Repositories verwalten, Änderungen prüfen und Pipelines laufen lassen; als Cloud-Dienst (gitlab.com) oder selbst betrieben |
| Repository | Ablage für Quellcode samt Änderungsgeschichte |
| MR (Merge Request) | Antrag in GitLab, eine Code-Änderung in den Hauptstand zu übernehmen; andere prüfen ihn vorher |
| Pipeline (CI/CD) | automatische Abfolge aus Bauen, Testen und Ausliefern; CI/CD = Continuous Integration / Continuous Delivery, laufendes Zusammenführen und Ausliefern |
| DevSecOps | Development, Security, Operations: Entwicklung, Sicherheit und Betrieb als ein gemeinsamer, weitgehend automatisierter Ablauf; Sicherheitsprüfungen laufen bei jeder Änderung mit statt erst am Ende |
| Bug | Fehler in einer Software; in OpenProject oft ein eigener Typ von Arbeitspaket |

## Was die OpenProject-API kann

Alles, was in der Oberfläche steht, ist auch über die API v3 erreichbar: Projekte, Arbeitspakete, Beziehungen, Mitgliedschaften, Zeitbuchungen. Die API gehört zur Community-Edition (kostenlos), ebenso Webhooks und die GitLab-Integration.

```mermaid
flowchart LR
  G[GitLab-Pipeline] -- "API: Arbeitspaket anlegen" --> O[OpenProject]
  S[Sicherheits-Scanner] -- "API: Befund als Bug" --> O
  M["Merge Request mit OP#123"] -- "GitLab-Integration" --> O
  O -- "Webhook: Arbeitspaket geändert" --> C[Chat oder Pipeline]
  O -- "API: Stunden abfragen" --> B[Buchhaltung]
```

Ein API-Aufruf besteht aus drei Teilen: Methode (`GET`, `POST`, `PATCH`), Adresse und Anmeldung. Die Anmeldung läuft als Basic Auth (Benutzername und Passwort im Aufruf) mit dem festen Benutzernamen `apikey` und dem Token als Passwort:

```bash
# alle sichtbaren Projekte lesen; $TOKEN enthält das eigene API-Token
curl -s -u "apikey:$TOKEN" https://openproject.example/api/v3/projects
```

`https://openproject.example` steht für die Adresse der eigenen Instanz.

### Antwort der API lesen

Die Antwort ist JSON. `| python3 -m json.tool` hinter dem Befehl rückt sie lesbar ein. Gekürzte Antwort auf das Anlegen eines Arbeitspakets:

```jsonc
{
  "_type": "WorkPackage",
  "id": 187,                                         // Nummer des Arbeitspakets, in der Oberfläche #187
  "subject": "Pipeline fehlgeschlagen: Build 1842",  // Titel
  "_links": {
    "type":    { "href": "/api/v3/types/1",     "title": "Task" },          // Typ
    "status":  { "href": "/api/v3/statuses/1",  "title": "New" },           // Status beim Anlegen
    "project": { "href": "/api/v3/projects/22", "title": "Infrastruktur" }  // Projekt, in dem es liegt
  }
  // weitere Felder (lockVersion, createdAt, author …) sind für den Einstieg unwichtig
}
```

- Felder ohne Unterstrich sind Werte des Arbeitspakets (`id`, `subject`).
- `_links` verweist auf andere Dinge (Projekt, Typ, Status) über deren API-Adresse; `title` ist der lesbare Name.
- Typ- und Statusnamen hängen von der Einrichtung der Instanz ab (z. B. „Task“ oder „Aufgabe“).

## API-Token anlegen

`Avatar → Konto → Zugriffstoken → API → + API-Token` (englisch: Account settings → Access tokens). Name und Ablauf wählen, „Erstellen“. Das Token erscheint nur einmal; danach ist nur sein Name sichtbar.

![Bereich API in den Zugriffstoken des Kontos mit Button „+ API token“](https://www.openproject.org/docs/user-guide/account-settings/access-tokens/openproject_account_settings_access_tokens_api-8b836aec.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/account-settings/access-tokens/), abgerufen am 16.12.2026 · englische Oberfläche._

- Die API muss in der Instanz eingeschaltet sein: `Administration → API und Webhooks` (nur Administration).
- Das Token hat genau die Rechte des eigenen Kontos: was in der Oberfläche nicht erlaubt ist, geht auch über die API nicht.
- Token nie in Chats, Mails oder Skriptdateien weitergeben; wer es hat, handelt im Namen des Kontos.

## Referenzprogramm „Plattform DEMO“ per Skript

Das Referenzprogramm des Kurses entstand nicht von Hand, sondern mit dem Python-Skript `stand.py` über genau diese API ([Anleitung](../../project/stand/README.md)). Es nutzt die Aufrufe:

| Aufruf | Wirkung |
| --- | --- |
| `POST /api/v3/projects` | Programm und Teilprojekte anlegen |
| `POST /api/v3/projects/{id}/work_packages` | Phasen, Aufgaben, Meilensteine anlegen |
| `POST /api/v3/memberships` | Personen als Mitglieder aufnehmen |
| `PATCH /api/v3/work_packages/{id}` | Person zuweisen, automatische Terminplanung einschalten |
| `POST /api/v3/work_packages/{id}/relations` | Vorgänger/Nachfolger verketten |
| `POST /api/v3/time_entries` | Stunden buchen |

Ein Aufruf mit Kürzel und Lab-Nummer baut ein komplettes Programm in Sekunden; für jedes neue Projekt nach Schema eignet sich daneben die Projektvorlage aus Lab 5.3.

## Webhooks

Webhooks richtet die Administration ein: `Administration → API und Webhooks → Webhooks → + Webhook`. Bei einem Ereignis wie „Arbeitspaket angelegt“ oder „Projekt geändert“ sendet OpenProject eine Nachricht (HTTP-`POST`) an die eingetragene Adresse, z. B. an einen Chat wie Microsoft Teams oder an eine Pipeline. Unterschied zur API: Bei der API fragt das andere Programm nach, beim Webhook meldet sich OpenProject von selbst, sobald etwas passiert.

![Administration, Seite Webhooks mit Button „+ Webhook“ und leerer Liste](https://www.openproject.org/docs/system-admin-guide/api-and-webhooks/openproject_system_admin_guide_webhooks-439b9065.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/system-admin-guide/api-and-webhooks/), abgerufen am 16.12.2026 · englische Oberfläche._

## GitLab-Integration im Arbeitspaket

Die Administration verbindet GitLab und OpenProject einmalig: in OpenProject ab 18.0 unter `Administration → Repositories → + Repository provider → GitLab` (vorher `Administration → Integrationen → GitLab`), in GitLab mit einem Webhook auf die OpenProject-Adresse. Danach verknüpft ein Verweis im Merge Request beide Systeme:

- `OP#123` im Titel oder in der Beschreibung des Merge Requests (123 = Nummer des Arbeitspakets) oder die URL des Arbeitspakets in der Beschreibung. `OP` in Großbuchstaben: `op#123` verknüpft nicht.
- Mit projektbezogenen Kennungen (seit 17.5 optional) lautet der Verweis z. B. `OP#DP-4`; der Reiter „Code“ nennt den passenden Verweis.
- Im Arbeitspaket erscheinen im Reiter „Code“ Merge Requests mit Status (offen, zusammengeführt, geschlossen), Branches (Arbeitszweige im Code), Commits und der Status der Pipelines; Ereignisse wie „Merge Request geöffnet“ und Kommentare mit `OP#` landen im Reiter „Aktivität“. Nutzen: Die Projektleitung sieht am Arbeitspaket, ob der Code fertig und geprüft ist, ohne GitLab zu öffnen.

![Reiter CODE im Arbeitspaket: Hinweis auf den Verweis OP#388 und drei verknüpfte Merge Requests mit Status Open und Closed](https://www.openproject.org/docs/system-admin-guide/integrations/gitlab-integration/openproject-system-guide-gitlab-integration-mr-status-8e604393.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/system-admin-guide/integrations/gitlab-integration/), abgerufen am 16.12.2026 · englische Oberfläche._

## Automatisierungen für DevSecOps

| Auslöser | Aktion | Weg |
| --- | --- | --- |
| Pipeline schlägt fehl | Arbeitspaket mit Link zur Pipeline anlegen | GitLab → API |
| Sicherheitsbefund aus dem Scanner (Programm, das Code auf Schwachstellen prüft) | Bug mit Schweregrad anlegen | Scanner → API |
| Arbeitspaket erledigt | Chat-Nachricht ans Team, z. B. in Microsoft Teams | Webhook |
| Monatsende | Stunden an die Buchhaltung | API → Export |

Auslöser = Ereignis, das den Ablauf startet; Weg = welcher Mechanismus die Daten trägt.

- Regeln ohne Code wie in Jira Automation (Atlassians Regel-Baukasten nach dem Muster „wenn X passiert, tue Y“) gibt es nicht. „Automations“ (bis 17.x „Custom actions“) setzen Felder nur per Knopfdruck und brauchen Enterprise; alles andere läuft über Webhooks und API.
- Bestehende Jira-Projekte kommen über den eingebauten Jira Migrator: [Migration von Jira](../01-jira-migration.md).

Stand 16.12.2026. Quellen: [API](https://www.openproject.org/docs/api/), [GitLab-Integration](https://www.openproject.org/docs/system-admin-guide/integrations/gitlab-integration/), [Automations](https://www.openproject.org/docs/system-admin-guide/manage-work-packages/custom-actions/), abgerufen am 16.12.2026.

## Neu 2026 in OpenProject 18.0

- Überarbeitete GitLab-Integration, eingerichtet unter `Administration → Repositories`.
- CSV-Import (Comma-separated values, Tabellen als Textdatei) für Arbeitspakete.
- MCP-Server (Model Context Protocol, Schnittstelle für KI-Assistenten) in der Community-Edition.

Stand 16.12.2026. Quelle: [Release Notes 18.0.0 vom 02.12.2026](https://www.openproject.org/docs/release-notes/18-0-0/). Instanzen mit 17.x haben diese Neuerungen noch nicht.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| Antwort `401`, Meldung „You did not provide the correct credentials.“ | Token falsch kopiert, abgelaufen oder `apikey:` fehlt vor dem Token | `-u "apikey:$TOKEN"` prüfen, neues Token anlegen |
| Antwort `403` | Konto darf das nicht (z. B. Arbeitspakete im Projekt anlegen) oder API abgeschaltet | Rolle im Projekt prüfen, Administration fragen |
| Antwort `404` | Projekt-ID falsch oder Projekt für das Konto nicht sichtbar | ID aus der Projektliste der API übernehmen |
| Antwort `415` | Kopfzeile `Content-Type: application/json` fehlt beim `POST` | `-H "Content-Type: application/json"` ergänzen |
| Antwort `422` mit Feldname in `message` | Pflichtwert fehlt oder ist ungültig, z. B. leerer Titel oder Typ im Projekt nicht aktiv | Typ-ID aus `/api/v3/projects/{id}/types` nehmen, `subject` füllen |
| `curl: (6) Could not resolve host` | Platzhalter `openproject.example` nicht ersetzt | eigene Instanzadresse einsetzen |
| `python3: command not found` | Python fehlt | `\| python3 -m json.tool` weglassen, Antwort kommt dann in einer Zeile |

## Fazit

- Die API v3 liest und schreibt alles, was in der Oberfläche steht; Anmeldung per API-Token mit den Rechten des eigenen Kontos.
- Webhooks melden Ereignisse nach außen, `OP#<ID>` im Merge Request verknüpft GitLab mit dem Arbeitspaket.
- Wiederkehrendes Abtippen zwischen Pipeline, Scanner, Chat und Buchhaltung ist ein Fall für API und Webhooks.

In der Übung entsteht ein Arbeitspaket „Pipeline fehlgeschlagen“ per `curl` im eigenen Teilprojekt „Infrastruktur“.
