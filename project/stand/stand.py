#!/usr/bin/env python3
"""Baut das Nordwind-Programm „Plattform <KÜRZEL>" in OpenProject bis zu einem Lab-Stand auf.

Starter eines Labs = Stand nach dem vorherigen Lab. Beispiel: Starter für Lab 3.2 = --nach 3.1.

    python3 stand.py --url http://localhost:8080 --token <API-TOKEN> --kuerzel DEMO --nach 3.1
    python3 stand.py --url ... --token ... --personen          # Beispielpersonen einmalig anlegen (Admin)
    python3 stand.py --url ... --token ... --kuerzel DEMO --loeschen

API-Token: Konto → Zugriffstoken → API. Für --personen und --loeschen sind Administratorrechte nötig.
Nur Python-Standardbibliothek.
"""
import argparse
import base64
import json
import sys
import time
import urllib.error
import urllib.request

PERSONEN = [  # fiktiv
    ("lena.berger", "Lena", "Berger"),
    ("tom.krause", "Tom", "Krause"),
    ("aylin.demir", "Aylin", "Demir"),
]

# Arbeitspakete: key, Teilprojekt, Typ, Titel, Eltern-key, Aufwand (h), Start, Ende, Person (nach Lab 2.2)
ARBEITSPAKETE = [
    ("rz", "infra", "Phase", "Aufbau Rechenzentrum", None, None, "2027-01-11", "2027-02-26", None),
    ("hw", "infra", "Task", "Server-Hardware bestellen", "rz", 4, "2027-01-11", "2027-01-13", "lena.berger"),
    ("rack", "infra", "Task", "Racks und Netzwerk installieren", "rz", 40, "2027-01-14", "2027-01-27", "lena.berger"),
    ("virt", "infra", "Task", "Virtualisierung einrichten", "rz", 32, "2027-01-28", "2027-02-08", "lena.berger"),
    ("sec", "infra", "Task", "Sicherheitsabnahme", "rz", 12, "2027-02-09", "2027-02-11", "tom.krause"),
    ("golive_i", "infra", "Milestone", "Go-Live Infrastruktur", None, None, "2027-02-12", "2027-02-12", None),
    ("port", "portal", "Phase", "Portal umsetzen", None, None, "2027-01-18", "2027-03-05", None),
    ("anf", "portal", "Task", "Anforderungen aufnehmen", "port", 16, "2027-01-18", "2027-01-22", "aylin.demir"),
    ("proto", "portal", "Task", "Prototyp bauen", "port", 40, "2027-01-25", "2027-02-05", "lena.berger"),
    ("login", "portal", "Task", "Anmeldung über zentrales Konto anbinden", "port", 24, "2027-02-08", "2027-02-12", "aylin.demir"),
    ("golive_p", "portal", "Milestone", "Go-Live Portal", None, None, "2027-03-05", "2027-03-05", None),
]
KETTE = ["hw", "rack", "virt", "sec", "golive_i"]  # Lab 3.2: Vorgänger → Nachfolger
UMVERTEILEN = ("proto", "tom.krause")             # Lab 3.3: Lena entlasten
BUCHUNGEN = [("rack", 3.5, "Racks aufgebaut"), ("virt", 2, "Cluster eingerichtet"), ("anf", 1.5, "Workshop Fachbereich")]  # Lab 5.1


class Api:
    def __init__(self, url, token):
        self.base = url.rstrip("/")
        self.auth = "Basic " + base64.b64encode(f"apikey:{token}".encode()).decode()

    def call(self, method, path, body=None, ok=(200, 201, 202, 204)):
        req = urllib.request.Request(self.base + path, method=method,
                                     data=json.dumps(body).encode() if body is not None else None)
        req.add_header("Authorization", self.auth)
        req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req) as r:
                raw = r.read()
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")
            try:
                detail = json.loads(detail).get("message", detail)
            except ValueError:
                pass
            sys.exit(f"API-Fehler {e.code} bei {method} {path}: {detail}")

    def get(self, path):
        return self.call("GET", path)

    def post(self, path, body):
        return self.call("POST", path, body)

    def patch(self, path, body):
        return self.call("PATCH", path, body)

    def find(self, path, prop, value):
        sep = "&" if "?" in path else "?"
        data = self.get(f"{path}{sep}pageSize=500")
        for el in data.get("_embedded", {}).get("elements", []):
            if el.get(prop) == value:
                return el
        return None


def link(href):
    return {"href": href}


def personen_anlegen(api):
    for login, first, last in PERSONEN:
        if api.find("/api/v3/users", "login", login):
            print(f"  vorhanden: {first} {last}")
            continue
        api.post("/api/v3/users", {"login": login, "firstName": first, "lastName": last,
                                   "email": f"{login}@nordwind.example", "status": "active",
                                   "password": "Nordwind-2027!", "admin": False})
        print(f"  angelegt: {first} {last}")


def projekt(api, name, ident, parent=None):
    body = {"name": name, "identifier": ident}
    if parent:
        body["_links"] = {"parent": link(f"/api/v3/projects/{parent['id']}")}
    p = api.post("/api/v3/projects", body)
    print(f"  Projekt: {name}")
    return p


TYP_NAMEN = {"Task": ("Task", "Aufgabe"), "Milestone": ("Milestone", "Meilenstein"), "Phase": ("Phase", "Sammelvorgang")}  # englisch oder deutsch angelegte Instanz


def typ_id(api, project, name):
    for n in TYP_NAMEN.get(name, (name,)):
        t = api.find(f"/api/v3/projects/{project['id']}/types", "name", n)
        if t:
            return t["id"]
    sys.exit(f"Typ „{'/'.join(TYP_NAMEN.get(name, (name,)))}\" ist im Projekt {project['name']} nicht aktiv (Projekteinstellungen → Typen).")


