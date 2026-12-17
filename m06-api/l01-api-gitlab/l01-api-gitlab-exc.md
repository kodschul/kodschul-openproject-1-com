# Lab 6.1 – Übung: Arbeitspaket per API anlegen und mit GitLab verknüpfen

**Ändert das Programm „Plattform <Kürzel>“?** Nur minimal — es kommt nur ein zusätzliches Arbeitspaket „Pipeline fehlgeschlagen“ im Teilprojekt „Infrastruktur“ hinzu; kein späteres Lab baut darauf auf.

## Ausgangslage

Bei Nordwind schlägt im Teilprojekt „Infrastruktur“ eine Pipeline (automatischer Bau- und Testlauf) fehl. Statt die Meldung von Hand abzutippen, soll ein Programm das Arbeitspaket über die API (Application Programming Interface, Programmierschnittstelle) von OpenProject anlegen. Die Übung spielt diesen Aufruf von Hand mit `curl` nach. Danach wird das Arbeitspaket mit einer Code-Änderung in GitLab verknüpft, der Plattform für Quellcode, Code-Prüfung und Pipelines.

- Diese Übung läuft im Kurs als Trainer-Demo. Allein nachvollziehbar ist sie mit einem Konto, das API-Token anlegen und im eigenen Projekt Arbeitspakete anlegen darf. Ohne diese Rechte (oder wenn die API der Instanz abgeschaltet ist) die Demo verfolgen und Aufgabe 5 bearbeiten.
- Arbeitsprojekt: das eigene Programm „Plattform <Kürzel>“ mit dem Teilprojekt „Infrastruktur“ aus Lab 1.3.
- Shell (Textfenster für Befehle): bash (macOS und Linux: Programm Terminal; Windows: Git Bash oder WSL, das Windows-Subsystem für Linux). `curl` (Programm für Web-Anfragen) ist dort vorhanden. Befehle aus den grauen Kästen kopieren, Platzhalter in `<…>` ersetzen, mit Enter ausführen.
- Python 3 dient nur dazu, die JSON-Antworten (JavaScript Object Notation, Textformat für Daten) lesbar einzurücken. Ohne Python den Teil `| python3 -m json.tool` weglassen.
- `https://openproject.example` in jedem Befehl durch die Adresse der eigenen Instanz ersetzen.
- Merge Request (MR): Antrag in GitLab, eine Code-Änderung zu übernehmen; der Verweis `OP#<ID>` im Titel verknüpft ihn mit einem Arbeitspaket.

## Aufgaben

### Aufgabe 1: API-Token anlegen

1. Öffne **Avatar** → **Konto** → **Zugriffstoken**.
2. Scrolle zum Bereich **API**.
3. Klicke **+ API-Token**.

