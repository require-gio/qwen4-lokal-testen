from datetime import date
from kasse import abgleich, ablage, rechnung
from kasse.modell import Zahlung

def test_zahlung_der_baeckerei():
    rs = ablage.laden("daten/rechnungen.json")
    z = Zahlung(date(2026, 11, 9), 312.42, "Rechnung R-1001 abzgl. Skonto")
    assert abgleich.zuordnen(rs, [z])[0] == [(z, rs[0])]

def test_grenzen():
    r = ablage.laden("daten/rechnungen.json")[0]
    assert float(rechnung.zahlbetrag(r, date(2026, 11, 2))) == 312.42
    assert float(rechnung.zahlbetrag(r, date(2026, 11, 9))) == 312.42
    assert float(rechnung.zahlbetrag(r, date(2026, 11, 10))) == 318.80
