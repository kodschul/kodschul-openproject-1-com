# Projektstand per Skript nachziehen

Das Skript `stand.py` baut das Programm „Plattform <Kürzel>“ aus dem [Szenario](../szenario-plattform-2027.md) in OpenProject bis zu einem bestimmten Lab auf. Es arbeitet über die Programmierschnittstelle (API) von OpenProject, so wie in Lab 6.1 beschrieben. Wofür: Wer ein Lab verpasst hat oder einen durcheinander geratenen Stand hat, macht mit dem nächsten Lab weiter, ohne alles nachzuklicken.

- **Kürzel:** eigene Initialen, z. B. `AB`; daraus entsteht „Plattform AB“. Das Skript legt immer ein neues Programm an, ein bestehendes ändert es nicht.
- **API-Token:** persönlicher Zugangsschlüssel, mit dem das Skript im Namen des eigenen Kontos arbeitet; wie ein Passwort behandeln.
- **Ausführen:** im Terminal (macOS: Programm „Terminal“, Windows: „Eingabeaufforderung“ oder PowerShell, dort `python` statt `python3`) in den Ordner `project/stand` wechseln und den Aufruf unten eingeben.

## Starter und fertiger Stand

| Begriff | Bedeutung | Aufruf |
| --- | --- | --- |
| Starter eines Labs | Stand vor dem Lab = nach dem vorherigen Lab | `--nach 3.1` für Lab 3.2 |
| Fertiger Stand eines Labs | Stand nach dem Lab, zum Vergleichen | `--nach 3.2` für Lab 3.2 |
| Alles | kompletter Stand, den das Skript anlegen kann (bis Lab 5.1) | `--nach 9` |

Der fertige Stand jedes Labs ist zusätzlich in der jeweiligen `-sol.md` beschrieben.

## Voraussetzungen

- Python 3.9 oder neuer, nur Standardbibliothek, keine Installation nötig.
- API-Token: `Konto → Zugriffstoken → API → + API-Token` (engl. „Account settings → Access tokens“).
- Recht, Projekte anzulegen. Für `--personen` und `--loeschen` sind Administratorrechte nötig.

## Aufrufe

```bash
# einmalig: die fiktiven Personen Lena Berger, Tom Krause, Aylin Demir anlegen (Administration)
python3 stand.py --url https://openproject.example --token "$TOKEN" --personen

# Programm „Plattform AB“ im Stand nach Lab 3.1 anlegen (= Starter für Lab 3.2)
python3 stand.py --url https://openproject.example --token "$TOKEN" --kuerzel AB --nach 3.1

# Programm „Plattform AB“ wieder löschen
python3 stand.py --url https://openproject.example --token "$TOKEN" --kuerzel AB --loeschen
```

`https://openproject.example` durch die Adresse der eigenen Instanz ersetzen, `$TOKEN` durch das API-Token.

## Was das Skript je Lab anlegt

| Nach Lab | Zusätzlich angelegt |
| --- | --- |
| 1.3 | Programm mit Teilprojekten „Infrastruktur“ und „Self-Service-Portal“ (Module danach von Hand prüfen: Projekteinstellungen → Module) |
| 2.1 | Phasen und Aufgaben mit Aufwand |
| 2.2 | Lena Berger, Tom Krause, Aylin Demir als Mitglieder, Aufgaben zugewiesen |
| 3.1 | Termine der Aufgaben, Meilensteine „Go-Live Infrastruktur“ und „Go-Live Portal“ |
| 3.2 | Kette I1 → I2 → I3 → I4 → I5 als Vorgänger/Nachfolger, automatische Terminplanung (die Verlängerung von I1 bleibt Handarbeit) |
| 3.3 | „Prototyp bauen“ an Tom Krause umverteilt |
| 5.1 | drei Zeitbuchungen (Datum: Tag des Skriptlaufs, Aktivität: Standard der Instanz) |

Boards (Lab 4.1), Wiki (Lab 4.2), Bericht (Lab 5.2) und Vorlage (Lab 5.3) entstehen nur in der Oberfläche; die Schritte stehen in den Übungen.

## Typische Fehler

| Symptom | Ursache | Lösung |
| --- | --- | --- |
| `API-Fehler 401` | Token falsch oder abgelaufen | neues API-Token anlegen |
| `API-Fehler 403` | Recht fehlt (Projekt anlegen, Personen anlegen) | Administration um das Recht bitten |
| Meldung „Programm … existiert schon“ oder `API-Fehler 422` | Programm mit diesem Kürzel gibt es schon | anderes Kürzel oder vorher `--loeschen` |
| Typ „Task“, „Phase“ oder „Milestone“ nicht gefunden | Das Skript sucht die Typen unter ihren englischen Standardnamen; in der Instanz anders benannt oder im Projekt nicht aktiv | Typen unter `Administration → Arbeitspakete → Typen` prüfen lassen |
| Rolle „Member“/„Mitglied“ nicht gefunden (ab `--nach 2.2`) | Projektrolle in der Instanz anders benannt | Rollennamen bei der Administration erfragen |
| `python3` nicht gefunden | Python nicht installiert oder unter Windows als `python` aufrufbar | `python` versuchen oder Python 3 installieren lassen |
