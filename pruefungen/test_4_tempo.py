import copy, random, signal, time
from datetime import date
from kasse.abgleich import zuordnen
from kasse.modell import Position, Rechnung, Zahlung
from kasse.rechnung import zahlbetrag

def alt(rechnungen, zahlungen):
    paare, rest = [], []
    for z in zahlungen:
        for r in rechnungen:
            if r.bezahlt_am is None and r.nummer.lower() in z.verwendungszweck.lower().split() and abs(zahlbetrag(r, z.datum) - z.betrag) < 0.005:
                r.bezahlt_am = z.datum; paare.append((z, r)); break
        else: rest.append(z)
    return paare, rest

def daten(n, nummern, saat):
    w = random.Random(saat); t = date(2026, 1, 1)
    rs = [Rechnung(w.choice(["R-", "r-"]) + str(w.randrange(nummern)), "K", t, [Position("x", 1, w.choice([100.0, 200.0]))], bezahlt_am=w.choice([None, None, None, t])) for _ in range(n)]
    zs = [Zahlung(t, w.choice([119.0, 238.0, 1.0]), " ".join(["Re"] + [w.choice(["R-", "r-"]) + str(w.randrange(nummern)) for _ in range(w.randint(0, 3))])) for _ in range(n)]
    return rs, zs

def test_gleiches_ergebnis():
    for saat in range(60):
        rs, zs = daten(40, 12, saat); rs2, zs2 = copy.deepcopy((rs, zs))
        p, rest = zuordnen(rs, zs); p2, rest2 = alt(rs2, zs2)
        assert [(zs.index(z), [x is r for x in rs].index(True)) for z, r in p] == [(zs2.index(z), [x is r for x in rs2].index(True)) for z, r in p2]
        assert rest == rest2 and rs == rs2

def test_schnell():
    t = date(2026, 1, 1)
    rs = [Rechnung(f"R-{i}", "K", t, [Position("x", 1, 100.0)]) for i in range(20000)]
    zs = [Zahlung(t, 119.0, f"Rechnung R-{19999 - i}") for i in range(20000)]
    signal.alarm(10)  # bricht ab, wenn es viel zu lange dauert
    start = time.perf_counter(); p, rest = zuordnen(rs, zs)
    signal.alarm(0)
    assert time.perf_counter() - start < 2 and len(p) == 20000 and not rest
