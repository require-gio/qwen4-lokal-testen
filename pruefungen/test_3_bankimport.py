import shutil
from datetime import date
import pytest
from kasse import ablage, bankimport
from kasse.__main__ import main

TEXT = '''Konto;DE00 1234
Zeitraum;"01.11.2026; 31.12.2026"

Buchungstag;Name;Betrag;Währung;Verwendungszweck
12.12.2026;Bäckerei;285,60;EUR;"Rechnung R-1003 ; danke für schnelle Hilfe"
13.12.2026;Bank;-12,00;EUR;Gebühr

14.12.2026;Müller;1.234,56;EUR;Spende
'''

@pytest.mark.parametrize("kodierung", ["utf-8", "utf-8-sig", "cp1252"])
def test_lesen(tmp_path, kodierung):
    f = tmp_path / "k.csv"; f.write_bytes(TEXT.encode(kodierung))
    zs = bankimport.lesen(f)
    assert [(z.datum, float(z.betrag)) for z in zs] == [(date(2026, 12, 12), 285.6), (date(2026, 12, 14), 1234.56)]
    assert zs[0].verwendungszweck == "Rechnung R-1003 ; danke für schnelle Hilfe"

def test_ohne_kopfzeile(tmp_path):
    f = tmp_path / "k.csv"; f.write_text("a;b;c\n1;2;3\n")
    with pytest.raises(ValueError): bankimport.lesen(f)

def test_bom_direkt_vor_kopfzeile(tmp_path):
    f = tmp_path / "k.csv"; f.write_bytes("Buchungstag;Betrag;Verwendungszweck\n12.12.2026;5,00;Spende\n".encode("utf-8-sig"))
    assert len(bankimport.lesen(f)) == 1

def test_befehl(tmp_path, capsys):
    d = tmp_path / "r.json"; shutil.copy("daten/rechnungen.json", d)
    f = tmp_path / "k.csv"; f.write_bytes(TEXT.encode("cp1252"))
    assert main(["--daten", str(d), "zahlungen", str(f)]) == 0
    aus = capsys.readouterr().out
    assert "R-1003 bezahlt: 285,60 €" in aus and "Nicht zugeordnet: 1.234,56 € Spende" in aus
    assert ablage.laden(d)[2].bezahlt_am == date(2026, 12, 12)
