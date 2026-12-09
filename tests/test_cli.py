from ruid.cli import main


def test_cli_ok(capsys):
    assert main(["7707083893"]) == 0
    assert "OK\tinn" in capsys.readouterr().out


def test_cli_invalid(capsys):
    assert main(["7707083894"]) == 1
    assert "INVALID" in capsys.readouterr().out


def test_cli_type(capsys):
    assert main(["-t", "ogrn", "1027700132195"]) == 0
    assert main(["-t", "inn", "1027700132195"]) == 1
