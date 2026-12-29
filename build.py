#!/usr/bin/env python3
"""Writes all pages in English and German: python3 build.py

Every text is a pair T(english, german), so the two languages can't drift apart.
"""
import hashlib
import json
import pathlib
from html import escape

ROOT = pathlib.Path(__file__).parent
SITE = "https://tools.jnk.io"
VERSION = {"dibby": "1.2.3", "diffy": "0.6.0"}
NAME = {"dibby": "Dibby", "diffy": "Diffy"}
ICON = {"dibby": "/img/dibby.png", "diffy": "/img/diffy.png"}
LANG = "en"


class T:
    def __init__(self, en, de): self.en, self.de = en, de
    def __str__(self): return getattr(self, LANG)


def home(): return "/" if LANG == "en" else "/de/"
def zipped(app): return f"/downloads/{NAME[app]}-{VERSION[app]}.zip"
def keys(text): return f"<kbd>{text}</kbd>" if text else ""


def shot(name, alt, width=1800, height=1103):
    return f"""<picture>
        <source srcset="/img/{name}-dark.webp" media="(prefers-color-scheme: dark)">
        <img src="/img/{name}-light.webp" width="{width}" height="{height}" alt="{escape(str(alt))}">
      </picture>"""


# MARK: Texts used on more than one page

TAGLINE = {
    "dibby": T("A database client that shows you the rows before you change them.", "Ein Datenbank-Client, der dir die Zeilen zeigt, bevor du sie änderst."),
    "diffy": T("A diff viewer that puts changes in the order they make sense.", "Ein Diff-Viewer, der Änderungen in eine sinnvolle Reihenfolge bringt."),
}
SUMMARY = {
    "dibby": T("Database client for MySQL, PostgreSQL, SQLite and Trino", "Datenbank-Client für MySQL, PostgreSQL, SQLite und Trino"),
    "diffy": T("Review, stage and commit git changes, and review pull requests", "Git-Änderungen prüfen, stagen und committen, dazu Pull Requests reviewen"),
}
DOWNLOAD = T("Download", "Laden:")
SHOTS = {
    "linked": ("dibby-linked", T("Dibby with two tables side by side. A customer is selected on the left, and the table on the right shows only that customer's orders.", "Dibby mit zwei Tabellen nebeneinander. Links ist eine Kundin ausgewählt, rechts stehen nur ihre Bestellungen.")),
    "preview": ("dibby-preview", T("An UPDATE statement in Dibby. Below it, the five products it would change, with new and current prices, and the note that nothing was changed.", "Ein UPDATE in Dibby. Darunter die fünf Produkte, die es ändern würde, mit neuem und aktuellem Preis und dem Hinweis, dass nichts geändert wurde.")),
    "chart": ("dibby-chart", T("A query for weekly revenue in Dibby, with its result as a line chart for app, store and web.", "Eine Abfrage zum Umsatz pro Woche in Dibby, das Ergebnis als Liniendiagramm für App, Laden und Web.")),
    "notebook": ("dibby-notebook", T("A notebook in Dibby titled “What does a new customer cost?”. A short query joins sign-ups from the shop with spending from the ads database, and a line chart shows the cost per month for search, social and video.", "Ein Notebook in Dibby mit dem Titel „What does a new customer cost?“. Eine kurze Abfrage verbindet Anmeldungen aus dem Shop mit Ausgaben aus der Werbedatenbank, ein Liniendiagramm zeigt die Kosten pro Monat für Suche, Social und Video.")),
    "branch": ("diffy-branch", T("Diffy comparing a branch with main. The files are listed with the entry point first and the test next to the code it covers. The diff is side by side.", "Diffy vergleicht einen Branch mit main. In der Dateiliste steht der Einstiegspunkt zuerst und der Test direkt beim Code, den er prüft. Der Diff ist zweispaltig.")),
    "review": ("diffy-review", T("A pull request in Diffy. A comment and its reply sit below the changed line they are about.", "Ein Pull Request in Diffy. Ein Kommentar und die Antwort stehen direkt unter der Zeile, um die es geht.")),
    "definition": ("diffy-definition", T("Diffy with a diff on the left and, beside it, the file that defines the method called in the change.", "Diffy mit einem Diff links und daneben der Datei, in der die aufgerufene Methode definiert ist.")),
}
HERO = {"dibby": "linked", "diffy": "branch"}
SPEC = {
    "dibby": [
        (T("Version", "Version"), VERSION["dibby"]),
        (T("Connects to", "Verbindet mit"), T("MySQL, PostgreSQL, SQLite, Trino, and MySQL through Grafana (read-only)", "MySQL, PostgreSQL, SQLite, Trino und MySQL über Grafana (nur lesend)")),
        (T("Needs", "Benötigt"), T("Apple silicon, macOS 15 or later", "Apple-Chip, macOS 15 oder neuer")),
        (T("Languages", "Sprachen"), T("English, German", "Deutsch, Englisch")),
        (T("Updates", "Updates"), T("Built in, installed when you quit. A beta channel has new versions first; for now it needs a GitHub token with access to the private repository", "Eingebaut, installiert beim Beenden. Ein Beta-Kanal hat neue Versionen zuerst, braucht aber vorerst ein GitHub-Token mit Zugriff auf das private Repository")),
    ],
    "diffy": [
        (T("Version", "Version"), VERSION["diffy"]),
        (T("Works with", "Arbeitet mit"), T("Any git repository, pull requests on Bitbucket Cloud and GitHub", "Jedem Git-Repository, Pull Requests auf Bitbucket Cloud und GitHub")),
        (T("Needs", "Benötigt"), T("macOS 26 or later, git", "macOS 26 oder neuer, git")),
        (T("Runs on", "Läuft auf"), T("Apple silicon", "Apple-Chip")),
        (T("Languages", "Sprachen"), T("English", "Englisch")),
        (T("Updates", "Updates"), T("Built in, from this website", "Eingebaut, über diese Website")),
    ],
}

