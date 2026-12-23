"""The ``diagnose-pkg`` command passes its options, and its defaults, on."""

import json

import pytest

from pipoke import pkg_diagnosis

DIAGNOSES = (("length", len), ("upper", str.upper))


@pytest.fixture
def run(monkeypatch, capsys):
    """Run the command on harmless diagnoses, without installing anything."""
    monkeypatch.setattr(pkg_diagnosis, "DFLT_DIAGNOSES", DIAGNOSES)
    monkeypatch.setattr(pkg_diagnosis, "diagnosis_funcs", dict(DIAGNOSES))

    def _run(*args):
        monkeypatch.setattr("sys.argv", ["diagnose-pkg", *args])
        pkg_diagnosis.main()
        return json.loads(capsys.readouterr().out.split("RESULTS ------")[1])

    return _run


def test_without_options_the_default_diagnoses_run(run):
    assert run("pytest") == {"pytest": {"length": 6, "upper": "PYTEST"}}


def test_the_named_diagnoses_run(run):
    assert run("pytest", "--diagnoses", "length") == {"pytest": {"length": 6}}


def test_results_are_saved_in_the_folder(run, tmp_path):
    printed = run("pytest", "--store_factory", str(tmp_path))
    (saved,) = tmp_path.iterdir()
    assert list(printed) == ["pytest"]
    assert json.loads(saved.read_text()) == {"length": 6, "upper": "PYTEST"}


def test_other_files_of_the_folder_are_left_alone(run, tmp_path):
    (tmp_path / "older.json").write_text("// not json")
    assert list(run("pytest", "--store_factory", str(tmp_path))) == ["pytest"]


@pytest.mark.parametrize("value, passed", [("False", False), ("true", True)])
def test_true_and_false_are_passed_on(monkeypatch, run, value, passed):
    calls = []
    monkeypatch.setattr(
        pkg_diagnosis,
        "diagnose_pkgs",
        lambda pkgs, *_, **kwargs: calls.append(kwargs) or dict.fromkeys(pkgs),
    )
    run("pytest", "--verbose", value, "--install_pkg_if_not_installed", value)
    assert calls == [{"verbose": passed, "install_pkg_if_not_installed": passed}]


def test_a_value_that_is_neither_is_refused(run, capsys):
    with pytest.raises(SystemExit):
        run("pytest", "--verbose", "maybe")
    assert "not true or false: 'maybe'" in capsys.readouterr().err
