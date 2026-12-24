"""Pip installed package diagnosis
The tools here will help you install and diagnose packages in a test virtual
environment.

Here, checkout diagnose_pkgs, which takes a list of packages and runs a list of
diagnoses on each package, returning a dictionary of the results.
This functionality is also available from the command line using the script
diagnose_pkgs.py (or the shell script diagnose-pkgs).

"""

import argparse
import os
import re
import sys
import subprocess
import warnings
import importlib.metadata as pkg_metadata
import json
from typing import (
    Union,
    Tuple,
    Dict,
    Protocol,
    runtime_checkable,
)
from collections.abc import Iterable, Callable, Mapping

from packaging.requirements import InvalidRequirement, Requirement


def current_virtual_environment_path():
    """
    Returns the path of the current virtual environment the function is called from
    """
    return os.environ.get("VIRTUAL_ENV", None)


DFLT_TEST_ENV = current_virtual_environment_path()


def venv_virtualenv_exists(virtual_env):
    return os.path.isdir(virtual_env)


def fullpath(path):
    return os.path.abspath(os.path.expanduser(path))


def virtualenv_path(virtual_env, virtual_envs_dir=""):
    """
    Get the path of a virtual environment given its name.
    """
    return fullpath(os.path.join(virtual_envs_dir or "", virtual_env))


def create_virtualenv(
    virtual_env=DFLT_TEST_ENV,
    virtual_envs_dir="",
):
    """
    Create a virtual environment using specified managers if it doesn't exist.

    :param virtual_env: The path to the virtual environment
    :return True if the virtual environment exists or was created successfully, False otherwise
    """
    virtual_env = virtualenv_path(virtual_env, virtual_envs_dir=virtual_envs_dir)

    if venv_virtualenv_exists(virtual_env):
        print(f"INFO: Virtual environment already exists: {virtual_env}")
    else:
        print(f"INFO: Creating virtual environment: {virtual_env}")
        subprocess.run([sys.executable, "-m", "venv", virtual_env], check=True)

    return virtual_env  # Exit the function if venv succeeded


def activate_virtualenv(virtualenv_path):
    """
    Activate a virtual environment given its path.
    """
    # Determine the current shell
    shell = os.path.basename(os.getenv("SHELL"))

    if shell in ("bash", "zsh"):
        activation_script = "activate"
    elif shell == "fish":
        activation_script = "activate.fish"
    elif sys.platform == "win32":
        activation_script = "Scripts/activate.bat"
    else:
        raise NotImplementedError("Unsupported shell or platform")

    activation_script_path = os.path.join(virtualenv_path, activation_script)

    # Check if the activation script exists
    if not os.path.exists(activation_script_path):
        raise FileNotFoundError(
            f"Activation script not found: {activation_script_path}"
        )

    # Activate the virtual environment
    try:
        subprocess.run(f"source {activation_script_path}", shell=True)
    except subprocess.CalledProcessError:
        raise RuntimeError("Failed to activate the virtual environment")


def install_package(pkg_name, virtual_env=DFLT_TEST_ENV, *, verbose=True):
    """
    Install a package in the virtual environment if not already installed.
    """
    try:
        capture_output = not verbose
        subprocess.run(
            [os.path.join(virtual_env, "bin", "pip"), "install", pkg_name],
            capture_output=capture_output,
            check=True,
        )
    except subprocess.CalledProcessError:
        pass


def _distribution_name(pkg_name: str) -> str:
    """The bare distribution name of a pip-installable requirement string.

    ``importlib.metadata`` looks distributions up by literal (normalized) name,
    whereas the ``pkg_resources`` API it replaced parsed its argument as a
    PEP 508 requirement. Callers rely on the latter -- ``diagnose_pkgs`` and the
    ``diagnose-pkg`` CLI both document a requirements file as valid input -- so
    the requirement is parsed here, before the lookup.

    >>> _distribution_name('pipoke')
    'pipoke'
    >>> _distribution_name('  pipoke >= 0.0.1  ')
    'pipoke'
    >>> _distribution_name('pipoke[extra] ; python_version > "3"')
    'pipoke'

    Malformed input raises ``InvalidRequirement`` (a ``ValueError``), as it did
    before.
    """
    return Requirement(pkg_name.strip()).name


