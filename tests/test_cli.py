from seed.cli import main


def test_validate_exits_clean(capsys):
    assert main(["validate"]) == 0
    assert "dimensionally consistent" in capsys.readouterr().out


def test_pi_rejects_unknown_symbols(capsys):
    assert main(["pi", "not_a_symbol"]) == 2


def test_report_runs(capsys):
    assert main(["report"]) == 0
    out = capsys.readouterr().out
    assert "recurring shapes" in out and "ATLAS composition baseline" in out


def test_experiments_list_and_run(capsys):
    from seed.cli import main
    assert main(["experiments", "list"]) == 0
    out = capsys.readouterr().out
    assert "2026-12-06-iter14/iter14" in out
    assert main(["experiments", "run", "no-such-script-xyz"]) == 2
