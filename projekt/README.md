# Kasse

Kleine Rechnungsverwaltung für einen Handwerksbetrieb. Reines Python, keine Abhängigkeiten außer pytest.

- `kasse/modell.py` Datenklassen
- `kasse/betrag.py` Rechnen und Formatieren von Beträgen
- `kasse/rechnung.py` Summen, Skonto, Fälligkeit
- `kasse/ablage.py` Laden und Speichern als JSON
- `kasse/abgleich.py` Zahlungen den Rechnungen zuordnen
- `kasse/bericht.py` Auswertungen
- `kasse/__main__.py` Befehlszeile

Tests: `python3 -m pytest -q`
