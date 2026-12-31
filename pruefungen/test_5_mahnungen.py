import json
from datetime import date, timedelta
import pytest
from kasse import ablage, mahnung
from kasse.__main__ import main

def r1(): return ablage.laden("daten/rechnungen.json")[0]
FAELLIG = date(2026, 11, 16)

@pytest.mark.parametrize("tage,stufe", [(0, 0), (6, 0), (7, 1), (20, 1), (21, 2), (34, 2), (35, 3)])
def test_stufe(tage, stufe): assert mahnung.stufe(r1(), FAELLIG + timedelta(days=tage)) == stufe

@pytest.mark.parametrize("tage,summe", [(0, 318.80), (7, 318.80), (21, 324.90), (35, 330.63)])
def test_forderung(tage, summe): assert float(mahnung.forderung(r1(), FAELLIG + timedelta(days=tage))) == summe

def test_bezahlt():
    r = ablage.laden("daten/rechnungen.json")[1]
    assert mahnung.stufe(r, date(2027, 6, 1)) == 0 and mahnung.forderung(r, date(2027, 6, 1)) == 0

def test_befehl(capsys):
    assert main(["mahnungen", "--heute", "2027-01-05"]) == 0
    assert capsys.readouterr().out.splitlines() == ["R-1001  Bäckerei Sommer  Stufe 3  331,42 €", "R-1003  Bäckerei Sommer  Stufe 1  285,60 €"]

def test_json(capsys):
    main(["mahnungen", "--heute", "2027-01-05", "--json"]); d = json.loads(capsys.readouterr().out)
    assert d[0] == {"nummer": "R-1001", "kunde": "Bäckerei Sommer", "stufe": 3, "forderung": 331.42}

def test_leer(capsys):
    main(["mahnungen", "--heute", "2026-11-10"]); assert capsys.readouterr().out.strip() == "Keine Mahnungen."
    main(["mahnungen", "--heute", "2026-11-10", "--json"]); assert json.loads(capsys.readouterr().out) == []
