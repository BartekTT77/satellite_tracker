from satellite_tracker import __version__
from satellite_tracker.__main__ import main


def test_wersja_ma_format_semver():
    czesci = __version__.split(".")
    assert len(czesci) == 3
    assert all(c.isdigit() for c in czesci)


def test_main_wypisuje_wersje(capsys):
    main()
    wypisane = capsys.readouterr().out
    assert __version__ in wypisane