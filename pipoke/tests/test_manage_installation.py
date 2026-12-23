"""``manage_installation`` installs a missing package with the running Python's pip,
and afterwards uninstalls only what that install added, with the same pip.

No real pip runs here: ``subprocess.run`` is replaced by a recorder.
"""

import subprocess
import sys
from types import SimpleNamespace

import pytest

from pipoke import pkg_diagnosis
from pipoke.pkg_diagnosis import manage_installation

PIP = [sys.executable, *pkg_diagnosis._interpreter_flags(), "-m", "pip"]


class _Calls(list):
    """The recorded argv lists, with the fake's ``state`` attached."""


@pytest.fixture
def pip_calls(monkeypatch):
    """Record every subprocess call; ``fail_install`` makes the install fail."""
    calls = _Calls()
    state = SimpleNamespace(fail_install=False, fail_uninstall=False, installed=False)

    def fake_run(argv, *args, check=False, **kwargs):
        calls.append(list(argv))
        if "install" in argv and "uninstall" not in argv and state.fail_install:
            if check:
                raise subprocess.CalledProcessError(1, argv)
            return SimpleNamespace(returncode=1)
        if "uninstall" in argv and state.fail_uninstall and check:
            raise subprocess.CalledProcessError(1, argv)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr(pkg_diagnosis.subprocess, "run", fake_run)
    monkeypatch.setattr(
        pkg_diagnosis, "is_package_installed", lambda name: state.installed
    )
    calls.state = state
    return calls


def test_a_present_package_is_neither_installed_nor_uninstalled(pip_calls):
    pip_calls.state.installed = True
    with manage_installation("somepkg", verbose=False) as was_there:
        assert was_there is True
    assert pip_calls == []


def test_a_missing_package_is_installed_and_removed_with_the_same_pip(pip_calls):
    with manage_installation("somepkg >= 1.0", verbose=False):
        pass
    assert pip_calls == [
        PIP + ["install", "somepkg >= 1.0"],
        PIP + ["uninstall", "-y", "somepkg"],
    ]


def test_a_failed_install_uninstalls_nothing(pip_calls):
    pip_calls.state.fail_install = True
    with pytest.warns(UserWarning, match="somepkg"):
        with manage_installation("somepkg", verbose=False):
            pass
    assert pip_calls == [PIP + ["install", "somepkg"]]


def test_the_package_is_removed_even_when_the_body_raises(pip_calls):
    with pytest.raises(RuntimeError):
        with manage_installation("somepkg", verbose=False):
            raise RuntimeError("diagnosis failed")
    assert pip_calls[-1] == PIP + ["uninstall", "-y", "somepkg"]


def test_without_install_nothing_runs(pip_calls):
    with manage_installation("somepkg", install_pkg_if_not_installed=False):
        pass
    assert pip_calls == []


def test_a_failed_uninstall_warns_and_keeps_the_block_error(pip_calls):
    pip_calls.state.fail_uninstall = True
    with pytest.warns(UserWarning, match="uninstall"):
        with pytest.raises(RuntimeError, match="diagnosis failed"):
            with manage_installation("somepkg", verbose=False):
                raise RuntimeError("diagnosis failed")


def test_pip_runs_with_the_flags_that_shape_the_environment(pip_calls, monkeypatch):
    flags = SimpleNamespace(
        isolated=0, ignore_environment=1, no_user_site=1, safe_path=True
    )
    monkeypatch.setattr(pkg_diagnosis.sys, "flags", flags)
    with manage_installation("somepkg", verbose=False):
        pass
    assert pip_calls[0][:6] == [sys.executable, "-E", "-s", "-P", "-m", "pip"]
    monkeypatch.setattr(pkg_diagnosis.sys, "flags", SimpleNamespace(isolated=1))
    assert pkg_diagnosis._interpreter_flags() == ["-I"]


@pytest.mark.parametrize(
    "stderr, expected",
    [(b"bytes out", "bytes out"), ("str out", "str out"), (None, "")],
)
def test_pip_failure_reports_whatever_stderr_was_captured(stderr, expected):
    error = subprocess.CalledProcessError(1, ["pip"], stderr=stderr)
    text = pkg_diagnosis._pip_failure(error)
    assert text.startswith(str(error)) and text.endswith(expected)


def test_verbose_lets_pip_print(monkeypatch):
    seen = []
    monkeypatch.setattr(
        pkg_diagnosis.subprocess,
        "run",
        lambda argv, **kwargs: seen.append(kwargs) or SimpleNamespace(returncode=0),
    )
    monkeypatch.setattr(pkg_diagnosis, "is_package_installed", lambda name: False)
    with manage_installation("somepkg", verbose=True):
        pass
    assert [k["capture_output"] for k in seen] == [False, False]


def test_a_failed_install_warning_carries_pip_output(pip_calls, monkeypatch):
    def failing_run(argv, *args, **kwargs):
        raise subprocess.CalledProcessError(1, argv, stderr=b"No matching distribution")

    monkeypatch.setattr(pkg_diagnosis.subprocess, "run", failing_run)
    with pytest.warns(UserWarning, match="No matching distribution"):
        with manage_installation("somepkg", verbose=False):
            pass
