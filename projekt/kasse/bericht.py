from datetime import date

from .betrag import formatieren, runden
from .modell import Rechnung
from .rechnung import brutto, ueberfaellig


def umsatz_je_kunde(rechnungen: list[Rechnung]) -> dict[str, float]:
    summen: dict[str, float] = {}
    for r in rechnungen:
        summen[r.kunde] = runden(summen.get(r.kunde, 0.0) + brutto(r))
    return dict(sorted(summen.items(), key=lambda paar: -paar[1]))


def offene_posten(rechnungen: list[Rechnung], heute: date) -> str:
    zeilen = []
    for r in rechnungen:
        if r.bezahlt_am is None:
            marke = " ÜBERFÄLLIG" if ueberfaellig(r, heute) else ""
            zeilen.append(f"{r.nummer}  {r.kunde}  {formatieren(brutto(r))}{marke}")
    return "\n".join(zeilen)
