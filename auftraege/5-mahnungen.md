Baue ein Mahnwesen.

Neues Modul `kasse/mahnung.py`:
- `stufe(rechnung, heute) -> int`: 0 wenn bezahlt oder weniger als 7 Tage über der Fälligkeit, 1 ab 7 Tagen, 2 ab 21 Tagen, 3 ab 35 Tagen.
- `forderung(rechnung, heute) -> float`: Bruttobetrag plus Mahngebühr (Stufe 1: 0 €, Stufe 2: 5 €, Stufe 3: 10 €) plus Verzugszinsen von 6 % im Jahr auf den Bruttobetrag für jeden Tag nach der Fälligkeit, gerechnet mit 365 Tagen. Zinsen gibt es erst ab Stufe 2, dann aber für alle Tage seit der Fälligkeit. Auf zwei Stellen gerundet. Bei Stufe 0 ist die Forderung der Bruttobetrag, bei bezahlten Rechnungen 0.

Neuer Befehl `python3 -m kasse mahnungen [--heute JJJJ-MM-TT] [--json]`: alle Rechnungen ab Stufe 1, höchste Stufe zuerst, bei gleicher Stufe nach Rechnungsnummer. Zeilenformat `R-1001  Bäckerei Sommer  Stufe 2  325,01 €`. Mit `--json` eine JSON-Liste von Objekten mit `nummer`, `kunde`, `stufe`, `forderung`. Gibt es nichts zu mahnen, erscheint `Keine Mahnungen.` beziehungsweise `[]`. Schreibe Tests.
