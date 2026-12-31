#!/usr/bin/env python3
"""Gibt die Rohwerte aus roh/ als Tabellen aus."""
import json
from pathlib import Path
O = Path(__file__).parent / "roh"
lies = lambda f: [json.loads(z) for z in open(f)]
print("| Modell und Programm | Prompt | Schreiben (Token/s) | Einlesen (Token/s) | Erstes Token (s) |\n|---|---|---|---|---|")
g = {}
for m in lies(O / "tempo.jsonl"): g.setdefault((m["name"], m["ziel"]), []).append(m)
def s(ms, k):
    w = sorted(round(m[k], 1) for m in ms); return f"{w[0]}" if w[0] == w[-1] else f"{w[0]} bis {w[-1]}"
for (n, z), ms in g.items(): print(f"| {n} | {ms[0]['prompt']} | {s(ms,'schreiben_tps')} | {s(ms,'einlesen_tps')} | {s(ms,'erstes_token_s')} |")
print("\n| Durchgang | " + " | ".join("12345") + " | Bestanden |\n|---|---|---|---|---|---|---|")
for f in sorted(O.glob("aufgaben-*.jsonl")):
    ms = {m["aufgabe"][0]: m for m in lies(f)}
    def feld(m):
        if not m: return "–"
        zeit = m["runden"][-1]["fehler"] == "Zeitgrenze"
        return ("ja" if m["bestanden"] else "nein") + (", Zeitgrenze" if zeit else f", {m['sekunden']} s")
    print(f"| {f.stem[9:]} | " + " | ".join(feld(ms.get(i)) for i in "12345") + f" | {sum(m['bestanden'] for m in ms.values())} von {len(ms)} |")
