Stelle alle Geldbeträge im Projekt von float auf decimal.Decimal um, denn wir haben Rundungsfehler.

- `Position.einzelpreis`, `Position.menge`, `Zahlung.betrag` und alle Rückgaben von netto, steuer (die Werte), brutto, zahlbetrag und umsatz_je_kunde sind Decimal. Ganzzahlen, Zeichenketten und Kommazahlen, die jemand in Position oder Zahlung übergibt, werden beim Anlegen umgewandelt, 0.1 wird dabei zu Decimal("0.1").
- `runden` rundet kaufmännisch auf zwei Stellen, 2.675 wird also zu 2.68.
- Beim Speichern landen Menge und Einzelpreis als Zeichenkette im JSON. Alte Dateien mit Zahlen müssen sich weiter laden lassen.
- Die Ausgaben der Befehlszeile bleiben gleich.

Passe die Tests an und ergänze neue.
