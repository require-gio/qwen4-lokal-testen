from datetime import date

from kasse import abgleich, ablage, bericht, rechnung
from kasse.__main__ import main
from kasse.betrag import formatieren
from kasse.modell import Position, Rechnung, Zahlung

DATEN = "daten/rechnungen.json"


def test_formatieren():
    assert formatieren(1234.5) == "1.234,50 €"


def test_summen():
    r = ablage.laden(DATEN)[0]
    assert rechnung.netto(r) == 267.90
    assert rechnung.brutto(r) == 318.80


def test_ueberfaellig():
    r = ablage.laden(DATEN)[0]
    assert not rechnung.ueberfaellig(r, date(2026, 11, 16))
    assert rechnung.ueberfaellig(r, date(2026, 11, 17))


def test_speichern_und_laden(tmp_path):
    rechnungen = ablage.laden(DATEN)
    ablage.speichern(rechnungen, tmp_path / "x.json")
    assert ablage.laden(tmp_path / "x.json") == rechnungen


def test_zuordnen():
    r = Rechnung("R-1", "A", date(2026, 1, 1), [Position("x", 1, 100.0)])
    gut, fremd = Zahlung(date(2026, 1, 5), 119.0, "Rechnung R-1"), Zahlung(date(2026, 1, 5), 5.0, "Spende")
    paare, rest = abgleich.zuordnen([r], [gut, fremd])
    assert paare == [(gut, r)] and rest == [fremd] and r.bezahlt_am == date(2026, 1, 5)


def test_umsatz():
    assert list(bericht.umsatz_je_kunde(ablage.laden(DATEN))) == ["Bäckerei Sommer", "Buchladen Winter"]


def test_befehl_offen(capsys):
    assert main(["offen", "--heute", "2026-12-20"]) == 0
    aus = capsys.readouterr().out
    assert "R-1001" in aus and "ÜBERFÄLLIG" in aus and "R-1002" not in aus