def _pkg_folder(pkg_name: str) -> str:
    """The folder holding the code of the installed package named by ``pkg_name``.

    Raises ``pkg_metadata.PackageNotFoundError`` if no matching distribution is
    installed.
    """
    dist_name = _distribution_name(pkg_name)
    dist_location = pkg_metadata.distribution(dist_name).locate_file("")
    # realpath: the metadata API can hand back a path relative to a relative
    # sys.path entry (the cwd, notably), and this value is passed on to os.walk,
    # to unittest discovery, and to a pytest subprocess.
    return os.path.join(os.path.realpath(dist_location), dist_name.replace("-", "_"))


def is_package_installed(pkg_name):
    """
    Check if a package is installed in the virtual environment.

    ``pkg_name`` can be a bare distribution name or any pip-installable
    requirement string (version specifier, extras, environment markers).
    """
    try:
        pkg_metadata.distribution(_distribution_name(pkg_name))
        return True
    except pkg_metadata.PackageNotFoundError:
        return False


def dflt_pkg_diagnosis(imported_pkg):
    non_dunder_attributes = [
        attr for attr in dir(imported_pkg) if not attr.startswith("__")
    ]
    return {
        "non_dunder_attributes_count": len(non_dunder_attributes),
    }


def run_pkg_diagnosis(pkg_name, pkg_diagnosis=dflt_pkg_diagnosis):
    """
    Run a diagnosis function on the imported package.
    """
    try:
        imported_pkg = __import__(pkg_name)
        return pkg_diagnosis(imported_pkg)
    except ImportError:
        return None


def dflt_folder_diagnosis(pkg_folder):
    total_files = sum(len(files) for _, _, files in os.walk(pkg_folder))
    total_bytes = sum(
        os.path.getsize(os.path.join(root, file))
        for root, _, files in os.walk(pkg_folder)
        for file in files
    )

    return {
        "total_files": total_files,
        "total_bytes": total_bytes,
        # Add other useful information here
    }


def run_folder_diagnosis(pkg_name, folder_diagnosis=dflt_folder_diagnosis):
    """
    Run a diagnosis function on the folder containing the package's code folder.
    """
    try:
        return folder_diagnosis(_pkg_folder(pkg_name))
    except pkg_metadata.PackageNotFoundError:
        print(f"ERROR: Package not found: {pkg_name}")
        return None


import subprocess


def run_pkg_tests(pkg_name, virtual_env=DFLT_TEST_ENV):
    """
    Run tests (including doctests, unittest tests, and pytest tests) for the installed package.
    """
    import doctest
    import unittest

    try:
        pkg_folder = _pkg_folder(pkg_name)

        test_diagnoses = {}

        # Run doctests using doctest module
        try:
            doctest_results = doctest.testmod(pkg_name)
            test_diagnoses["doctest_results"] = {
                "attempts": doctest_results.attempted,
                "failures": doctest_results.failed,
            }
        except Exception:
            pass

        # Run unittest tests
        loader = unittest.TestLoader()
        suite = loader.discover(pkg_folder, pattern="test_*.py")
        unittest_runner = unittest.TextTestRunner(verbosity=2)
        unittest_result = unittest_runner.run(suite)
        test_diagnoses["unittest_results"] = {
            "total_tests_found": unittest_result.testsRun,
            "total_failures": len(unittest_result.failures),
            "total_errors": len(unittest_result.errors),
        }

        try:
            # Run pytest tests within the virtual environment
            cmd = [
                os.path.join(virtual_env, "bin", "python"),
                "-m",
                "pytest",
                pkg_folder,
            ]
            # Capture the output for analysis if needed
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
            )
            # Analyze the pytest output, parse the results, and extract relevant information
            # Example: You can count the number of passed and failed tests from the output
            # Sample code to count passed and failed tests (modify as needed)
            passed_tests = result.stdout.count("PASSED")
            failed_tests = result.stdout.count("FAILED")

            # Get test diagnoses
            test_diagnoses["pytest_results"] = {
                "total_tests_found": passed_tests + failed_tests,
                "total_passed_tests": passed_tests,
                "total_failed_tests": failed_tests,
            }
        except subprocess.CalledProcessError or Exception:
            pass

        return test_diagnoses

    except pkg_metadata.PackageNotFoundError:
        return None


URL_PATTERN = "https://pypi.python.org/pypi/{package}/json"


