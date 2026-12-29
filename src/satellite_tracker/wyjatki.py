class BladTrackera(Exception):
    """Bazowy błąd programu"""
class NiepoprawneTLE(BladTrackera):
    """Dane TLE mają zły format"""