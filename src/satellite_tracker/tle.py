from satellite_tracker.wyjatki import NiepoprawneTLE

class TLE:
    def __init__(self, nazwa: str, linia1: str, linia2: str) -> None :
        if len(linia1) != 69 or len(linia2) != 69 :
            raise NiepoprawneTLE("linia TLE musi mieć 69 znaków")
        elif linia1[0] != '1' or linia2[0] != '2' :
            raise NiepoprawneTLE("linia musi zaczynać się od swojego numeru")
        elif linia1[2:7] != linia2[2:7] :
            raise NiepoprawneTLE("numery katalogowe satelity w obu liniach TLE muszą byc zgodne")
        elif not self._suma_poprawna(linia1) or not self._suma_poprawna(linia2):
            raise NiepoprawneTLE("suma kontrolna nie jest zgodna z obliczeniami")

        self._linia1 = linia1
        self._linia2 = linia2
        self._nazwa = nazwa

    @property 
    def nazwa(self) -> str:
        return self._nazwa

    @property 
    def linia1(self) -> str:
        return self._linia1

    @property 
    def linia2(self) -> str:
        return self._linia2

    @property
    def numer(self) -> str:
        return self._linia1[2:7]
    
    @staticmethod
    def _suma_poprawna(linia: str) -> bool:
        suma = 0
        for znak in linia[:68]:
            if znak.isdigit():
                suma += int(znak)
            if znak == '-' :
                suma += 1
        return str(suma % 10) == linia[68]