# Note: Also found in pipoke.distribution and yb package
def json_package_info(package, url_pattern=URL_PATTERN):
    """Return version of package on pypi.python.org using json.

    Makes a real HTTPS request to PyPI, so this example is illustrative only
    and is skipped by the doctest runner (pipoke#6): a PyPI outage or a
    network-restricted CI runner must not fail the test suite. See
    ``pipoke.tests.test_pkg_diagnosis.test_json_package_info`` for a
    network-free, mocked equivalent.

    >>> d = json_package_info('ps')  # doctest: +SKIP
    >>> isinstance(d, dict)  # doctest: +SKIP
    True
    >>> {'name', 'author', 'version'}.issubset(d['info'])  # doctest: +SKIP
    True

    """
    import requests

    response = requests.get(url_pattern.format(package=package))
    if response.status_code == requests.codes.ok:
        return response.json()
    else:
        return dict()


def dflt_json_info_extractor(pkg_name):
    from dol import path_get

    info_dict = json_package_info(pkg_name)
    extractor = path_get.paths_getter(
        [
            "info.description",
            "info.summary",
            "info.author",
            "info.version",
            "info.project_urls",
            "info.home_page",
            "releases",
        ],
        on_error=path_get.return_none_on_error,
    )
    d = extractor(info_dict)
    releases = d.pop("releases", ())
    d["n_releases"] = len(releases)
    if releases:
        release = next(iter(releases[d["info.version"]]), None)
        if release:
            d["last_release.size"] = release.get("size", None)
            d["last_relase.upload_time_iso_8601"] = release.get(
                "upload_time_iso_8601", None
            )
    return d


DiagnosisPair = tuple[str, Callable[[str], object]]
DiagnosisPairs = Iterable[DiagnosisPair]
DiagnosisDict = dict[str, object]
Diagnoses = Union[DiagnosisPairs, DiagnosisDict]


# default diagnoses,
# as a tuple of (name, diagnosis_func) pairs because python still has no frozendict!
DFLT_DIAGNOSES = (
    ("json_info", dflt_json_info_extractor),
    ("pkg_diagnosis_result", run_pkg_diagnosis),
    ("pkg_folder_diagnosis_result", run_folder_diagnosis),
    ("test_diagnosis_result", run_pkg_tests),
)

diagnosis_funcs = dict(DFLT_DIAGNOSES)
diagnosis_funcs["all_json_info"] = json_package_info


def _resolve_diagnoses(diagnoses: Diagnoses) -> DiagnosisDict:
    if not isinstance(diagnoses, Mapping):
        if isinstance(diagnoses, str):
            diagnoses = [diagnoses]

        def resolve_string_diagnoses(diagnoses):
            for d in diagnoses:
                if isinstance(d, str):
                    name = d
                    if name in diagnosis_funcs:
                        yield name, diagnosis_funcs[name]
                    else:
                        raise ValueError(f"Unknown diagnosis name: {name}")
                else:
                    yield d  # assume it's a diagnosis pair

        diagnoses = dict(resolve_string_diagnoses(diagnoses))

    return diagnoses


def _requirements(lines: Iterable[str]) -> list[str]:
    """The packages named in the lines of a requirements file.

    Blank lines and comments are skipped, and what a line says to pip after the package
    (``--hash``) is left out. A line that does not name a package (an option of pip, a
    path, a url) is skipped with a message.

    >>> _requirements(["# tools", "", "pytest>=7  # tests", "-r other.txt"])
    INFO: Skipped, not a package: -r other.txt
    ['pytest>=7']
    """
    text = "\n".join(line.rstrip("\r\n") for line in lines)
    text = re.sub(r"(?m)^\s*#.*$", "", text)  # first: a comment does not go on
    text = re.sub(r"\\(\n|\Z)", "", text)
    pkgs = []
    for line in text.splitlines():
        line = re.sub(
            r"(^|\s)#.*", "", line
        ).strip()  # as pip does: "a#b" has no comment
        if not line:
            continue
        pkg = re.split(r"\s--", line)[0].strip()
        try:
            Requirement(pkg)
        except InvalidRequirement:
            print(f"INFO: Skipped, not a package: {line}")
        else:
            pkgs.append(pkg)
    return pkgs


def _resolve_packages(pkgs: str | Iterable[str]) -> list[str]:
    """Resolve a string of packages or a filepath to a requirements file
    to a list of packages"""
    if not isinstance(pkgs, str):
        return list(pkgs)
    if os.path.isfile(pkgs):
        with open(pkgs, encoding="utf-8-sig") as f:
            return _requirements(f)
    return pkgs.split()


@runtime_checkable
class Settable(Protocol):
    """A protocol for objects obj that support obj[k] = v"""

    def __setitem__(self, k, v):
        """The method controlling self[k] = v"""