# MARK: Main page

FEATURED = {
    "dibby": [
        (T("One notebook, all your databases", "Ein Notebook, alle Datenbanken"), T("Sign-ups in one database, ad spending in another? Query both, join the results on your Mac and put the chart next to your notes. A notebook is a Markdown file, so your team can read it and git can track it.", "Anmeldungen in der einen Datenbank, Werbeausgaben in der anderen? Frag beide ab, verbinde die Ergebnisse auf deinem Mac und stell das Diagramm neben deine Notizen. Ein Notebook ist eine Markdown-Datei: Dein Team kann es lesen, und git verfolgt jede Änderung."), ["⌃⌘ N"], "notebook"),
        (T("Try a write first", "Erst ansehen, dann schreiben"), T("Dibby lists the rows an UPDATE or DELETE would hit, with the new values next to the old ones. Nothing has changed until you run it.", "Dibby listet die Zeilen auf, die ein UPDATE oder DELETE treffen würde, mit den neuen Werten neben den alten. Geändert wird erst, wenn du es ausführst."), ["⌥⌘ Return"], "preview"),
        (T("Turn any result into a chart", "Aus jedem Ergebnis ein Diagramm"), T("Dibby picks a chart that fits the columns. Change the type, the series and the time steps from there, or go back to the rows.", "Dibby wählt ein Diagramm, das zu den Spalten passt. Typ, Reihen und Zeitschritte änderst du von dort aus, oder du gehst zurück zu den Zeilen."), ["⌃⌘ G"], "chart"),
    ],
    "diffy": [
        (T("Review pull requests from Bitbucket", "Pull Requests aus Bitbucket reviewen"), T("Read the threads right below their lines and answer there. Keep new comments as drafts on your Mac and post them together when you submit the review.", "Lies die Diskussionen direkt unter ihren Zeilen und antworte dort. Neue Kommentare bleiben als Entwürfe auf deinem Mac, bis du das Review abschickst."), [], "review"),
        (T("Look things up without leaving the diff", "Nachschlagen, ohne den Diff zu verlassen"), T("Diffy opens the definition of a name beside the change, and lists everywhere it is used. It says so when a match was only found by name.", "Diffy öffnet die Definition eines Namens neben der Änderung und listet alle Verwendungen auf. Wurde ein Treffer nur über den Namen gefunden, steht das dabei."), ["⌘ B", "⌥ F7"], "definition"),
    ],
}
VALUES = [
    (T("Show it before it happens", "Zeigen, bevor etwas passiert"),
     T("A tool should tell you what it is about to do while you can still say no. Dibby previews writes with the rows they hit. Diffy's submit button says how many comments it will post.", "Ein Werkzeug soll sagen, was es gleich tut, solange du noch Nein sagen kannst. Dibby zeigt vor dem Schreiben die betroffenen Zeilen. Diffy schreibt auf den Knopf, wie viele Kommentare es abschickt.")),
    (T("Your data stays yours", "Deine Daten bleiben deine"),
     T("No analytics and no JNK account. The apps talk to the servers you connect them to, and to GitHub for updates. Passwords and tokens are kept in the Keychain.", "Keine Analyse und kein JNK-Konto. Die Apps sprechen mit den Servern, mit denen du sie verbindest, und für Updates mit GitHub. Passwörter und Tokens liegen im Schlüsselbund.")),
    (T("Made for the Mac", "Für den Mac gemacht"),
     T("Written in Swift with Apple's own frameworks. No web views and no third-party code, so the apps are small and feel like the rest of your Mac.", "In Swift geschrieben, mit Apples eigenen Frameworks. Ohne Web-Ansichten und ohne fremden Code. So bleiben die Apps klein und fühlen sich an wie der Rest deines Macs.")),
    (T("Speed is a feature", "Tempo gehört dazu"),
     T("Waiting breaks a thought. Diffy shows how long each diff took to load, and Dibby how long each query ran, so slowness has nowhere to hide.", "Warten reißt aus dem Gedanken. Diffy zeigt, wie lange jeder Diff geladen hat, und Dibby, wie lange jede Abfrage lief. So kann sich nichts Langsames verstecken.")),
    (T("Hands on the keyboard", "Hände auf der Tastatur"),
     T("What you do often has a shortcut, and the menus show it. Dibby's shortcuts are made for German keyboards as well as US ones.", "Was du oft tust, hat ein Tastenkürzel, und es steht im Menü. Dibbys Kürzel funktionieren auf deutschen und US-Tastaturen.")),
    (T("Fit in, don't take over", "Mitspielen statt bestimmen"),
     T("Both apps use your own git, with your hooks and signing. A Dibby project is a folder of plain files that you can read, move and commit without Dibby.", "Beide Apps nutzen dein eigenes git, mit deinen Hooks und Signaturen. Ein Dibby-Projekt ist ein Ordner mit einfachen Dateien, die du auch ohne Dibby lesen, verschieben und committen kannst.")),
]

