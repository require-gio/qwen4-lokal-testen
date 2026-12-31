import argparse
from datetime import date

from . import ablage, bericht
from .betrag import formatieren


def main(argumente: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="kasse")
    parser.add_argument("--daten", default="daten/rechnungen.json")
    befehle = parser.add_subparsers(dest="befehl", required=True)
    offen = befehle.add_parser("offen", help="offene Posten anzeigen")
    offen.add_argument("--heute", type=date.fromisoformat, default=None)
    befehle.add_parser("umsatz", help="Umsatz je Kunde")
    args = parser.parse_args(argumente)

    rechnungen = ablage.laden(args.daten)
    if args.befehl == "offen":
        print(bericht.offene_posten(rechnungen, args.heute or date.today()))
    elif args.befehl == "umsatz":
        for kunde, summe in bericht.umsatz_je_kunde(rechnungen).items():
            print(f"{kunde}: {formatieren(summe)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