def _resolve_store_factory(store_factory: str | Callable[[], Settable]):
    if isinstance(store_factory, str):
        if store_factory == "dict":
            store_factory = dict
        elif os.path.isdir(store_factory):
            dirpath = store_factory
            from dol import Jsons

            store_factory = lambda: Jsons(dirpath)
        else:
            raise ValueError(
                f"Unknown store factory (if it's a folder, it doesn't exist: "
                f"{store_factory}"
            )
    return store_factory


def diagnose_pkgs(
    pkgs: str | Iterable[str],
    diagnoses: Diagnoses | Iterable[str] = DFLT_DIAGNOSES,
    store_factory: str | Callable[[], Settable] = dict,
    *,
    install_pkg_if_not_installed: bool = True,
    error_logger: Callable = print,
    verbose=True,
):
    """Diagnose a list of packages

    :param pkgs: A list of packages to diagnose (or a filepath to a requirements file)
    :param diagnoses: What diagnoses to run
        (dict, (name, func) pairs, or requirements file)
    :param store_factory: A factory that makes a store to store the results.
        If an (existing) folder path, will be stored in json files under that folder
    """
    pkgs = _resolve_packages(pkgs)
    diagnoses = _resolve_diagnoses(diagnoses)
    store_factory = _resolve_store_factory(store_factory)
    d = store_factory()
    for pkg in pkgs:
        d[pkg] = diagnose_pkg(
            pkg,
            diagnoses=diagnoses,
            install_pkg_if_not_installed=install_pkg_if_not_installed,
            error_logger=error_logger,
            verbose=verbose,
        )
    return d


def generate_diagnoses(
    pkg_name: str,
    diagnoses: Diagnoses = DFLT_DIAGNOSES,
    *,
    error_logger: Callable = print,
):
    """Runs through the diagnoses and yields the results.

    :param diagnoses: A dictionary of diagnoses
    :param pkg_name: The name of the package to diagnose
    :return: A generator of the results of the diagnoses

    Really, just goes through all (name, diagnosis_func) pairs in the diagnoses and
    applies the diagnosis_func to the pkg_name, yielding the (name, result) pairs.

    Here's an example using simple functions applied to the string 'pipoke'
    (but obviously, the intended use is to apply functions that actually analyze the
    package bearing the name pkg_name):

    >>> pkg_name = 'pipoke'
    >>> diagnoses = {'length': len, 'first_letter': lambda x: x[0]}
    >>> dict(generate_diagnoses(pkg_name, diagnoses))
    {'length': 6, 'first_letter': 'p'}

    """
    diagnoses = dict(diagnoses)
    for name, diagnosis in diagnoses.items():
        try:
            yield name, diagnosis(pkg_name)
        except Exception as e:
            error_logger(f"ERROR: {pkg_name=}, {name=}: {e}")


import subprocess
from contextlib import contextmanager


def _interpreter_flags():
    """The running Python's flags that shape which packages it sees.

    ``-I`` implies the others; ``-S`` is not passed on, since pip lives in
    site-packages.
    """
    flags = sys.flags
    if flags.isolated:
        return ["-I"]
    return (
        ["-E"] * bool(flags.ignore_environment)
        + ["-s"] * bool(flags.no_user_site)
        + ["-P"] * bool(getattr(flags, "safe_path", False))  # Python 3.11+
    )


def _pip(*args, verbose=True):
    """Run the running Python's pip, with the same isolation flags."""
    return subprocess.run(
        [sys.executable, *_interpreter_flags(), "-m", "pip", *args],
        capture_output=not verbose,
        check=True,
    )


def _pip_failure(e: subprocess.CalledProcessError) -> str:
    """The error, with the end of pip's error output when it was captured."""
    stderr = (
        e.stderr.decode(errors="replace") if isinstance(e.stderr, bytes) else e.stderr
    )
    stderr = (stderr or "").strip()
    return f"{e}\n{stderr[-1000:]}" if stderr else str(e)


