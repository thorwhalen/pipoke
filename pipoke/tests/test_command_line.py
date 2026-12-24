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


REQUIREMENTS = """\
# for the tests
pytest  # the runner

-r other.txt
-e ./here
--index-url https://example.com/simple
./there
git+https://example.com/x.git
pip>=20 ; python_version > "3"
packaging==24.0 \\
    --hash=sha256:abc \\
    --hash=sha256:def
"""


@pytest.fixture
def requirements(tmp_path):
    path = tmp_path / "requirements.txt"
    path.write_text(REQUIREMENTS)
    return str(path)


def test_the_packages_of_a_requirements_file_are_diagnosed(run, requirements):
    printed = run(requirements, "yp", "--diagnoses", "length")
    names = ["pytest", 'pip>=20 ; python_version > "3"', "packaging==24.0", "yp"]
    assert printed == {name: {"length": len(name)} for name in names}


def test_a_package_with_spaces_is_one_argument(run):
    name = "pytest >= 7"
    assert run(name, "--diagnoses", "length") == {name: {"length": len(name)}}


def test_lines_go_on_as_for_pip():
    lines = ["# see C:\\tools\\", "pytest", "yp==1.\\", "0", "pip\\"]
    assert pkg_diagnosis._requirements(lines) == ["pytest", "yp==1.0", "pip"]


def test_a_file_may_start_with_a_byte_order_mark(tmp_path):
    path = tmp_path / "requirements.txt"
    path.write_text("pytest\n", encoding="utf-8-sig")
    assert pkg_diagnosis._resolve_packages(str(path)) == ["pytest"]


def test_what_is_not_a_package_is_skipped_aloud(requirements, capsys):
    assert len(pkg_diagnosis._resolve_packages(requirements)) == 3
    printed = capsys.readouterr().out
    skipped = [
        "-r other.txt",
        "-e ./here",
        "--index-url https://example.com/simple",
        "./there",
        "git+https://example.com/x.git",
    ]
    assert printed == "".join(f"INFO: Skipped, not a package: {x}\n" for x in skipped)


def test_a_text_or_a_file_of_packages_can_be_given_to_the_function(run, requirements):
    diagnoses = dict(DIAGNOSES)
    d = pkg_diagnosis.diagnose_pkgs("pytest  packaging", diagnoses)
    assert list(d) == ["pytest", "packaging"]
    assert len(pkg_diagnosis.diagnose_pkgs(requirements, diagnoses)) == 3
