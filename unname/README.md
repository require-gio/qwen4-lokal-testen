# Die vier echten Aufgaben aus dem Video

Hier bekommt das Modell Arbeit an einer echten App: [unname](https://github.com/require-gio/unname) macht persönliche Daten in Dokumenten unkenntlich. Zeit bis zur fertigen Lösung, höchstens 60 Minuten, auf einem M1 Max mit 64 GB:

| Aufgabe | Claude Opus | Qwen 4 allein |
|---|---|---|
| [16 Prüfskript übersetzen](https://github.com/require-gio/unname/issues/16) | 2:18 | 9:22 |
| [13 Steuernummer mit Leerzeichen](https://github.com/require-gio/unname/issues/13) | 9:10 | 17:48 |
| [15 Tastenkürzel unter Windows](https://github.com/require-gio/unname/issues/15) | 9:37 | 59:46 |
| [14 Alltagswendungen](https://github.com/require-gio/unname/issues/14) | 7:44 | nicht fertig |
| 14 in kleinen Schritten geführt | | 12:10, 22:21 und 41:35 |

Außer den geführten Läufen ist jede Zeit ein einzelner Lauf. Bei dir kann es anders ausgehen.

## Vorbereiten

Modell und oMLX richtest du wie in der [Anleitung](../README.md#nachstellen) ein (Schritt 2, Weg A). Der Server muss laufen. Zusätzlich brauchst du [uv](https://docs.astral.sh/uv/) und Node.js ab 22.17.

```bash
git clone https://github.com/require-gio/unname.git
cd unname
git checkout 35e7e52          # für Aufgabe 13: git checkout 73f2d0e
(cd sidecar && uv sync)
(cd app && npm install)
```

Kontrolle, am Ende muss `63 passed` stehen:

```bash
(cd sidecar && uv run --frozen pytest -q tests/test_detection_suspicion.py)
```

## Claude Code mit Qwen starten

```bash
export CLAUDE_CODE_MAX_CONTEXT_TOKENS=100000
export CLAUDE_CODE_AUTO_COMPACT_WINDOW=100000
export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
omlx launch claude --model Qwen4-35B-A3B-oQ4e-mtp
```

Nimm den gleichen Ordner `unname`, in dem du die Kontrolle gemacht hast. Die ersten zwei Zeilen sind wichtig: Ohne sie wurde der Gesprächsverlauf so lang, dass dem Mac mit 64 GB nach 20 Minuten der Speicher ausging. Schließe auch andere große Programme. Mit Chrome und mehreren weiteren Programmen brauchte oMLX zusätzlich `--memory-guard aggressive`.

Die dritte Zeile schaltet Nutzungsdaten und Fehlerberichte an Anthropic ab. Auch ohne sie enthalten die Nutzungsdaten keinen Code. Beim Öffnen von Webseiten fragt Claude Code weiter bei Anthropic nach, ob die Adresse sicher ist ([Details](https://code.claude.com/docs/en/data-usage)).

## Allein lösen lassen

Kopiere den Text des Issues in Claude Code und warte ab.

## Geführt lösen, am Beispiel von Aufgabe 14

Starte für jeden Schritt ein frisches Gespräch mit `/clear`. Dauert einer länger als zehn Minuten, brich mit Esc ab und gib einen Hinweis.

1. [Plan verlangen](auftraege/1-plan.txt). **Lies ihn genau:** In allen drei Läufen wollte Qwen „November“ als einzelnes Wort eintragen. Das ist auch ein Nachname, und die App könnte ihn danach übersehen.
2. [Wortliste ändern](auftraege/2-aendern.txt). Der Auftrag enthält die Korrektur schon. Danach `git diff` ansehen.
3. [Tests schreiben](auftraege/3-testen.txt). Kommt nichts voran, hilft die [Fassung mit Hinweis](auftraege/3b-testen-mit-hinweis.txt).
4. [Abschließen](auftraege/4-abschliessen.txt).

Die Aufträge sind auf Englisch, weil das ganze Projekt auf Englisch entwickelt wird.