![Bereich API in den Zugriffstoken mit Button „+ API token“](https://www.openproject.org/docs/user-guide/account-settings/access-tokens/openproject_account_settings_access_tokens_api-8b836aec.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/account-settings/access-tokens/), abgerufen am 16.12.2026 · englische Oberfläche._

4. Gib als Namen `Lab 6.1` ein.
5. Wähle als **Ablauf** (Expiration) z. B. 30 Tage.
6. Klicke **Erstellen**.

![Dialog „Create new API token“ mit Feldern Token name und Expiration](https://www.openproject.org/docs/user-guide/account-settings/access-tokens/openproject_account_settings_access_tokens_api_create_new-81fd929d.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/user-guide/account-settings/access-tokens/), abgerufen am 16.12.2026 · englische Oberfläche._

7. Kopiere das angezeigte Token; es erscheint nur einmal.
8. Führe die Befehle in der Shell aus und füge das Token bei `read` ein:

   ```bash
   read -rs TOKEN     # Token einfügen, Enter drücken (Eingabe bleibt unsichtbar)
   export TOKEN
   echo ${#TOKEN}     # zeigt nur die Länge des Tokens, nicht das Token selbst
   ```

Hinweis: Ein kurzer Ablauf begrenzt den Schaden, falls das Token in falsche Hände gerät.

Hinweis: `read -rs` übergibt das Token der Shell, ohne dass es im Befehlsverlauf landet.

### Aufgabe 2: Projekte per `curl` abfragen

1. Führe den Befehl aus; er zeigt je Projekt ID, Name und übergeordnetes Projekt:

   ```bash
   curl -s -u "apikey:$TOKEN" "https://openproject.example/api/v3/projects?pageSize=100" \
     | python3 -c 'import json,sys
   for p in json.load(sys.stdin)["_embedded"]["elements"]:
       print(p["id"], p["name"], "<-", p["_links"].get("parent", {}).get("title", "-"))'
   ```

2. Suche die Zeile `Infrastruktur <- Plattform <Kürzel>`.
3. Notiere die Zahl am Zeilenanfang als Projekt-ID.

Hinweis: Die vollständige Antwort für ein Projekt zeigt dieser Befehl:

```bash
curl -s -u "apikey:$TOKEN" https://openproject.example/api/v3/projects/<PROJEKT-ID> | python3 -m json.tool
```

### Aufgabe 3: Arbeitspaket per API anlegen

1. Führe den Befehl aus; er zeigt die im Teilprojekt aktiven Typen:

   ```bash
   curl -s -u "apikey:$TOKEN" https://openproject.example/api/v3/projects/<PROJEKT-ID>/types \
     | python3 -m json.tool | grep -E '"(id|name)":'
   ```

2. Notiere die ID des Typs „Task“ bzw. „Aufgabe“.
3. Ersetze im folgenden Befehl `<PROJEKT-ID>` und `<TYP-ID>` durch die notierten Zahlen.
4. Führe den Befehl aus:

   ```bash
   curl -s -u "apikey:$TOKEN" -X POST \
     -H "Content-Type: application/json" \
     -d '{
       "subject": "Pipeline fehlgeschlagen: Build 1842",
       "description": { "raw": "Automatisch gemeldet: Build 1842 auf main ist fehlgeschlagen." },
       "_links": { "type": { "href": "/api/v3/types/<TYP-ID>" } }
     }' \
     https://openproject.example/api/v3/projects/<PROJEKT-ID>/work_packages \
     | python3 -m json.tool
   ```

5. Suche in der Antwort die Felder `id`, `subject` und `_links.project.title`.
6. Notiere die `id`.

Hinweis: `id` ist die Nummer des neuen Arbeitspakets, `subject` der Titel, `_links.project.title` das Projekt.

### Aufgabe 4: Arbeitspaket in der Oberfläche prüfen

1. Öffne **Plattform <Kürzel>** → **Infrastruktur** → **Arbeitspakete**.
2. Lade die Seite neu.
3. Öffne das Arbeitspaket „Pipeline fehlgeschlagen: Build 1842“.
4. Prüfe **Typ** und **Beschreibung**.
5. Prüfe im Reiter **Aktivität**, dass das eigene Konto als Autor steht.

Hinweis: Direkt erreichbar ist das Arbeitspaket unter `https://openproject.example/work_packages/<ID>`.

### Aufgabe 5: Merge Request mit dem Arbeitspaket verknüpfen

1. Suche im Bild, wo verknüpfte Merge Requests im Arbeitspaket erscheinen.
2. Lies im Bild ab, wie der Verweis lautet.

![Reiter CODE im Arbeitspaket mit Hinweis auf den Verweis OP#388 und drei verknüpften Merge Requests](https://www.openproject.org/docs/system-admin-guide/integrations/gitlab-integration/openproject-system-guide-gitlab-integration-mr-status-8e604393.png)

_Quelle: OpenProject-Dokumentation (https://www.openproject.org/docs/system-admin-guide/integrations/gitlab-integration/), abgerufen am 16.12.2026 · englische Oberfläche._

3. Schreibe einen Titel nach dem Muster `OP#<ID> <Was der Merge Request ändert>`.
4. Nur mit GitLab-Anbindung: Lege den Merge Request in GitLab mit diesem Titel an.
5. Nur mit GitLab-Anbindung: Öffne im Arbeitspaket den Reiter **Code**.

Hinweis: Beispiel `OP#187 Build-Fehler in der Pipeline beheben`; `OP` in Großbuchstaben, `op#187` verknüpft nicht.

Hinweis: Die GitLab-Anbindung steht unter `Administration → Repositories` (ab 18.0).

## Checkpoint

- `echo ${#TOKEN}` zeigt eine Zahl größer 0.
- Die Projektliste aus Aufgabe 2 enthält „Plattform <Kürzel>“ und darunter „Infrastruktur“.
- Die Antwort aus Aufgabe 3 beginnt mit `"_type": "WorkPackage"` und enthält eine neue `id`.
- Die Arbeitspaketliste von „Infrastruktur“ zeigt „Pipeline fehlgeschlagen: Build 1842“.

## Abschlusskriterien

- Ein Arbeitspaket „Pipeline fehlgeschlagen: Build 1842“ mit Beschreibung liegt im eigenen Teilprojekt „Infrastruktur“, Autor ist das eigene Konto.
- Ein Merge-Request-Titel der Form `OP#<ID> …` mit der echten Nummer dieses Arbeitspakets liegt vor.

## Fallback

- Kein Recht für API-Token, API abgeschaltet oder kein Terminal: die Trainer-Demo verfolgen und Aufgabe 5 mit der Nummer des Demo-Arbeitspakets bearbeiten. Einschränkung: Aufgaben 1–4 sind dann nur gesehen, nicht selbst ausgeführt.
- Keine GitLab-Anbindung in der Instanz: Aufgabe 5 endet beim notierten Titel; der Reiter „Code“ ist nur im Bild zu sehen.
- Token versehentlich geteilt: unter `Konto → Zugriffstoken → API` löschen und neu anlegen.

## Aufräumen nach der Übung

- Das Test-Arbeitspaket „Pipeline fehlgeschlagen: Build 1842“ auf einen geschlossenen Status setzen statt löschen: Gelöschte Arbeitspakete lassen sich nicht einfach wiederherstellen.
- Das Token `Lab 6.1` unter `Avatar → Konto → Zugriffstoken → API` löschen, wenn es nicht mehr gebraucht wird; im Terminal `unset TOKEN` eingeben.