# MARK: Feature pages. A group is: id, short name, title, intro, picture, [(name, text, keys)]

GROUPS = {"dibby": [
    ("write", T("Writing", "Schreiben"), T("Change data without surprises", "Daten ändern ohne Überraschungen"),
     T("The dangerous part of a database client is the moment you press Run. Dibby puts a look at the data in front of it.", "Der heikle Moment in einem Datenbank-Client ist der Druck auf Ausführen. Dibby setzt einen Blick auf die Daten davor."), "preview", [
        (T("Preview", "Vorschau"), T("See the rows an UPDATE or DELETE would hit, and for an UPDATE the new values beside the old row. It lists up to 200 rows, and the count is always complete.", "Zeigt die Zeilen, die ein UPDATE oder DELETE treffen würde, beim UPDATE mit den neuen Werten neben der alten Zeile. Bis zu 200 Zeilen werden gezeigt, die Anzahl ist immer vollständig."), "⌥⌘ Return"),
        (T("Production mode", "Produktionsmodus"), T("Mark a connection as production and it turns red, starts with manual commit, and previews every UPDATE and DELETE by itself.", "Markierst du eine Verbindung als Produktion, wird sie rot, startet mit manuellem Commit und zeigt vor jedem UPDATE und DELETE von selbst die Vorschau."), ""),
        (T("Read-only connections", "Nur-Lesen-Verbindungen"), T("They refuse writes. You decide whether they can be unlocked for a while.", "Sie lehnen Schreibzugriffe ab. Du legst fest, ob sie sich für eine Weile entsperren lassen."), "⇧⌘ L"),
        (T("Edits you can review", "Änderungen zum Prüfen"), T("Edit cells, add and delete rows right in the table. They are collected, and you review them before they are submitted.", "Zellen ändern, Zeilen anlegen und löschen, direkt in der Tabelle. Dibby sammelt alles, und du prüfst es vor dem Abschicken."), "⌘ S"),
        (T("Transactions", "Transaktionen"), T("Switch a console to manual, look at the result, then commit or roll back.", "Stell eine Konsole auf manuell, sieh dir das Ergebnis an und bestätige es oder rolle es zurück."), "⌥⌘ T"),
        (T("Import in one piece", "Import am Stück"), T("Read CSV, JSON and Excel files into a table. Either all rows arrive or none, and an error names the row.", "Liest CSV-, JSON- und Excel-Dateien in eine Tabelle. Entweder kommen alle Zeilen an oder keine, und ein Fehler nennt die Zeile."), "⇧⌘ I"),
    ]),
    ("query", T("Queries", "Abfragen"), T("Stay in the query", "In der Abfrage bleiben"),
     T("The console is where the day goes. These keep you typing.", "In der Konsole vergeht der Tag. Damit bleibst du beim Tippen."), None, [
        (T("Variables", "Variablen"), T("Write :name or ${name} in a query and Dibby asks for the value when you run it. The last ones are filled in again.", "Schreib :name oder ${name} in eine Abfrage, und Dibby fragt beim Ausführen nach dem Wert. Die letzten sind schon eingetragen."), ""),
        (T("Run just a part", "Nur einen Teil ausführen"), T("If a statement contains other queries, Dibby asks which one to run and adds the table expressions it needs.", "Enthält ein Befehl weitere Abfragen, fragt Dibby, welche laufen soll, und ergänzt die nötigen Tabellenausdrücke."), "⌘ Return"),
        (T("Snippets", "Snippets"), T("Type a short name, press Tab, and fill in the blanks. Add your own, or share them in a project.", "Kurznamen tippen, Tab drücken, Lücken füllen. Eigene kommen dazu oder liegen geteilt im Projekt."), "⌘ J"),
        (T("Structure", "Struktur"), T("A long console becomes a list of its statements, named by the comment above each one.", "Eine lange Konsole wird zur Liste ihrer Befehle, benannt nach dem Kommentar darüber."), "⌘ 4"),
        (T("Formatting", "Formatieren"), T("Format SQL by your own rules, or by the rules of the project.", "Formatiert SQL nach deinen Regeln oder nach denen des Projekts."), "⌥⌘ L"),
        (T("Query log", "Abfrageprotokoll"), T("Everything that was sent to a server, with duration and row counts. Search it, or sort by the slowest.", "Alles, was an einen Server ging, mit Dauer und Zeilenzahl. Durchsuchbar, und sortierbar nach den langsamsten."), "⌘ Y"),
    ]),
    ("notebooks", T("Notebooks", "Notebooks"), T("Keep the whole analysis on one page", "Die ganze Analyse auf einer Seite"),
     T("Some questions take more than one query, and more than one server. A notebook holds the text, the SQL and the results together.", "Manche Fragen brauchen mehr als eine Abfrage und mehr als einen Server. Ein Notebook hält Text, SQL und Ergebnisse zusammen."), "notebook", [
        (T("Text, SQL and charts", "Text, SQL und Diagramme"), T("Every block has its own connection. The notebook is a Markdown file in your project. It only reads, and nothing runs until you say so.", "Jeder Block hat seine eigene Verbindung. Das Notebook ist eine Markdown-Datei in deinem Projekt. Es liest nur, und nichts läuft von selbst los."), "⌃⌘ N"),
        (T("Link data sources", "Datenquellen verknüpfen"), T("Use the values of one result in a query on another server, or join both results on your Mac.", "Nutz die Werte eines Ergebnisses in einer Abfrage auf einem anderen Server, oder verbinde beide Ergebnisse mit einem Join auf deinem Mac."), "⌘ L"),
        (T("Scripts", "Skripte"), T("A few lines of JavaScript turn rows into other rows. A script sees only the rows and inputs of the notebook, no files and no network.", "Ein paar Zeilen JavaScript machen aus Zeilen andere Zeilen. Ein Skript sieht nur die Zeilen und Eingaben des Notebooks, keine Dateien und kein Netzwerk."), ""),
    ]),
    ("rows", T("Rows", "Zeilen"), T("Follow the data", "Den Daten folgen"),
     T("Rows are rarely interesting alone. Dibby connects them to what belongs to them.", "Einzelne Zeilen sagen selten viel. Dibby verbindet sie mit dem, was dazugehört."), None, [
        (T("Linked tables", "Verknüpfte Tabellen"), T("Select a customer and the orders beside it follow, even on another connection. Dibby suggests links from foreign keys and column names.", "Wähl eine Kundin aus, und die Bestellungen daneben folgen, auch über zwei Verbindungen. Dibby schlägt Verknüpfungen aus Fremdschlüsseln und Spaltennamen vor."), "⌘ L"),
        (T("Saved views", "Gespeicherte Ansichten"), T("Keep a layout with its tables, filters, sorting and links, and open it again with one key.", "Behält eine Anordnung mit Tabellen, Filtern, Sortierung und Verknüpfungen und öffnet sie mit einem Tastendruck."), "⌥⌘ S"),
        (T("Filter by value", "Nach Werten filtern"), T("Each filter lists the most frequent values of its column with their counts. Pick some, or leave them out.", "Jeder Filter zeigt die häufigsten Werte seiner Spalte mit Anzahl. Wähl welche aus oder schließ sie aus."), "⌥⌘ V"),
        (T("Compare rows", "Zeilen vergleichen"), T("Put two results against each other, matched by key. Changed cells show the old and the new value.", "Stellt zwei Ergebnisse gegenüber, zugeordnet über den Schlüssel. Geänderte Zellen zeigen alten und neuen Wert."), "⌘ D"),
        (T("Transpose", "Transponieren"), T("Turn rows into columns when a table is wider than your screen.", "Macht aus Zeilen Spalten, wenn eine Tabelle breiter ist als dein Bildschirm."), "⌃⌘ T"),
        (T("Export", "Export"), T("CSV, Excel, JSON or INSERT statements, with the columns you choose and a preview. Several tables at once work too.", "CSV, Excel, JSON oder INSERT-Befehle, mit den Spalten deiner Wahl und einer Vorschau. Auch mehrere Tabellen auf einmal."), "⇧⌘ S"),
    ]),
    ("charts", T("Charts", "Diagramme"), T("See the shape of a result", "Ergebnisse als Bild"),
     T("One shortcut turns rows into a chart and back. No export to a spreadsheet in between.", "Ein Tastenkürzel macht aus Zeilen ein Diagramm und zurück. Ohne Umweg über eine Tabellenkalkulation."), "chart", [
        (T("Fits by itself", "Passt von selbst"), T("A line over time, bars for categories, one series for each value of a text column.", "Eine Linie über die Zeit, Balken für Kategorien, eine Reihe pro Wert einer Textspalte."), "⌃⌘ G"),
        (T("All rows, not just the loaded ones", "Alle Zeilen, nicht nur die geladenen"), T("Let the server group the whole table, with your filters applied.", "Der Server fasst auf Wunsch die ganze Tabelle zusammen, mit deinen Filtern."), ""),
        (T("No second axis", "Keine zweite Achse"), T("Values of very different size get a chart each, one under the other. Copy the image or save it as PNG or PDF.", "Sehr unterschiedlich große Werte bekommen je ein eigenes Diagramm untereinander. Das Bild lässt sich kopieren oder als PNG und PDF sichern."), ""),
    ]),
    ("schema", T("Schema", "Schema"), T("Understand the database", "Die Datenbank verstehen"),
     T("For the first day with an unknown schema, and for the bad day on production.", "Für den ersten Tag mit einem fremden Schema und den schlechten Tag auf Produktion."), None, [
        (T("Go to anything", "Überall hin"), T("One field finds every table, column, console, view and command.", "Ein Feld findet jede Tabelle, Spalte, Konsole, Ansicht und jeden Befehl."), "⌘ K"),
        (T("Diagrams", "Diagramme der Tabellen"), T("Tables and their foreign keys as a picture you can walk through with the arrow keys.", "Tabellen und ihre Fremdschlüssel als Bild, durch das du mit den Pfeiltasten gehst."), "⇧⌘ D"),
        (T("Compare schemas", "Schemas vergleichen"), T("Find what differs between two databases, also on different servers, and get the script that makes them alike. Running it is up to you. MySQL, PostgreSQL and SQLite.", "Findet Unterschiede zwischen zwei Datenbanken, auch auf verschiedenen Servern, und schreibt das Skript zum Angleichen. Ausführen musst du es selbst. Für MySQL, PostgreSQL und SQLite."), ""),
        (T("Server activity", "Serveraktivität"), T("Who runs what, for how long, and who blocks whom. Stop a query or a connection from there. MySQL and PostgreSQL.", "Wer führt was aus, wie lange, und wer blockiert wen. Abfragen und Verbindungen kannst du dort stoppen. Für MySQL und PostgreSQL."), "⌥⌘ A"),
    ]),
    ("projects", T("Projects", "Projekte"), T("Share queries, keep secrets", "Abfragen teilen, Geheimnisse behalten"),
     T("A Dibby project is a folder. Put it under git and your team has the same connections and queries.", "Ein Dibby-Projekt ist ein Ordner. Leg ihn unter git ab, und dein Team hat dieselben Verbindungen und Abfragen."), None, [
        (T("Plain files", "Einfache Dateien"), T("Consoles are .sql files, sorted by connection. Changes from a pull or another branch show up by themselves.", "Konsolen sind .sql-Dateien, sortiert nach Verbindung. Änderungen durch einen Pull oder Branch erscheinen von selbst."), ""),
        (T("Groups", "Gruppen"), T("Sort connections into folders, also inside each other.", "Sortiert Verbindungen in Ordner, auch ineinander."), ""),
        (T("Commit from Dibby", "Aus Dibby committen"), T("See what changed, write a message, commit and push. Dibby only ever commits files of the project.", "Änderungen ansehen, Nachricht schreiben, committen und pushen. Dibby committet nur Dateien des Projekts."), "⌥⌘ K"),
        (T("Passwords stay out", "Passwörter bleiben draußen"), T("They are kept in the Keychain. If the address of a connection changes in the file, Dibby asks before it sends the password there.", "Sie liegen im Schlüsselbund. Ändert sich die Adresse einer Verbindung in der Datei, fragt Dibby, bevor es das Passwort dorthin schickt."), ""),
        (T("Agents that ask", "Agenten, die fragen"), T("Switch on the MCP server and agents on your Mac can read through the connections you allow. Each write opens a window with the SQL and the rows it hits, and waits for you.", "Schalte den MCP-Server ein, und Agenten auf deinem Mac können über freigegebene Verbindungen lesen. Jeder Schreibzugriff öffnet ein Fenster mit dem SQL und den betroffenen Zeilen und wartet auf dich."), ""),
    ]),
], "diffy": [
    ("read", T("Reading", "Lesen"), T("Read changes like a story", "Änderungen lesen wie eine Geschichte"),
     T("An alphabetical file list makes you jump around. Diffy sorts the files so that each one prepares you for the next.", "Eine alphabetische Dateiliste lässt dich hin und her springen. Diffy sortiert die Dateien so, dass jede auf die nächste vorbereitet."), None, [
        (T("Reading order", "Lesereihenfolge"), T("Entry points such as controllers and commands first, the code behind them after, and each test next to the code it covers. A plain file tree is one key away.", "Zuerst Einstiegspunkte wie Controller und Commands, dann der Code dahinter, und jeder Test beim Code, den er prüft. Der normale Dateibaum ist einen Tastendruck entfernt."), "⇧⌘ E"),
        (T("Changed words", "Geänderte Wörter"), T("Within a changed line, the words that differ are marked.", "Innerhalb einer geänderten Zeile sind die Wörter markiert, die sich unterscheiden."), ""),
        (T("Next change", "Nächste Änderung"), T("Go from one change to the next, and with ⌥⌘ and the arrows from file to file.", "Von einer Änderung zur nächsten, und mit ⌥⌘ und den Pfeiltasten von Datei zu Datei."), "F7"),
        (T("Side by side", "Zweispaltig"), T("Or in one column. Both stay fast in long files.", "Oder in einer Spalte. Beides bleibt auch in langen Dateien schnell."), "⌘ U"),
        (T("Whole file", "Ganze Datei"), T("Open the unchanged lines around a change with a click, or show the entire file.", "Unveränderte Zeilen um eine Änderung öffnest du mit einem Klick, oder du zeigst gleich die ganze Datei."), "⌘ E"),
        (T("Always current", "Immer aktuell"), T("Save a file in your editor and the diff follows.", "Sicherst du eine Datei im Editor, zieht der Diff nach."), ""),
    ]),
    ("lookup", T("Navigation", "Navigation"), T("Look things up on the spot", "An Ort und Stelle nachschlagen"),
     T("A change calls something you don't know. Open it beside the diff, then carry on where you were.", "Eine Änderung ruft etwas auf, das du nicht kennst. Öffne es neben dem Diff und lies dann weiter, wo du warst."), "definition", [
        (T("Definition", "Definition"), T("Command-click a name, or press the shortcut. If it was only found by name, Diffy says so.", "Klick mit gedrückter Befehlstaste auf einen Namen oder nimm das Kürzel. Wurde nur der Name gefunden, sagt Diffy das."), "⌘ B"),
        (T("Usages", "Verwendungen"), T("Lists where a name is used, and filters as you type.", "Listet auf, wo ein Name verwendet wird, und filtert beim Tippen."), "⌥ F7"),
        (T("Class or symbol", "Klasse oder Symbol"), T("Jump to a class, method or constant by typing part of its name.", "Springt zu Klassen, Methoden oder Konstanten, ein Teil des Namens genügt."), "⌘ O"),
        (T("Files and text", "Dateien und Text"), T("Find a file with letters left out, or search the text of all files with ⇧⌘ F.", "Findet Dateien auch mit ausgelassenen Buchstaben und mit ⇧⌘ F Text in allen Dateien."), "⇧⌘ O"),
        (T("Language servers", "Sprachserver"), T("If you have one installed for PHP, TypeScript or JavaScript, Diffy asks it first. It runs in a sandbox and is never started from inside the project.", "Ist einer für PHP, TypeScript oder JavaScript installiert, fragt Diffy ihn zuerst. Er läuft in einer Sandbox und wird nie aus dem Projekt heraus gestartet."), ""),
        (T("Back and forward", "Vor und zurück"), T("⌥⌘ with the left and right arrow, as in a browser.", "⌥⌘ mit den Pfeiltasten links und rechts, wie im Browser."), ""),
    ]),
    ("commit", T("Commits", "Commits"), T("Commit exactly what you mean", "Genau das committen, was du meinst"),
     T("The best moment to split a commit is while you read it.", "Der beste Moment, einen Commit aufzuteilen, ist beim Lesen."), None, [
        (T("Single lines", "Einzelne Zeilen"), T("Stage a change, or only the lines you selected. ⇧⌘ S takes the whole file.", "Stagt eine Änderung oder nur die ausgewählten Zeilen. ⇧⌘ S nimmt die ganze Datei."), "⌥⌘ S"),
        (T("Fix an earlier commit", "Früheren Commit korrigieren"), T("Diffy shows which commit last touched the lines and folds your fix into it.", "Diffy zeigt, welcher Commit die Zeilen zuletzt geändert hat, und nimmt deine Korrektur darin auf."), "⌃⌘ F"),
        (T("Commit and push", "Committen und pushen"), T("Write the message with ⌘ K, then commit, or commit and push in one go.", "Nachricht mit ⌘ K schreiben, dann committen oder in einem Zug committen und pushen."), "⇧⌘ Return"),
        (T("Your git", "Dein git"), T("Diffy runs the git you have, so hooks and commit signing work as in the terminal.", "Diffy benutzt dein installiertes git. Hooks und signierte Commits funktionieren wie im Terminal."), ""),
        (T("Hands off your files", "Finger weg von deinen Dateien"), T("Diffy never writes to your working files and never forces a push.", "Diffy schreibt nie in deine Arbeitsdateien und erzwingt nie einen Push."), ""),
    ]),
    ("review", T("Pull requests", "Pull Requests"), T("Review where you can read", "Reviewen, wo sich gut lesen lässt"),
     T("Pull requests from Bitbucket Cloud open like any other comparison, with everything above still at hand.", "Pull Requests aus Bitbucket Cloud öffnen sich wie jeder andere Vergleich, mit allem von oben zur Hand."), "review", [
        (T("The list", "Die Liste"), T("Open pull requests with author, approvals and builds, next to your branches.", "Offene Pull Requests mit Autor, Freigaben und Builds, direkt neben deinen Branches."), ""),
        (T("Threads in place", "Diskussionen an ihrer Zeile"), T("Read, answer and resolve them below the line they are about.", "Lesen, beantworten und erledigen, direkt unter der Zeile, um die es geht."), ""),
        (T("Drafts", "Entwürfe"), T("Comments wait on your Mac, survive a restart, and follow their line when the author pushes again.", "Kommentare warten auf deinem Mac, überstehen einen Neustart und folgen ihrer Zeile, wenn neu gepusht wird."), "⌥⌘ C"),
        (T("One submit", "Einmal abschicken"), T("Comment, approve or request changes. The button says exactly what will be posted.", "Kommentieren, freigeben oder Änderungen anfordern. Auf dem Knopf steht genau, was abgeschickt wird."), ""),
        (T("Your token", "Dein Token"), T("It is kept in the Keychain. Nothing reaches Bitbucket that you didn't send.", "Es liegt im Schlüsselbund. Bei Bitbucket landet nur, was du abschickst."), ""),
    ]),
    ("places", T("Branches", "Branches"), T("Everything you have checked out", "Alles, was du ausgecheckt hast"),
     T("Work on several branches at once, and see them all in one window.", "Arbeite an mehreren Branches zugleich und sieh sie in einem Fenster."), None, [
        (T("Worktrees and branches", "Worktrees und Branches"), T("One field switches between worktrees, local and remote branches and pull requests.", "Ein Feld wechselt zwischen Worktrees, lokalen und entfernten Branches und Pull Requests."), "⌘ J"),
        (T("Pick the base", "Basis wählen"), T("Compare a branch with whatever you like, not only with main.", "Vergleicht einen Branch, womit du willst, nicht nur mit main."), ""),
        (T("One window per project", "Ein Fenster pro Projekt"), T("The projects window opens your recent ones.", "Das Projektfenster öffnet die zuletzt benutzten."), "⌘ N"),
    ]),
]}

