from dataclasses import dataclass, field
from datetime import date


@dataclass
class Position:
    text: str
    menge: float
    einzelpreis: float
    steuersatz: int = 19


@dataclass
class Rechnung:
    nummer: str
    kunde: str
    datum: date
    positionen: list[Position] = field(default_factory=list)
    zahlungsziel_tage: int = 14
    skonto_prozent: float = 0.0
    skonto_tage: int = 0
    bezahlt_am: date | None = None


@dataclass
class Zahlung:
    datum: date
    betrag: float
    verwendungszweck: str
