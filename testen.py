#!/usr/bin/env python3
"""Lässt Claude Code eine der fünf Aufgaben lösen und prüft das Ergebnis.

    python3 testen.py 1 --modell qwen4-code --url http://localhost:11434   # lokales Modell
    python3 testen.py 1 --modell opus                                      # Claude, mit deinem Abo

Das Übungsprojekt wird jedes Mal frisch nach laeufe/ kopiert. Danach laufen Prüfungen, die das Modell
nicht kennt. Schlagen sie fehl, bekommt es die Fehlermeldung und darf nachbessern, höchstens dreimal.
Claude Code arbeitet in seiner Sandbox: Befehle dürfen nur im Projektordner schreiben.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HIER = Path(__file__).resolve().parent


def argumente():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("aufgabe", choices=list("12345"))
    p.add_argument("--modell", required=True)
    p.add_argument("--url", help="Adresse des lokalen Servers. Ohne Angabe wird Claude benutzt.")
    p.add_argument("--minuten", type=float, default=20, help="Zeitgrenze (Standard: 20)")
    p.add_argument("--korrekturen", type=int, default=3)
    return p.parse_args()


def umgebung(a, ordner):
    """Lokale Läufe bekommen eigene Einstellungen, damit deine von Claude Code unberührt bleiben."""
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC"))}
    env.update(CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1", PYTHONDONTWRITEBYTECODE="1")
    if a.url:
        env.update(ANTHROPIC_BASE_URL=a.url, ANTHROPIC_AUTH_TOKEN=os.environ.get("LOKALER_SCHLUESSEL", "lokal"),
                   CLAUDE_CONFIG_DIR=str(ordner / "einstellungen"), API_TIMEOUT_MS="900000")
        env.update({f"ANTHROPIC_DEFAULT_{t}_MODEL": a.modell for t in ("HAIKU", "SONNET", "OPUS")})
    return env


def befehl(a):
    rechte = {
        "sandbox": {"enabled": True, "autoAllowBashIfSandboxed": True, "allowUnsandboxedCommands": False,
                    "filesystem": {"denyRead": [str(HIER / "pruefungen")]}},
        "permissions": {"deny": [f"Read(/{HIER}/pruefungen/**)"]},
    }
    return ["claude", "-p", "--model", a.modell, "--output-format", "json", "--strict-mcp-config",
            "--setting-sources", "project", "--tools", "Bash,Read,Edit,Write,Glob,Grep",
            "--permission-mode", "acceptEdits", "--settings", json.dumps(rechte)]


def pruefen(datei, projekt, env):
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--rootdir", ".", str(datei)],
                       cwd=projekt, env=env, capture_output=True, text=True, timeout=120)
    return r.returncode == 0, r.stdout[-3500:].replace(str(datei), "pruefung.py")


def main():
    a = argumente()
    if subprocess.run([sys.executable, "-m", "pytest", "--version"], capture_output=True).returncode:
        sys.exit("pytest fehlt. Zuerst: source .venv/bin/activate && pip install pytest")
    if not shutil.which("claude"):
        sys.exit("Claude Code fehlt: https://code.claude.com/docs")
    auftrag = next((HIER / "auftraege").glob(f"{a.aufgabe}-*.md"))
    pruefung = next((HIER / "pruefungen").glob(f"test_{a.aufgabe}_*.py"))
    ordner = HIER / "laeufe" / f"{auftrag.stem}-{time.strftime('%Y%m%d-%H%M%S')}"
    projekt = ordner / "projekt"
    shutil.copytree(HIER / "projekt", projekt, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    for b in (["init", "-q"], ["add", "."], ["-c", "user.name=x", "-c", "user.email=x@example.com", "commit", "-qm", "Start"]):
        subprocess.run(["git", *b], cwd=projekt, check=True)

    env, start, ok, zeit_um, runde = umgebung(a, ordner), time.time(), False, False, 0
    text = auftrag.read_text(encoding="utf-8") + "\nDie Tests laufen mit `python3 -m pytest -q`."
    print(f"Aufgabe {auftrag.stem} mit {a.modell}, höchstens {a.minuten:g} Minuten ...", flush=True)
    for runde in range(a.korrekturen + 1):
        rest = a.minuten * 60 - (time.time() - start)
        try:
            r = subprocess.run(befehl(a) + (["--continue"] if runde else []), input=text, cwd=projekt, env=env,
                               capture_output=True, text=True, timeout=max(rest, 1))
            (ordner / f"antwort-{runde}.json").write_text(r.stdout + r.stderr, encoding="utf-8")
            if r.returncode:
                sys.exit(f"Claude Code meldet einen Fehler:\n{(r.stdout + r.stderr)[-800:]}")
        except subprocess.TimeoutExpired:
            zeit_um = True
        ok, meldung = pruefen(pruefung, projekt, env)
        if ok or zeit_um:
            break
        print("Prüfung nicht bestanden, das Modell bessert nach ...", flush=True)
        text = f"Die Abnahmeprüfung schlägt noch fehl:\n\n```\n{meldung}\n```\nFinde die Ursache im Projekt und behebe sie."

    print(f"{'BESTANDEN' if ok else 'NICHT BESTANDEN'} nach {time.time() - start:.0f} Sekunden, "
          f"{runde} Korrekturrunden{', Zeitgrenze erreicht' if zeit_um else ''}")
    print(f"Änderungen ansehen: git -C {projekt.relative_to(Path.cwd()) if projekt.is_relative_to(Path.cwd()) else projekt} diff")


if __name__ == "__main__":
    main()
