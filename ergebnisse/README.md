# Ergebnisse im Einzelnen

Gemessen am 30. und 31.12.2026 auf einem MacBook Pro (M1 Max, 64 GB, macOS 27.2.1, Netzteil) mit Claude Code 2.1.358, oMLX 0.8.9 und Ollama. Die Rohwerte liegen in [`roh/`](roh).

## Aufgaben

„Zeitgrenze“ heißt: nach 20 Minuten abgebrochen. Bestanden kann trotzdem sein, wenn der Code da schon richtig war.

| Durchgang | 1 | 2 | 3 | 4 | 5 | Bestanden |
|---|---|---|---|---|---|---|
| 1-claude-enge-rechte | ja, 30 s | ja, 93 s | ja, 92 s | ja, 83 s | ja, 63 s | 5 von 5 |
| 2-claude-sandbox | ja, 32 s | ja, 95 s | ja, 85 s | ja, 89 s | ja, 42 s | 5 von 5 |
| 3-qwen-standard-enge-rechte | ja, 249 s | nein, Zeitgrenze | ja, 276 s | nein, Zeitgrenze | ja, Zeitgrenze | 3 von 5 |
| 4-qwen-low-grenze-4000-sandbox | ja, 422 s | ja, Zeitgrenze | nein, Zeitgrenze | nein, Zeitgrenze | ja, 396 s | 3 von 5 |
| 5-qwen-ohne-nachdenken-sandbox | ja, 847 s | ja, 403 s | nein, Zeitgrenze | nein, Zeitgrenze | ja, Zeitgrenze | 3 von 5 |
| 6-ollama-nvfp4-sandbox | ja, 198 s | ja, 713 s | ja, 551 s | ja, Zeitgrenze | ja, 341 s | 5 von 5 |
| 8-qwen-oq4e-sandbox | ja, 191 s | ja, 503 s | ja, 357 s | ja, 187 s | ja, 564 s | 5 von 5 |
| 9-qwen-oq4e-standard-sandbox | ja, 190 s | ja, 255 s | ja, 301 s | ja, 848 s | ja, 249 s | 5 von 5 |
| 10-ollama-nvfp4-zweiter-sandbox | ja, 293 s | ja, 315 s | ja, 267 s | ja, Zeitgrenze | ja, 220 s | 5 von 5 |
| 11-qwen-oq4e-opencode | ja, 217 s | ja, 535 s | ja, 254 s | ja, Zeitgrenze | ja, 328 s | 5 von 5 |

| Durchgang | Modell | Einstellung |
|---|---|---|
| 1, 2 | Claude Opus | 1: Befehle nur für Tests erlaubt, 2: Sandbox |
| 3 | `mlx-community/Qwen4-35B-A3B-4bit-text` in oMLX | Voreinstellung, Befehle nur für Tests erlaubt |
| 4 | wie 3 | Nachdenken „low“ und höchstens 4.000 Token je Antwort, Sandbox |
| 5 | wie 3 | Nachdenken abgeschaltet, Sandbox. In Claude Code dachte das Modell trotzdem weiter |
| 6, 10 | `qwen4:35b-a3b-dflash2-nvfp4` in Ollama 0.40.26 | Voreinstellung, Kontext 131.072 Token, Sandbox |
| 8 | `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` in oMLX | mit Vorhersagemodell DFlash, Sandbox |
| 9 | wie 8 | so wie in der Anleitung, Sandbox |
| 11 | wie 8 | OpenCode 2.7.0 statt Claude Code, Sandbox von macOS |

Die Durchgänge 3 bis 5 liefen mit DFlash. Zwei zusätzliche Läufe ohne DFlash (Aufgabe 3 und 5, Datei 7) zeigten dieselben langen Denkphasen, bei Aufgabe 5 galt dort eine Zeitgrenze von 7 Minuten.

## Tempo

Token pro Sekunde, je drei Läufe mit [`tempo.py`](../tempo.py), Nachdenken aus:

| | Schreiben, Prompt 1.000 Token | Schreiben, Prompt 15.000 Token | Einlesen, Prompt 15.000 Token |
|---|---|---|---|
| oMLX, oQ4e wie in der Anleitung | 99 bis 105 | 84 bis 90 | 772 bis 777 |
| oMLX, 4bit-text mit DFlash | 102 bis 113 | 103 bis 107 | 785 bis 798 |
| Ollama, NVFP4 mit DFlash | 86 bis 90 | 63 bis 74 | 532 bis 544 |
| Ollama, NVFP4 ohne DFlash | 47 bis 56 | 48 bis 51 | 450 bis 502 |

Die schnellste Fassung war also die mit den schlechtesten Lösungen.

## Was die Zahlen nicht zeigen

- Ein bis drei Läufe je Aufgabe sind wenig. Welche Fassung wirklich besser ist, lässt sich erst mit mehr Wiederholungen sicher sagen.
- Dass es am 4-Bit-Format liegt, ist die wahrscheinlichste Erklärung, aber kein Beweis.
- Während der Messung liefen andere Programme mit. Die fünf Claude-Läufe in Durchgang 1 liefen gleichzeitig.
- Stromverbrauch wurde nicht gemessen.
