from datetime import date, timedelta

from .betrag import runden
from .modell import Rechnung


def netto(rechnung: Rechnung) -> float:
    return runden(sum(p.menge * p.einzelpreis for p in rechnung.positionen))


def steuer(rechnung: Rechnung) -> dict[int, float]:
    """Umsatzsteuer je Steuersatz."""
    summen: dict[int, float] = {}
    for p in rechnung.positionen:
        anteil = runden(p.menge * p.einzelpreis * p.steuersatz / 100)
        summen[p.steuersatz] = summen.get(p.steuersatz, 0.0) + anteil
    return summen


def brutto(rechnung: Rechnung) -> float:
    return runden(netto(rechnung) + sum(steuer(rechnung).values()))


def faellig_am(rechnung: Rechnung) -> date:
    return rechnung.datum + timedelta(days=rechnung.zahlungsziel_tage)


def zahlbetrag(rechnung: Rechnung, am: date) -> float:
    """Zu zahlender Betrag, falls am angegebenen Tag bezahlt wird."""
    betrag = brutto(rechnung)
    if rechnung.skonto_prozent and am < rechnung.datum + timedelta(days=rechnung.skonto_tage):
        betrag = betrag - netto(rechnung) * rechnung.skonto_prozent / 100
    return runden(betrag)


def ueberfaellig(rechnung: Rechnung, heute: date) -> bool:
    return rechnung.bezahlt_am is None and heute > faellig_am(rechnung)
