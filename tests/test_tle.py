import pytest

from satellite_tracker.tle import TLE
from satellite_tracker.wyjatki import NiepoprawneTLE

L1 = "1 25544U 98067A   26364.21564957  .00009385  00000-0  17180-3 0  9995"
L2 = "2 25544  51.6326  49.8177 0006428 183.1613 176.9336 15.50060364602142"

def test_poprawne_tle():
    satelita = TLE("ISS (ZARYA)", L1, L2)
    assert satelita.nazwa == "ISS (ZARYA)"
    assert satelita.numer == "25544"

def test_za_krotka_linia():
    with pytest.raises(NiepoprawneTLE):
        TLE("ISS (ZARYA)", L1[:-1], L2)

def test_zamienione_linie():
    with pytest.raises(NiepoprawneTLE):
        TLE("ISS (ZARYA)", L2, L1)

def test_rozne_numery():
    with pytest.raises(NiepoprawneTLE):
        TLE("ISS (ZARYA)", L1, L2.replace(L2[2:7], "25546"))

def test_niezgodnosc_sumy_kontrolnej():
    with pytest.raises(NiepoprawneTLE):
        TLE("ISS (ZARYA)", L1.replace("98067","92067"), L2)

def test_niepoprawna_suma_kontrolna():
    with pytest.raises(NiepoprawneTLE):
        TLE("ISS (ZARYA)", L1[:-1] + "E", L2)