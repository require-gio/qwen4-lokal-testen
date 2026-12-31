from .modell import Rechnung, Zahlung
from .rechnung import zahlbetrag


def _passt(rechnung: Rechnung, zahlung: Zahlung) -> bool:
    if rechnung.nummer.lower() not in zahlung.verwendungszweck.lower().split():
        return False
    return abs(zahlbetrag(rechnung, zahlung.datum) - zahlung.betrag) < 0.005


def zuordnen(rechnungen: list[Rechnung], zahlungen: list[Zahlung]) -> tuple[list[tuple[Zahlung, Rechnung]], list[Zahlung]]:
    """Ordnet Zahlungen offenen Rechnungen zu.

    Jede Rechnung wird höchstens einmal bezahlt. Bei mehreren Treffern gewinnt
    die Rechnung, die in der Liste zuerst steht. Gibt Paare und die nicht
    zugeordneten Zahlungen zurück, beide in der Reihenfolge der Zahlungen.
    """
    paare: list[tuple[Zahlung, Rechnung]] = []
    rest: list[Zahlung] = []
    for zahlung in zahlungen:
        for rechnung in rechnungen:
            if rechnung.bezahlt_am is None and _passt(rechnung, zahlung):
                rechnung.bezahlt_am = zahlung.datum
                paare.append((zahlung, rechnung))
                break
        else:
            rest.append(zahlung)
    return paare, rest