@contextmanager
def manage_installation(pkg_name, install_pkg_if_not_installed=True, *, verbose=True):
    """Make ``pkg_name`` available for the block, and remove it after if this added it.

    The check, the install and the uninstall all use the running Python's
    environment (``sys.executable -m pip``). Only a package this call installed is
    uninstalled; a failed install is reported with a warning and uninstalls nothing.
    Dependencies the install brought in stay installed. Yields whether the package was
    already installed.
    """
    pkg_was_in_environment = False
    installed_here = False
    try:
        if install_pkg_if_not_installed:
            pkg_was_in_environment = is_package_installed(pkg_name)
            if not pkg_was_in_environment:
                try:
                    _pip("install", pkg_name, verbose=verbose)
                    installed_here = True
                except subprocess.CalledProcessError as e:
                    warnings.warn(
                        f"pip could not install {pkg_name!r}: {_pip_failure(e)}"
                    )
        yield pkg_was_in_environment
    finally:
        if installed_here:
            try:
                _pip("uninstall", "-y", _distribution_name(pkg_name), verbose=verbose)
            except subprocess.CalledProcessError as e:
                warnings.warn(
                    f"pip could not uninstall {pkg_name!r}: {_pip_failure(e)}"
                )


def diagnose_pkg(
    pkg_name: str,
    diagnoses: Diagnoses = DFLT_DIAGNOSES,
    *,
    install_pkg_if_not_installed: bool = True,
    error_logger: Callable = print,
    verbose=True,
):
    """Diagnose a package, given it's name

    :param pkg_name: The name of the package to diagnose
    :param diagnoses: A dictionary of diagnoses (name and function pairs)
    :param install_pkg_if_not_installed: Whether to install the package if it's not installed
    :param error_logger: A function to log errors
    """
    diagnoses = _resolve_diagnoses(diagnoses)

    with manage_installation(pkg_name, install_pkg_if_not_installed, verbose=verbose):
        d = dict(generate_diagnoses(pkg_name, diagnoses, error_logger=error_logger))

    return d


# def diagnose_pkg(
#     pkg_name: str,
#     diagnoses: Diagnoses = DFLT_DIAGNOSES,
#     *,
#     install_pkg_if_not_installed: bool = True,
#     error_logger: Callable = print,
# ):
#     """Diagnose a package, given it's name

#     :param pkg_name: The name of the package to diagnose
#     :param diagnoses: A dictionary of diagnoses (name and function pairs)
#     :param install_pkg_if_not_installed: Whether to install the package if it's not installed
#     :param error_logger: A function to log errors
#     """

#     diagnoses = _resolve_diagnoses(diagnoses)

#     pkg_was_in_environment = False
#     if install_pkg_if_not_installed:
#         pkg_was_in_environment = is_package_installed(pkg_name)

#         # Install the package if not in the environment
#         if not pkg_was_in_environment:
#             install_package(pkg_name)

#     d = dict(generate_diagnoses(pkg_name, diagnoses, error_logger=error_logger))

#     # Uninstall the package if it was installed in this process
#     if install_pkg_if_not_installed and not pkg_was_in_environment:
#         subprocess.run(['pip', 'uninstall', '-y', pkg_name])

#     return d

# Extras for pyenv:


def virtualenv_manager(
    virtual_env: str,
    virtual_envs_dir: str = "",  # empty string will have the effect of looking in the current directory
) -> str | None:
    """
    Check if a virtual environment was created using a specific manager,
    returning the name of the manager if found.

    :param virtual_env: The name of the virtual environment
    :param virtual_envs_dir: The directory where virtual environments are stored
    :return: The name of the virtual environment manager if found, None otherwise

    """
    virtual_envs_dir = virtual_envs_dir or ""
    virtual_env_path = os.path.join(virtual_envs_dir, virtual_env)
    # Check if it's a venv-created virtual environment
    venv_marker = os.path.join(virtual_env_path, "pyvenv.cfg")
    if os.path.exists(venv_marker):
        return "venv"

    # Check if it's a pyenv-created virtual environment
    pyenv_version_file = os.path.join(virtual_env_path, ".python-version")
    if os.path.exists(pyenv_version_file):
        return "pyenv"

    return None


def pyenv_exists():
    """
    Check if pyenv is installed.
    """
    try:
        subprocess.run(["pyenv", "--version"], check=True, capture_output=True)
        return True
    except FileNotFoundError:
        return False


def create_virtualenv_with_pyenv(virtual_environment_name):
    """
    Create a virtual environment using pyenv if it doesn't exist.

    :param virtual_environment_name: The name of the virtual environment
    :return True if the virtual environment exists or was created successfully, False otherwise
    """
    # Check if pyenv is installed
    if not pyenv_exists():
        raise ValueError("ERROR: pyenv not found")

    # Check if the virtual environment exists
    virtualenv_path = get_pyenv_virtualenv_path(virtual_environment_name)
    if virtualenv_path:
        print(f"INFO: Virtual environment already exists: {virtualenv_path}")
        return virtualenv_path

    # Create the virtual environment
    try:
        subprocess.run(["pyenv", "virtualenv", virtual_environment_name], check=True)
        return get_pyenv_virtualenv_path(virtual_environment_name)
    except subprocess.CalledProcessError:
        return False