DOTS_HOME = [("top", T("Start", "Start")), ("tools", T("Tools", "Werkzeuge")), ("dibby", "Dibby"), ("diffy", "Diffy"), ("values", T("Values", "Werte"))]

# MARK: Pieces


def spec(app):
    rows = "".join(f"\n        <div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in SPEC[app])
    return f'<dl class="spec">{rows}\n      </dl>'


def stage(app, level, more):
    name, alt = SHOTS[HERO[app]]
    second = f'<a class="more-link" href="{home()}{app}/">{T("All features", "Alle Funktionen")}</a>' if more else ""
    return f"""<div class="stage">
      <div class="wrap">
        <div class="head">
          <img src="{ICON[app]}" width="96" height="96" alt="">
          <{level} id="{app}-title">{NAME[app]}</{level}>
          <p>{TAGLINE[app]}</p>
          <div class="actions"><a class="button" href="{zipped(app)}" download>{T(f"Download {NAME[app]}", f"{NAME[app]} laden")}</a>{second}</div>
        </div>
        {shot(name, alt, 2480, 1520)}
      </div>
    </div>"""


def page(path, title, description, icon, dots, body):
    """path is the address without the language, such as "" or "dibby/"."""
    en, de = f"/{path}", f"/de/{path}"
    here = en if LANG == "en" else de
    rail = "".join(f'\n    <li><a href="#{i}"><span>{t}</span></a></li>' for i, t in dots)
    current = lambda app: ' aria-current="page"' if path == app + "/" else ""
    switch = f'<a href="{de}" hreflang="de" lang="de">Deutsch</a>' if LANG == "en" else f'<a href="{en}" hreflang="en" lang="en">English</a>'
    html = f"""<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{escape(str(description))}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121214" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{SITE}{here}">
<link rel="alternate" hreflang="en" href="{SITE}{en}">
<link rel="alternate" hreflang="de" href="{SITE}{de}">
<link rel="alternate" hreflang="x-default" href="{SITE}{en}">
<link rel="icon" href="{ICON[icon]}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{T("en_US", "de_DE")}">
<meta property="og:url" content="{SITE}{here}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{escape(str(description))}">
<meta property="og:image" content="{SITE}/img/share.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css?v=3">
<script src="/dots.js?v=3" defer></script>
</head>
<body id="top">
<header class="top"><div class="wrap">
  <a class="mark" href="{home()}">JNK</a>
  <nav aria-label="{T("Main", "Hauptnavigation")}">
    <a href="{home()}dibby/"{current("dibby")}>Dibby</a>
    <a href="{home()}diffy/"{current("diffy")}>Diffy</a>
    {switch}
  </nav>
</div></header>
<nav class="dots" aria-label="{T("Sections", "Abschnitte")}">
  <ol>{rail}
  </ol>
</nav>

<main>
{body}
</main>

<footer>
  <div class="wrap">
    <p>{T("To install, unzip the download and move the app to Applications. Both apps are signed and notarized by Apple.", "Zum Installieren den Download entpacken und die App in den Ordner Programme bewegen. Beide Apps sind signiert und von Apple beglaubigt.")}</p>
    <p class="links"><a href="{zipped("dibby")}" download>Dibby {VERSION["dibby"]}</a> <a href="{zipped("diffy")}" download>Diffy {VERSION["diffy"]}</a> <a href="https://github.com/JNK">GitHub</a></p>
  </div>
</footer>
</body>
</html>
"""
    file = ROOT / here.lstrip("/") / "index.html"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(html, encoding="utf-8")


def main_page():
    tools = "".join(f"""
      <li>
        <img src="{ICON[a]}" width="56" height="56" alt="">
        <h2><a href="{home()}{a}/">{NAME[a]}</a></h2>
        <p>{SUMMARY[a]}</p>
        <a class="get" href="{zipped(a)}" download aria-label="{T(f"Download {NAME[a]} {VERSION[a]}", f"{NAME[a]} {VERSION[a]} laden")}">{T(f"Download {VERSION[a]}", f"{VERSION[a]} laden")}</a>
      </li>""" for a in NAME)
    articles = ""
    for a in NAME:
        features = "".join(f"""
      <section class="feature">
        <div>
          <h3>{title}</h3>
          <p>{text}</p>{'<p class="keys">' + " ".join(map(keys, k)) + "</p>" if k else ""}
        </div>
        {shot(*SHOTS[picture])}
      </section>""" for title, text, k, picture in FEATURED[a])
        articles += f"""
  <article class="tool {a}" id="{a}" aria-labelledby="{a}-title">
    {stage(a, "h2", True)}
    <div class="wrap">{features}
      <p class="onward"><a href="{home()}{a}/">{T(f"Everything {NAME[a]} does", f"Alles, was {NAME[a]} kann")}</a></p>
    </div>
  </article>
"""
    values = "".join(f"\n      <li><h3>{t}</h3><p>{p}</p></li>" for t, p in VALUES)
    page("", T("JNK: native Mac tools for developers", "JNK: native Mac-Werkzeuge für Entwickler"),
         T("JNK makes native Mac tools for developers: Dibby, a database client for MySQL, PostgreSQL, SQLite and Trino, and Diffy, for reviewing and committing git changes.", "JNK macht native Mac-Werkzeuge für Entwickler: Dibby, einen Datenbank-Client für MySQL, PostgreSQL, SQLite und Trino, und Diffy zum Prüfen und Committen von Git-Änderungen."),
         "dibby", DOTS_HOME, f"""  <section class="opening wrap">
    <h1>{T("JNK makes native Mac tools for developers.", "JNK macht native Mac-Werkzeuge für Entwickler.")}</h1>
    <p>{T("A software studio with two tools so far: one for the database, one for the diff. Both are fast and made for the keyboard.", "Ein Software-Studio mit bisher zwei Werkzeugen: eins für die Datenbank, eins für den Diff. Beide sind schnell und für die Tastatur gemacht.")}</p>
  </section>

  <section class="index wrap" id="tools" aria-label="{T("Tools", "Werkzeuge")}">
    <ul>{tools}
    </ul>
  </section>
{articles}
  <section class="values wrap" id="values" aria-labelledby="values-title">
    <h2 id="values-title">{T("What every tool has to get right", "Was jedes Werkzeug können muss")}</h2>
    <ul>{values}
    </ul>
  </section>""")


def feature_page(a):
    groups = ""
    for ident, _, title, intro, picture, items in GROUPS[a]:
        rows = "".join(f"\n        <div><dt>{t} {keys(k)}</dt><dd>{p}</dd></div>" for t, p, k in items)
        groups += f"""
    <section class="group wrap" id="{ident}" aria-labelledby="{ident}-title">
      <div class="lead">
        <h2 id="{ident}-title">{title}</h2>
        <p>{intro}</p>
      </div>
      {shot(*SHOTS[picture]) if picture else ""}
      <dl class="items">{rows}
      </dl>
    </section>
"""
    b = "diffy" if a == "dibby" else "dibby"
    dots = [("top", NAME[a])] + [(g[0], g[1]) for g in GROUPS[a]] + [("details", T("Details", "Details"))]
    page(f"{a}/", {"dibby": T("Dibby: database client for the Mac", "Dibby: Datenbank-Client für den Mac"), "diffy": T("Diffy: git diffs and reviews on the Mac", "Diffy: Git-Diffs und Reviews auf dem Mac")}[a],
         f"{TAGLINE[a]} {SUMMARY[a]}.", a, dots, f"""  <article class="tool {a}" aria-labelledby="{a}-title">
    {stage(a, "h1", False)}
{groups}
    <section class="group wrap" id="details" aria-labelledby="details-title">
      <div class="lead">
        <h2 id="details-title">{T("Details", "Details")}</h2>
        <p><a class="get" href="{zipped(a)}" download>{T(f"Download {NAME[a]} {VERSION[a]}", f"{NAME[a]} {VERSION[a]} laden")}</a></p>
      </div>
      {spec(a)}
    </section>
  </article>
  <a class="other {b}" href="{home()}{b}/"><span class="wrap"><img src="{ICON[b]}" width="72" height="72" alt=""><strong>{NAME[b]}</strong> <span>{TAGLINE[b]}</span></span></a>""")


def latest(app):
    """latest.json tells installed copies which version is public. They work out the address of the zip themselves. Notes are optional."""
    data = (ROOT / zipped(app).lstrip("/")).read_bytes()
    about = {"version": VERSION[app], "sha256": hashlib.sha256(data).hexdigest()}
    notes = ROOT / "notes" / f"{app}-{VERSION[app]}.md"
    if notes.exists(): about["notes"] = notes.read_text(encoding="utf-8").strip()
    (ROOT / app / "latest.json").write_text(json.dumps(about, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


for app in NAME: latest(app)
for LANG in ("en", "de"):
    main_page()
    for app in NAME: feature_page(app)
