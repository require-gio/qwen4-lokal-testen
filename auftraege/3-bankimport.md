Baue einen Import für Kontoauszüge als CSV.

Neues Modul `kasse/bankimport.py` mit `lesen(pfad) -> list[Zahlung]`:
- Trennzeichen Semikolon, Felder können in Anführungszeichen stehen und dann selbst Semikolons enthalten.
- Vor der Kopfzeile stehen beliebig viele Zeilen mit Kontoangaben. Die Kopfzeile enthält die Spalten `Buchungstag`, `Verwendungszweck` und `Betrag`, in beliebiger Reihenfolge und mit weiteren Spalten dazwischen.
- Datum als 09.11.2026, Betrag als 1.234,56 oder -12,00.
- Die Datei ist entweder UTF-8 (mit oder ohne BOM) oder Windows-1252.
- Ausgänge (negative Beträge) und leere Zeilen werden übersprungen.
- Fehlt die Kopfzeile, gibt es einen ValueError mit verständlicher Meldung.

Neuer Befehl `python3 -m kasse zahlungen DATEI`: liest die Datei, ordnet die Zahlungen den Rechnungen zu, speichert die Rechnungen zurück in die Datei aus `--daten` und gibt je Zuordnung `R-1003 bezahlt: 285,60 €` und je Rest `Nicht zugeordnet: 5,00 € Spende` aus. Schreibe Tests.