def activate_virtualenv_with_pyenv(virtual_environment_name):
    """
    Activate a virtual environment using pyenv given its name.
    """
    # Check if pyenv is installed
    if not pyenv_exists():
        raise ValueError("ERROR: pyenv not found")

    # Check if the virtual environment exists
    virtualenv_path = get_pyenv_virtualenv_path(virtual_environment_name)
    if not virtualenv_path:
        raise ValueError(
            f"ERROR: Virtual environment not found: {virtual_environment_name}"
        )

    # Activate the virtual environment
    try:
        subprocess.run(["pyenv", "activate", virtual_environment_name], check=True)
    except subprocess.CalledProcessError:
        raise RuntimeError("Failed to activate the virtual environment")


def get_pyenv_virtualenv_path(virtual_environment_name):
    """
    Get the path of a virtual environment managed by pyenv given its name.
    """
    try:
        # Run the pyenv virtualenv-prefix command and capture the output
        cmd = ["pyenv", "virtualenv-prefix", virtual_environment_name]
        result = subprocess.run(cmd, capture_output=True, text=True)

        # Check if the command was successful and has output
        if result.returncode == 0 and result.stdout:
            return (
                result.stdout.strip()
            )  # Remove leading/trailing whitespace and return the path
        else:
            return None  # Return None if the command fails or has no output
    except FileNotFoundError:
        # Handle the case where pyenv is not found
        return None


import yp


def _bool_arg(string: str) -> bool:
    """Parse the value of a true/false option (``bool("False")`` is True).

    >>> _bool_arg("False"), _bool_arg("true")
    (False, True)
    """
    values = {
        "true": True,
        "yes": True,
        "1": True,
        "false": False,
        "no": False,
        "0": False,
    }
    try:
        return values[string.strip().lower()]
    except KeyError:
        raise argparse.ArgumentTypeError(f"not true or false: {string!r}") from None


def main():
    parser = argparse.ArgumentParser(
        description="Run package diagnosis on a list of packages"
    )
    parser.add_argument(
        "packages",
        metavar="package",
        type=str,
        nargs="+",
        help=(
            "The names of the packages to diagnose. Could be a single package name or "
            "multiple package names separated by strings. Could also be a local "
            "filepath to a requirements file (any file whose lines are pip installable)"
        ),
    )
    diagnoses_names = ", ".join(name for name, _ in diagnosis_funcs.items())
    parser.add_argument(
        "--diagnoses",
        type=str,
        nargs="+",
        default=DFLT_DIAGNOSES,
        help=(
            f"The names of the diagnoses to run. Any combination of: {diagnoses_names}. "
            f"If not specified: {', '.join(name for name, _ in DFLT_DIAGNOSES)}."
        ),
    )
    parser.add_argument(
        "--store_factory",
        type=str,
        default="dict",
        help=(
            "A factory for a store to store the results. "
            "Can be the path of an existing folder (the results are saved there, as json "
            'files), or "dict" (they are only printed).'
        ),
    )
    parser.add_argument(
        "--install_pkg_if_not_installed",
        type=_bool_arg,
        default=True,
        help="Whether to install the package if it is not installed",
    )
    parser.add_argument(
        "--verbose",
        type=_bool_arg,
        default=True,
        help="Whether to print verbose output",
    )

    args = parser.parse_args()

    # an argument is a package, whole ("pytest >= 7"), or a requirements file
    packages = []
    for arg in args.packages:
        packages += _resolve_packages(arg if os.path.isfile(arg) else [arg])

    # run diagnose_pkgs
    d = diagnose_pkgs(
        packages,
        args.diagnoses,
        args.store_factory,
        install_pkg_if_not_installed=args.install_pkg_if_not_installed,
        verbose=args.verbose,
    )

    # print the results
    print("------ RESULTS ------")
    # of these packages only: the store may be a folder that holds others
    print(json.dumps({pkg: d[pkg] for pkg in packages}, indent=2))


# script to run diagnose_pkgs from the command line
if __name__ == "__main__":
    main()