def nach(stand, lab):
    return stand >= lab


def bauen(api, k, stand):
    ident = f"plattform-{k.lower()}"
    if api.find("/api/v3/projects", "identifier", ident):
        sys.exit(f"Programm {ident} existiert schon. Anderes Kürzel wählen oder --loeschen.")
    if not nach(stand, 1.3):
        print("Stand vor Lab 1.3: nichts anzulegen.")
        return
    prog = projekt(api, f"Plattform {k}", ident)
    tp = {"infra": projekt(api, "Infrastruktur", f"infra-{k.lower()}", prog),
          "portal": projekt(api, "Self-Service-Portal", f"portal-{k.lower()}", prog)}
    if not nach(stand, 2.1):
        return

    wp = {}
    for key, t, typ, titel, eltern, aufwand, start, ende, _ in ARBEITSPAKETE:
        if typ == "Milestone" and not nach(stand, 3.1):
            continue
        body = {"subject": titel, "_links": {"type": link(f"/api/v3/types/{typ_id(api, tp[t], typ)}")}}
        if eltern:
            body["_links"]["parent"] = link(f"/api/v3/work_packages/{wp[eltern]['id']}")
        if aufwand:
            body["estimatedTime"] = f"PT{aufwand}H"
        if nach(stand, 3.1):
            if typ == "Milestone":
                body["date"] = start
            elif typ != "Phase":
                body["startDate"], body["dueDate"] = start, ende
        wp[key] = api.post(f"/api/v3/projects/{tp[t]['id']}/work_packages", body)
    print(f"  {len(wp)} Arbeitspakete")

    if nach(stand, 2.2):
        rolle = api.find("/api/v3/roles", "name", "Member") or api.find("/api/v3/roles", "name", "Mitglied")
        if not rolle:
            sys.exit("Rolle „Member\"/„Mitglied\" nicht gefunden.")
        nutzer = {}
        for login, _, _ in PERSONEN:
            u = api.find("/api/v3/users", "login", login)
            if not u:
                sys.exit("Beispielpersonen fehlen: einmalig mit --personen anlegen.")
            nutzer[login] = u
            for p in tp.values():
                api.post("/api/v3/memberships", {"_links": {"project": link(f"/api/v3/projects/{p['id']}"),
                                                           "principal": link(f"/api/v3/users/{u['id']}"),
                                                           "roles": [link(f"/api/v3/roles/{rolle['id']}")]}})
        for key, *_, person in ARBEITSPAKETE:
            if person and key in wp:
                if nach(stand, 3.3) and key == UMVERTEILEN[0]:
                    person = UMVERTEILEN[1]
                aktuell = api.get(f"/api/v3/work_packages/{wp[key]['id']}")
                api.patch(f"/api/v3/work_packages/{wp[key]['id']}",
                          {"lockVersion": aktuell["lockVersion"],
                           "_links": {"assignee": link(f"/api/v3/users/{nutzer[person]['id']}")}})
        print("  Mitglieder und Zuweisungen")

    if nach(stand, 3.2):
        for a, b in zip(KETTE, KETTE[1:]):
            api.post(f"/api/v3/work_packages/{wp[b]['id']}/relations",
                     {"type": "follows", "_links": {"to": link(f"/api/v3/work_packages/{wp[a]['id']}")}})
        for key in KETTE[1:]:
            aktuell = api.get(f"/api/v3/work_packages/{wp[key]['id']}")
            api.patch(f"/api/v3/work_packages/{wp[key]['id']}",
                      {"lockVersion": aktuell["lockVersion"], "scheduleManually": False})
        print("  Abhängigkeiten, automatische Terminplanung")

    if nach(stand, 5.1):
        for key, std, text in BUCHUNGEN:  # Aktivität: Standard der Instanz
            api.post("/api/v3/time_entries", {"hours": iso_hours(std),
                                              "spentOn": time.strftime("%Y-%m-%d"),
                                              "comment": {"raw": text},
                                              "_links": {"entity": link(f"/api/v3/work_packages/{wp[key]['id']}")}})
        print("  Zeitbuchungen")
    print(f"Fertig: {api.base}/projects/{ident}")


def iso_hours(h):
    stunden = int(h)
    minuten = round((h - stunden) * 60)
    return f"PT{stunden}H{minuten}M" if minuten else f"PT{stunden}H"


def loeschen(api, k):
    p = api.find("/api/v3/projects", "identifier", f"plattform-{k.lower()}")
    if not p:
        sys.exit("Programm nicht gefunden.")
    api.call("DELETE", f"/api/v3/projects/{p['id']}")
    print("Löschen gestartet (läuft im Hintergrund, inkl. Teilprojekte).")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", required=True)
    ap.add_argument("--token", required=True)
    ap.add_argument("--kuerzel")
    ap.add_argument("--nach", type=float, help="Stand nach Lab, z. B. 2.1; 9 = alles")
    ap.add_argument("--personen", action="store_true")
    ap.add_argument("--loeschen", action="store_true")
    a = ap.parse_args()
    api = Api(a.url, a.token)
    if a.personen:
        personen_anlegen(api)
    if a.loeschen:
        loeschen(api, a.kuerzel)
    elif a.kuerzel and a.nach is not None:
        bauen(api, a.kuerzel, a.nach)
    elif not a.personen:
        ap.error("--kuerzel und --nach angeben (oder --personen / --loeschen).")


if __name__ == "__main__":
    main()
