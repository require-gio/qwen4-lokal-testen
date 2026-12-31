def runden(wert: float) -> float:
    return round(wert, 2)


def formatieren(wert: float) -> str:
    """1234.5 -> '1.234,50 €'"""
    text = f"{wert:,.2f}"
    return text.replace(",", "#").replace(".", ",").replace("#", ".") + " €"
