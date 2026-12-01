# AoC26

Lösungen zum Advent of Code 2026, ausführbar über [pixi](https://pixi.sh).

*README verfasst von Claude (Anthropic).*

## Anforderungen

- Jeder Tag hat ein eigenes Unterverzeichnis: `01/`, `02/`, ...
- Die Programmiersprache ist frei wählbar, hier wird Python verwendet.
- `pixi.toml` und `pixi.lock` liegen im Wurzelverzeichnis.
- Jeder Tag läuft mit einem einzigen Befehl.
- Die letzten beiden Ausgabezeilen sind die Lösungen von Teil 1 und Teil 2.
- Die Plattform `linux-64` muss unterstützt werden.

## Projektstruktur

```
aoc26/
├── .gitignore
├── pixi.toml
├── pixi.lock
├── 01/
│   ├── solution.py
│   └── input.txt      (nicht im Repo, per .gitignore ausgeschlossen)
├── 02/
│   ├── solution.py
│   └── input.txt      (nicht im Repo)
└── ...
```

Konventionen:

- In jedem Tagesverzeichnis liegt eine `solution.py`. Sie bekommt den Pfad zur Eingabedatei als erstes Argument (`sys.argv[1]`), berechnet beide Teile und gibt sie als letzte zwei Zeilen aus.
- Der persönliche Puzzle-Input liegt als `input.txt` im jeweiligen Tagesverzeichnis. Er darf nie veröffentlicht werden und ist deshalb per `.gitignore` (`input*.txt`) vom Repo ausgeschlossen.
- Beispieleingaben aus der Aufgabenstellung heißen `example.txt` und dürfen eingecheckt werden.

## Setup

Voraussetzung ist eine installierte Pixi-Installation. Die Umgebung (Python 3.15.x) wird beim ersten Aufruf von `pixi run` automatisch aus `pixi.lock` aufgebaut.

Der Task `solve` ist in der `pixi.toml` definiert:

```toml
[tasks]
solve = { cmd = "python {{ day }}/solution.py {{ input }}", args = ["day", "input"] }
```

## Ausführen

```
pixi run solve <tag> <pfad/zur/input.txt>
```

Beispiel:

```
pixi run solve 03 03/input.txt
```

Die Ausgabe endet mit zwei Zeilen: erst die Lösung von Teil 1, dann die von Teil 2.

## Neuen Tag hinzufügen

1. Verzeichnis anlegen, z. B. `mkdir 04`.
2. Den persönlichen Puzzle-Input als `04/input.txt` ablegen.
3. `04/solution.py` schreiben (Eingabe aus `sys.argv[1]` lesen, am Ende beide Ergebnisse mit `print` ausgeben).
4. Mit `pixi run solve 04 04/input.txt` ausführen.

## Hinweise

- Nach Änderungen an Abhängigkeiten oder Plattformen in `pixi.toml` die `pixi.lock` aktualisieren (`pixi lock`) und mit einchecken.
- In `pixi.toml` muss unter `platforms` der Eintrag `linux-64` stehen.
- Sollen einzelne Tage in einer anderen Sprache gelöst werden, braucht es einen Dispatcher im Wurzelverzeichnis, der je Tag den passenden Befehl startet.
