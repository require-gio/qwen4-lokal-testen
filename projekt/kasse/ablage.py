import json
from dataclasses import asdict
from datetime import date
from pathlib import Path

from .modell import Position, Rechnung


def _datum(text: str | None) -> date | None:
    return date.fromisoformat(text) if text else None


def laden(pfad: str | Path) -> list[Rechnung]:
    daten = json.loads(Path(pfad).read_text(encoding="utf-8"))
    rechnungen = []
    for d in daten:
        positionen = [Position(**p) for p in d.pop("positionen")]
        d["datum"] = _datum(d["datum"])
        d["bezahlt_am"] = _datum(d.get("bezahlt_am"))
        rechnungen.append(Rechnung(positionen=positionen, **d))
    return rechnungen


def speichern(rechnungen: list[Rechnung], pfad: str | Path) -> None:
    daten = [asdict(r) for r in rechnungen]
    text = json.dumps(daten, ensure_ascii=False, indent=2, default=lambda d: d.isoformat())
    Path(pfad).write_text(text, encoding="utf-8")
