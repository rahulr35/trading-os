from trading_os.cli.main import run


def test_application_starts(capsys):
    run()

    captured = capsys.readouterr()

    assert "Trading OS" in captured.out
    assert "Ready." in captured.out