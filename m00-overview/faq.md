# FAQ

## Ist OpenProject ein Ersatz für Jira?

- Für Projekte mit Plan, Struktur und Zeiterfassung: ja.
- Für große Software-Teams mit fein geregelten Abläufen und vielen Zusatz-Apps ist Jira stärker.
- Details: [Lab 1.1](../m01-projects/l01-overview/l01-overview-thx.md)

## Was kostet OpenProject?

- Community kostenlos, Enterprise ab 5,95 € je Person und Monat (Basic, Stand 16.12.2026).
- Programme, Portfolios und Ressourcenmanagement brauchen Enterprise Premium; Teamplaner und Baseline mit frei gewähltem Stichtag Enterprise Basic.
- Alles, was die Übungen brauchen, läuft in der kostenlosen Community-Edition.
- Details: [Lab 1.1](../m01-projects/l01-overview/l01-overview-thx.md)

## Woran ist eine Enterprise-Funktion zu erkennen?

- Ohne passende Lizenz zeigt OpenProject statt der Funktion einen Hinweis auf die Enterprise-Edition, oder der Eintrag fehlt.
- Welche Stufe die eigene Instanz hat, weiß die Administration.

## Welche Version läuft bei uns?

- Administration → Information zeigt die Version (nur für die Administration sichtbar).
- Neue Versionen erscheinen etwa alle vier Wochen; Menüs können von den Bildern abweichen.

## Wo werden Stunden gebucht?

- Am untersten Arbeitspaket, also an der Aufgabe, nicht an Phase oder Programm.
- Details: [Lab 5.1](../m05-time-reports/l01-time-tracking/l01-time-tracking-thx.md)

## Gibt es Tage statt Stunden?

- Nein, Zeiten werden nur in Stunden erfasst, z. B. `1.5h`, `90m` oder `1:30`.

## Warum verschiebt sich ein Termin nicht mit?

- Das Arbeitspaket steht auf manueller Planung oder hat keinen Vorgänger.
- Details: [Lab 3.2](../m03-planning/l02-dependencies/l02-dependencies-thx.md)

## Was ist der Unterschied zwischen `#12` im Text und einer Beziehung?

- `#12` ist nur ein Link.
- Eine Beziehung (Vorgänger, Eltern-Kind) wirkt auf Termine.

## Lassen sich Jira-Projekte übernehmen?

- Jira Server und Data Center: eingebauter Jira Migrator (Beta).
- Jira Cloud: nur über CSV-Export oder eigene Skripte.
- Details: [Umstieg von Jira](../m06-api/01-jira-migration.md)

## Lassen sich Projekte exportieren und woanders einlesen?

- Arbeitspaketliste: Export als Excel, CSV oder PDF; Einlesen seit 18.0 per CSV-Import (`Projektkonfiguration → Arbeitspakete importieren`, nur Grundfelder).
- Ganze Instanz: `Administration → Backup` sichert Datenbank und Anhänge; Wiederherstellen übernimmt der Betrieb.
- Innerhalb einer Instanz: Projekt kopieren oder als Vorlage nutzen, siehe [Lab 5.3](../m05-time-reports/l03-templates/l03-templates-thx.md).

## Lassen sich die Zahlen in Power BI auswerten?

- Nicht direkt; die Daten kommen über Excel-Export oder die API.
- Details: [Lab 6.1](../m06-api/l01-api-gitlab/l01-api-gitlab-thx.md)

## Warum sehen die Bilder anders aus als die eigene Instanz?

- Die Bilder stammen aus der englischen OpenProject-Dokumentation, teils aus älteren Versionen.
- Englische Beschriftungen stehen im Handout in Klammern; die Sprache stellt `Avatar → Konto → Sprache` um ([Lab 1.2](../m01-projects/l02-navigation/l02-navigation-thx.md)).

## Ein Menüpunkt fehlt im Projekt. Warum?

- Das Modul ist im Projekt nicht aktiviert: `Projekteinstellungen → Module` ([Lab 1.3](../m01-projects/l03-structure/l03-structure-thx.md)).
- Oder die eigene Rolle hat das Recht nicht, z. B. Leser ([Lab 2.2](../m02-work-packages/l02-roles/l02-roles-thx.md)).

## Gilt eine Mitgliedschaft im Programm auch in den Teilprojekten?

- Nein, Mitglieder werden je Projekt aufgenommen; so bleiben Teilprojekte getrennt sichtbar.

## Lässt sich eine Änderung rückgängig machen?

- Einen Rückgängig-Knopf gibt es nicht. Der Reiter „Aktivität“ im Arbeitspaket zeigt alte und neue Werte; damit lässt sich der alte Stand von Hand wiederherstellen.
- Gelöschte Arbeitspakete sind nicht einfach wiederherstellbar: Erledigtes schließen statt löschen.

## Was tun, wenn ein Lab nicht fertig wurde?

- Den Stand per Skript nachziehen: [Projektstand per Skript](../project/stand/README.md).
