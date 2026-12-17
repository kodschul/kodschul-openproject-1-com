# Lab 6.1 – Lösung: Arbeitspaket per API anlegen und mit GitLab verknüpfen

Alle Befehle für bash. Die Beispielwerte gehören zum Programm „Plattform AB“; IDs, Namen und Zeiten sind in jeder Instanz andere. `https://openproject.example` steht für die eigene Instanz, `$TOKEN` für das eigene API-Token (API = Application Programming Interface, Programmierschnittstelle).

## Aufgabe 1: API-Token anlegen

Klickpfad: `Avatar → Konto → Zugriffstoken → API → + API-Token`, Name `Lab 6.1`, Ablauf 30 Tage, „Erstellen“. Danach zeigt OpenProject das Token genau einmal an.

![Anzeige des neu erzeugten API-Tokens mit Kopier-Symbol](https://www.openproject.org/docs/user-guide/account-settings/access-tokens/openproject_account_settings_access_tokens_api_generated-260b6158.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/account-settings/access-tokens/), abgerufen am 16.12.2026 · englische Oberfläche._

```bash
read -rs TOKEN     # Token einfügen, Enter
export TOKEN
echo ${#TOKEN}
```

Ausgabe (Beispiel, die Länge hängt vom Token ab):

```text
64
```

`read -rs` liest das Token unsichtbar ein, damit es weder auf dem Bildschirm noch im Befehlsverlauf der Shell steht.

## Aufgabe 2: Projekte per `curl` abfragen

```bash
curl -s -u "apikey:$TOKEN" "https://openproject.example/api/v3/projects?pageSize=100" \
  | python3 -c 'import json,sys
for p in json.load(sys.stdin)["_embedded"]["elements"]:
    print(p["id"], p["name"], "<-", p["_links"].get("parent", {}).get("title", "-"))'
```

Ausgabe (Beispiel):

```text
18 Plattform DEMO <- -
19 Infrastruktur <- Plattform DEMO
20 Self-Service-Portal <- Plattform DEMO
21 Plattform AB <- -
22 Infrastruktur <- Plattform AB
23 Self-Service-Portal <- Plattform AB
```

Projekt-ID für die nächsten Schritte: `22` (Infrastruktur unter Plattform AB). Jede Person hat ein eigenes „Infrastruktur“; erst das übergeordnete Projekt macht die Zeile eindeutig.

- `-s` blendet die Fortschrittsanzeige von `curl` aus, `-u "apikey:$TOKEN"` meldet sich mit dem Token an (Benutzername immer `apikey`).
- `?pageSize=100` holt bis zu 100 Projekte auf einmal statt nur der ersten Seite.

Vollständige Antwort für ein Projekt, gekürzt:

```bash
curl -s -u "apikey:$TOKEN" https://openproject.example/api/v3/projects/22 | python3 -m json.tool
```

```jsonc
{
  "_type": "Project",
  "id": 22,                              // Projekt-ID für weitere Aufrufe
  "identifier": "infrastruktur-ab",      // Kennung in der Adresse der Oberfläche
  "name": "Infrastruktur",               // Name in der Oberfläche
  "active": true,
  "_links": {
    "parent": { "href": "/api/v3/projects/21", "title": "Plattform AB" }  // übergeordnetes Projekt
    // weitere Links (types, versions, memberships …) sind hier unwichtig
  }
}
```

## Aufgabe 3: Arbeitspaket per API anlegen

Aktive Typen im Teilprojekt:

```bash
curl -s -u "apikey:$TOKEN" https://openproject.example/api/v3/projects/22/types \
  | python3 -m json.tool | grep -E '"(id|name)":'
```

Ausgabe (Beispiel einer Instanz mit englischen Typnamen):

```text
            "id": 1,
            "name": "Task",
            "id": 2,
            "name": "Milestone",
            "id": 3,
            "name": "Phase",
```

Typ-ID für eine Aufgabe: `1`. Je zwei Zeilen gehören zusammen (ID, Name).

Arbeitspaket anlegen:

```bash
curl -s -u "apikey:$TOKEN" -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "Pipeline fehlgeschlagen: Build 1842",
    "description": { "raw": "Automatisch gemeldet: Build 1842 auf main ist fehlgeschlagen." },
    "_links": { "type": { "href": "/api/v3/types/1" } }
  }' \
  https://openproject.example/api/v3/projects/22/work_packages \
  | python3 -m json.tool
```

| Teil | Bedeutung |
| --- | --- |
| `-X POST` | neues Objekt anlegen statt lesen |
| `-H "Content-Type: application/json"` | sagt dem Server, dass JSON (JavaScript Object Notation) folgt; ohne diese Zeile antwortet er mit `415` |
| `-d '{…}'` | Inhalt des neuen Arbeitspakets: Titel, Beschreibung, Typ als Verweis |
| `/projects/22/work_packages` | Projekt, in dem das Arbeitspaket entsteht |

Antwort (gekürzt):

```jsonc
{
  "_type": "WorkPackage",
  "id": 187,                                              // neue Nummer, in der Oberfläche #187
  "lockVersion": 0,
  "subject": "Pipeline fehlgeschlagen: Build 1842",       // Titel aus dem Aufruf
  "description": {
    "format": "markdown",
    "raw": "Automatisch gemeldet: Build 1842 auf main ist fehlgeschlagen."
    // "html": Darstellung für die Oberfläche, hier unwichtig
  },
  "startDate": null,
  "dueDate": null,
  "_links": {
    "self":    { "href": "/api/v3/work_packages/187", "title": "Pipeline fehlgeschlagen: Build 1842" },
    "type":    { "href": "/api/v3/types/1",     "title": "Task" },
    "status":  { "href": "/api/v3/statuses/1",  "title": "New" },          // Standardstatus der Instanz
    "project": { "href": "/api/v3/projects/22", "title": "Infrastruktur" }, // richtiges Teilprojekt
    "author":  { "href": "/api/v3/users/7",     "title": "Alex Beispiel" }  // Konto des Tokens
  }
  // weitere Felder (createdAt, updatedAt, percentageDone …) sind hier unwichtig
}
```

Gleichwertige Alternative ohne Projekt in der Adresse: `POST https://openproject.example/api/v3/work_packages` mit dem Projekt als Verweis im Inhalt:

```json
{
  "subject": "Pipeline fehlgeschlagen: Build 1842",
  "_links": {
    "project": { "href": "/api/v3/projects/22" },
    "type":    { "href": "/api/v3/types/1" }
  }
}
```

## Aufgabe 4: Arbeitspaket in der Oberfläche prüfen

- `Plattform AB → Infrastruktur → Arbeitspakete` zeigt nach dem Neuladen eine neue Zeile `187 · Task · Pipeline fehlgeschlagen: Build 1842 · New`.
- `https://openproject.example/work_packages/187` öffnet das Arbeitspaket direkt; die Beschreibung lautet „Automatisch gemeldet: Build 1842 auf main ist fehlgeschlagen.“
- Der Reiter „Aktivität“ nennt das eigene Konto als Autor.
- Ein API-Aufruf handelt immer im Namen des Token-Kontos, mit dessen Rechten.

Eine Pipeline in GitLab macht später genau denselben Aufruf aus Aufgabe 3, nur automatisch beim Fehlschlag und mit dem Link zum fehlgeschlagenen Lauf in der Beschreibung.

## Aufgabe 5: Merge Request mit dem Arbeitspaket verknüpfen

Titel des Merge Requests (MR, Antrag in GitLab, der Plattform für Quellcode und Pipelines, eine Code-Änderung zu übernehmen):

```text
OP#187 Build-Fehler in der Pipeline beheben
```

- `OP#187` verknüpft den Merge Request mit Arbeitspaket 187; der Rest des Titels beschreibt die Änderung wie gewohnt.
- Gleichwertig: die Adresse `https://openproject.example/work_packages/187` in die Beschreibung des Merge Requests schreiben.
- Nutzt die Instanz projektbezogene Kennungen (seit 17.5 optional), lautet der Verweis wie im Reiter „Code“ angegeben, z. B. `OP#DP-4`.

Ergebnis bei angebundenem GitLab: Der Reiter „Code“ im Arbeitspaket listet den Merge Request mit Status „Open“, Branch (Arbeitszweig im Code) und Pipeline-Status.

![Reiter CODE im Arbeitspaket mit Bereichen Issues, Merge requests, Branches und Commits](https://www.openproject.org/docs/system-admin-guide/integrations/gitlab-integration/gitlab-tab-84125954.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/system-admin-guide/integrations/gitlab-integration/), abgerufen am 16.12.2026 · englische Oberfläche._
