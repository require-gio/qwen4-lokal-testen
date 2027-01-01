# Qwen 4 lokal gegen Claude: fünf Programmieraufgaben zum Nachstellen

Kann ein kostenloses Modell auf einem MacBook von 2021 echte Programmierarbeit erledigen? Hier findest du fünf Aufgaben in bestehendem Code, automatische Prüfungen und ein Skript, mit dem du es auf deinem Mac selbst ausprobierst. Beide Modelle arbeiten in Claude Code, mit denselben Werkzeugen und Aufträgen.

**Die vier Aufgaben an der echten App aus dem Video** findest du unter [unname](unname/README.md), mit allen Befehlen und den Aufträgen zum Kopieren.

## Ergebnis

Gemessen auf einem MacBook Pro mit M1 Max und 64 GB, Zeit bis zur fertigen Lösung:

| Aufgabe | Claude Opus | Qwen 4 in oMLX | Qwen 4 in Ollama |
|---|---|---|---|
| 1 Fehler finden | 30 und 32 s | 190 und 191 s | 198 und 293 s |
| 2 Umbau auf Decimal | 93 und 95 s | 255 und 503 s | 315 und 713 s |
| 3 Kontoauszug einlesen | 85 und 92 s | 301 und 357 s | 267 und 551 s |
| 4 Langsamen Code beschleunigen | 83 und 89 s | 187 und 848 s | zweimal Zeitgrenze * |
| 5 Mahnwesen bauen | 42 und 63 s | 249 und 564 s | 220 und 341 s |
| **Bestanden** | **5 von 5, zweimal** | **5 von 5, zweimal** | **5 von 5, zweimal** |

\* Nach 20 Minuten abgebrochen, der Code war da beide Male schon richtig.

- **Qwen 4 schafft es, braucht aber deutlich länger:** in oMLX insgesamt etwa fünfmal, in Ollama sechs- bis neunmal so lange wie Claude.
- **Es klappt auch in OpenCode.** Dort bestand Qwen 4 in oMLX ebenfalls alle fünf Aufgaben, in ähnlicher Zeit (ein Durchgang).
- **Die Fassung des Modells entscheidet.** Mit `Qwen4-35B-A3B-4bit-text`, ebenfalls 4 Bit, waren es in drei Durchgängen jeweils nur 3 von 5. Das Modell dachte oft minutenlang nach, ohne Code zu schreiben.
- **Vorsicht mit den Zahlen:** Es sind nur zwei Läufe je Aufgabe, und die Zeiten schwanken stark. Details und Rohwerte stehen in [`ergebnisse/`](ergebnisse/README.md).

## Das brauchst du

- Mac mit Apple-Chip. Getestet sind 64 GB Arbeitsspeicher, für weniger habe ich keine Messwerte.
- 40 GB freier Speicherplatz
- [Claude Code](https://code.claude.com/docs), Python 3 und [Homebrew](https://brew.sh)

## Nachstellen

**1. Projekt holen und prüfen.** Am Ende muss `7 passed` stehen.

```bash
git clone https://github.com/require-gio/qwen4-lokal-testen.git
cd qwen4-lokal-testen
python3 -m venv .venv && source .venv/bin/activate && pip install pytest
(cd projekt && python3 -m pytest -q)
```

**2. Modell laden und starten.** Nimm einen der beiden Wege.

<details open>
<summary><b>Weg A: oMLX</b> (war hier schneller)</summary>

```bash
brew install --cask omlx
brew install hf
hf download mlx-community/Qwen4-35B-A3B-oQ4e-mtp --local-dir ~/.omlx/models/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
omlx serve --hot-cache-max-size 2GB --paged-ssd-cache-max-size 20GB
```

Das Fenster offen lassen. Die letzte Zeile begrenzt den Zwischenspeicher, sonst belegt er bis zu 100 GB auf der Festplatte. Meldet oMLX `process memory limit exceeded`, schließe andere große Programme oder starte den Server zusätzlich mit `--memory-guard aggressive`. Das hat hier bei vielen offenen Programmen geholfen.
</details>

<details>
<summary><b>Weg B: Ollama</b> (weniger Schritte, ab Version 0.40.22)</summary>

```bash
ollama pull qwen4:35b-a3b-dflash2-nvfp4
ollama create qwen4-code -f Modelfile
```

Das `Modelfile` stellt nur den Kontext auf 131.072 Token, der Standard war hier halb so groß.
</details>

**3. Aufgabe lösen lassen.** In einem neuen Fenster im Ordner `qwen4-lokal-testen`, dort zuerst `source .venv/bin/activate`:

```bash
# Weg A
python3 testen.py 1 --modell Qwen4-35B-A3B-oQ4e-mtp --url http://localhost:8000
# Weg B
python3 testen.py 1 --modell qwen4-code --url http://localhost:11434
# Zum Vergleich mit Claude, zählt auf dein Abo
python3 testen.py 1 --modell opus
```

Am Ende steht `BESTANDEN` oder `NICHT BESTANDEN` mit der Zeit. Für die anderen Aufgaben `1` durch `2` bis `5` ersetzen.

**4. Selbst damit arbeiten.** In deinem eigenen Projektordner:

```bash
omlx launch claude --model Qwen4-35B-A3B-oQ4e-mtp   # Weg A
ollama launch claude --model qwen4-code             # Weg B
```

## So funktioniert der Test

`testen.py` kopiert das Übungsprojekt, eine erfundene kleine Rechnungsverwaltung, und gibt dem Modell den Auftrag aus [`auftraege/`](auftraege). Danach laufen die Prüfungen aus [`pruefungen/`](pruefungen), die das Modell nicht lesen darf. Bei einem Fehler darf es bis zu dreimal nachbessern. Befehle laufen in der Sandbox von Claude Code und können nur im kopierten Projekt schreiben.

## Aufräumen

```bash
rm -r ~/.omlx/models/mlx-community/Qwen4-35B-A3B-oQ4e-mtp   # Weg A
ollama rm qwen4-code qwen4:35b-a3b-dflash2-nvfp4            # Weg B
```

Von [Giorgi Lomidze](https://www.youtube.com/@giorgi-ki). Das Video dazu folgt. Lizenz: [MIT](LICENSE)
