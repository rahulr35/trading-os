from pytest import CaptureFixture

from trading_os.cli.main import run


def test_application_starts(capsys: CaptureFixture[str]) -> None:
    run()

    captured = capsys.readouterr()

    assert "Trading OS" in captured.out
    assert "Configuration Loaded" in captured.out
    assert "Logger Initialized" in captured.out
    assert "Database Connected" in captured.out
    assert "System Status : HEALTHY" in captured.out
