import json
from datetime import date
from decimal import Decimal as D
from kasse import ablage, bericht, rechnung
from kasse.__main__ import main
from kasse.betrag import runden, formatieren
from kasse.modell import Position, Rechnung, Zahlung

def test_umwandlung():
    p = Position("x", 3, 0.1)
    assert p.menge == D("3") and isinstance(p.menge, D) and p.einzelpreis == D("0.1")
    assert Zahlung(date(2026, 1, 1), "2.50", "x").betrag == D("2.50")

def test_runden():
    assert runden(D("2.675")) == D("2.68") and runden(D("1.005")) == D("1.01")
    assert formatieren(D("1234.5")) == "1.234,50 €"

def test_typen_und_werte():
    r = Rechnung("R", "K", date(2026, 1, 1), [Position("x", 1, 2.675, 7)], skonto_prozent=2.0, skonto_tage=5)
    assert rechnung.netto(r) == D("2.68")
    werte = [rechnung.netto(r), rechnung.brutto(r), *rechnung.steuer(r).values(), rechnung.zahlbetrag(r, date(2026, 1, 2)), *bericht.umsatz_je_kunde([r]).values()]
    assert all(isinstance(w, D) for w in werte)

def test_json(tmp_path):
    rs = ablage.laden("daten/rechnungen.json")
    ablage.speichern(rs, tmp_path / "n.json")
    p = json.loads((tmp_path / "n.json").read_text())[0]["positionen"][0]
    assert isinstance(p["menge"], str) and D(p["einzelpreis"]) == 68
    assert ablage.laden(tmp_path / "n.json") == rs

def test_ausgabe(capsys):
    main(["umsatz"]); assert capsys.readouterr().out == "Bäckerei Sommer: 604,40 €\nBuchladen Winter: 106,57 €\n"
