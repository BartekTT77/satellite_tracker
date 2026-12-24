# Satellite Tracker
Aplikacja konsolowa pozwalająca śledzić sztuczne satelity, oceniać ich widoczność dla wybranych współrzędnych geograficznych oraz symulować i wizualizować ich trajektorię lotu. Na podstawie wskazanego obiektu i położenia obserwatora program wyznacza parametry ułatwiające jego obserwację na niebie.

## Instalacja
**Wymagania:**
- Python 3.11 lub nowszy
- Windows 10/11 (dla gotowej paczki .exe)

**Klonowanie i instalacja lokalna:**
```powershell
git clone https://github.com/BartekTT77/satellite_tracker.git
cd satellite_tracker
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

## Użycie
**Opcja 1**
Uruchomienie ze źródeł (przy aktywnym `.venv`):
```powershell
python -m satellite_tracker
```

Uruchomienie gotowej paczki pobranej z [Releases](https://github.com/BartekTT77/satellite_tracker/releases):
```powershell
.\satellite-tracker-v0.1.0-windows.exe
```

## Testy
```powershell
pytest
```

## Technologie
- **Python 3.11+** 
- **pytest**
- **PyInstaller** 
- **GitHub Actions** 