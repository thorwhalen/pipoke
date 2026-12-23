> built 2026-12-23 15:10 UTC from ad4cea2 (master) · pipoke 0.0.24. Details: build_info.json

# index.html.md

# What’s this?

Some tools to get data from pypi and kick it around, for fun and profit.

Minus the profit.

You can do stuff in python, but also have a CLI for most of the stuff.

```bash
$ python pipoke/pkg_vs_words.py is-not-a-pkg-name "numpy,exists,but,this_crazy_pkg,does,not"
{'this_crazy_pkg', 'but', 'exists', 'does'}
```

So ‘numpy’ and ‘not’ are already registered with pypi.
But hey, the good news is ‘but’ and ‘does’ aren’t.
Inspired to write some code bearing that name?

# Cool! How do I install it?

```bash
pip install pipoke
```

Enough said.

# Play

```python
from pipoke.pkg_vs_words import all_words, pkg_names
all_words  # set of all English words (according to wordnet)
pkg_names  # set of all PyPi package names. All at the point the list was slurped
```

You can have your own fun with that. Here are a few things to get you started.

All pkg_names that are valid English words:

```python
from pipoke.pkg_vs_words import all_words, pkg_names
set(all_words).intersection(pkg_names)
```

All valid English words that are no “taken” by the pypi namespace:

```python
from pipoke.pkg_vs_words import all_words, pkg_names
set(all_words).difference(pkg_names)
```

All english words, package names, and intersection of both… that end with py:

```python
from pipoke.pkg_vs_words import words_and_pkg_names_satisfying_condition
words_and_pkg_names_satisfying_condition(lambda w: w.endswith('py'), print_counts=True)
```

All english words, package names, and intersection of both… that contain py or pi:

```python
from pipoke.pkg_vs_words import words_and_pkg_names_satisfying_condition
import pipoke.word_conditions as wc
words_and_pkg_names_satisfying_condition(wc.contains_py_or_pi, print_counts=True)
```

Want to search with a regular expression? Got you covered.
The above search is actually equivalent to:

```python
from pipoke.pkg_vs_words import words_and_pkg_names_satisfying_regex
words_and_pkg_names_satisfying_regex('.*(py|pi).*', print_counts=True)
```

# Get stuff

The repository comes with a data folder that contains a pickle containing a set of words (from wordnet)
and a set of pypi package names (well {pkg_name: pkg_url_stub, } to be exact).

But you probably want to update that pypi list from time to time. And you can do so with

```python
from pipoke.pypi_store import refresh_saved_pkg_name_stub
refresh_saved_pkg_name_stub()
```

Get dict of information for a pkg_name:

```python
from pipoke.pypi_store import info_of_pkg_from_web
pkg_name = 'pipoke'
info_of_pkg_from_web(pkg_name)
```

# And by the way

You have a CLI for many of these things too.


# api.html.md

# API reference

| [`pipoke`](_autosummary/pipoke.html.md#module-pipoke)   | pipoke   |
|-------------------------------------------------------------------------|----------|


# _autosummary/pipoke.html.md

# pipoke

pipoke

### Functions

| `words_and_pkg_names_satisfying_condition`(cond)                                             |                                                                                                 |
|----------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| [`words_and_pkg_names_satisfying_regex`](_autosummary/pipoke.html.md#pipoke.words_and_pkg_names_satisfying_regex)(regex) | Get (English) words, pypi package names, and strings that are both words and package names.     |
| [`is_not_a_pkg_name`](_autosummary/pipoke.html.md#pipoke.is_not_a_pkg_name)([regex, words])           | Filter words, keeping only those that are not already pypi package names.                       |
| [`refresh_saved_pkg_name_stub`](_autosummary/pipoke.html.md#pipoke.refresh_saved_pkg_name_stub)([verbose, ...]) | Update the `{pkg_name: pkg_stub}` stored data with a fresh call to `get_updated_pkg_name_stub`. |
| [`info_of_pkg_from_web`](_autosummary/pipoke.html.md#pipoke.info_of_pkg_from_web)(pkg_name)              | Get dict of information for a pkg_name                                                          |
| [`get_version`](_autosummary/pipoke.html.md#pipoke.get_version)(package[, url_pattern])         | Return version of package on pypi.python.org using json.                                        |

### pipoke.get_version(package, url_pattern='https://pypi.python.org/pypi/{package}/json')

Return version of package on pypi.python.org using json.

```pycon
>>> get_version('py2store')
'0.1.15'
```

### pipoke.info_of_pkg_from_web(pkg_name)

Get dict of information for a pkg_name

* **Parameters:**
  **pkg_name**
* **Returns:**

### pipoke.is_not_a_pkg_name(regex='.\*', words=None)

Filter words, keeping only those that are not already pypi package names.

* **Parameters:**
  * **regex** – Extra (regular expression) filter to apply
  * **words** – The words you want to filter. By default will take all (simple) words of the (wordnet) dictionary.
* **Returns:**
  The subset of input words that are not pypi package names

### pipoke.refresh_saved_pkg_name_stub(verbose=True, `*`, save_to=None, write_text_file=True)

Update the `{pkg_name: pkg_stub}` stored data with a fresh call to
`get_updated_pkg_name_stub`.

The refreshed copy is written to the user’s app folder by default, not into the
installed package, which is read-only in many installs.

* **Parameters:**
  * **save_to** – Where to write the gzipped TSV cache.
    Defaults to `pkg_names_user_filepath`.
  * **write_text_file** – Also write a plain `pkg_list.txt` of the names, one per
    line, alongside `save_to`.

### pipoke.words_and_pkg_names_satisfying_regex(regex, print_counts=False)

Get (English) words, pypi package names, and strings that are both words and package names.

* **Parameters:**
  * **regex** – Regular expression that should match the WHOLE string
  * **print_counts** – Print count statistics
* **Returns:**

### Modules

| [`distribution`](_autosummary/pipoke.distribution.html.md#module-pipoke.distribution)       | Tools to run on PyPi distribution of packages.                                                                            |
|------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| [`misc`](_autosummary/pipoke.misc.html.md#module-pipoke.misc)                       | Miscellaneous helpers for relating python objects to modules and package names.                                           |
| [`pkg_diagnosis`](_autosummary/pipoke.pkg_diagnosis.html.md#module-pipoke.pkg_diagnosis)     | Pip installed package diagnosis The tools here will help you install and diagnose packages in a test virtual environment. |
| [`pkg_vs_words`](_autosummary/pipoke.pkg_vs_words.html.md#module-pipoke.pkg_vs_words)       | Compare package names with words (e.g. which package names are also dictionary words).                                    |
| [`pypi_store`](_autosummary/pipoke.pypi_store.html.md#module-pipoke.pypi_store)           | A mapping view to pypi projects Is now maintained in the `https://pypi.org/project/yp/` project.                          |
| [`word_conditions`](_autosummary/pipoke.word_conditions.html.md#module-pipoke.word_conditions) | Small predicates on words, used to characterize package names.                                                            |


# _autosummary/pipoke.distribution.html.md

# pipoke.distribution

Tools to run on PyPi distribution of packages.

### Functions

| [`ensure_json_package_info`](_autosummary/pipoke.distribution.html.md#pipoke.distribution.ensure_json_package_info)(package_info)    | Gets and validates package info dicts from various sources.                     |
|--------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| [`format_str_vals_of_dict`](_autosummary/pipoke.distribution.html.md#pipoke.distribution.format_str_vals_of_dict)(d, \*[, ...])     | Traverse the values of a dict and apply string formatting to them, recursively. |
| [`get_version`](_autosummary/pipoke.distribution.html.md#pipoke.distribution.get_version)(package[, url_pattern])       | Return version of package on pypi.python.org using json.                        |
| `increment_version`(version_str)                                                           |                                                                                 |
| [`json_package_info`](_autosummary/pipoke.distribution.html.md#pipoke.distribution.json_package_info)(package[, url_pattern]) | Return version of package on pypi.python.org using json.                        |
| `last_release_date`(package)                                                               |                                                                                 |
| `my_setup`(\*\*setup_kwargs)                                                               |                                                                                 |
| [`package_info`](_autosummary/pipoke.distribution.html.md#pipoke.distribution.package_info)(package[, url_pattern])      | Return version of package on pypi.python.org using json.                        |
| `release_dates`(package)                                                                   |                                                                                 |
| `release_versions`(package)                                                                |                                                                                 |
| [`ujoin`](_autosummary/pipoke.distribution.html.md#pipoke.distribution.ujoin)(\*args)                             | Join strings with the url seperator (/).                                        |

### Classes

| [`PartialFormatter`](_autosummary/pipoke.distribution.html.md#pipoke.distribution.PartialFormatter)()   | A string formatter that won't complain if the fields are only partially formatted.   |
|-----------------------------------------------------------------------|--------------------------------------------------------------------------------------|

### *class* pipoke.distribution.PartialFormatter

Bases: [`Formatter`](https://docs.python.org/3/library/string.html#string.Formatter)

A string formatter that won’t complain if the fields are only partially formatted.
But note that you will lose the spec part of your template (e.g. in {foo:1.2f},
you’ll loose the 1.2f if not foo is given – but {foo} will remain).

### pipoke.distribution.ensure_json_package_info(package_info)

Gets and validates package info dicts from various sources.

Namely, this is used in functions like `releases`, `release_dates` etc. so
that we can use them bother as fetcher+parser and as  parsers (giving them the
same info dict we already fetched, so we don’t have to fetch the info twice).

### pipoke.distribution.format_str_vals_of_dict(d, `*`, max_formatting_loops=10, \*\*kwargs)

Traverse the values of a dict and apply string formatting to them, recursively.

* **Parameters:**
  * **d** – The template dict containing both format strings to be populated/embodied
    and (possibly) values to do so.
  * **max_formatting_loops** – The maximum number of loops.
  * **kwargs** – Extra values to use to populate string formats
* **Returns:**
  A (shallow) copy of the filled out (i.e. populated/embodied) dict

```pycon
>>> d = {
...     'filepath': '{root}/{file}.{ext}',
...     'ext': 'txt'
... }
>>> format_str_vals_of_dict(d, root='ROOT', file='FILE')
{'filepath': 'ROOT/FILE.txt', 'ext': 'txt'}
```

Note that if the input mapping `d` and the kwargs have a conflict, the mapping
version is used!

```pycon
>>> format_str_vals_of_dict(d, root='ROOT', file='FILE', ext='will_not_be_used')
{'filepath': 'ROOT/FILE.txt', 'ext': 'txt'}
```

But if you want to override an input mapping, you can – the usual way:

```pycon
>>> format_str_vals_of_dict(dict(d, ext='will_be_used'), root='ROOT', file='FILE')
{'filepath': 'ROOT/FILE.will_be_used', 'ext': 'will_be_used'}
```

If you don’t provide enough fields to satisfy all the format fields in the values
of `d`, you’ll be told to bugger off.

```pycon
>>> format_str_vals_of_dict(d, root='ROOT')
Traceback (most recent call last):
...
ValueError: I won't be able to complete that. You'll need to provide the values for:
  file
```

And it’s recursive…

```pycon
>>> d = {
...     'filepath': '{root}/{filename}',
...     'filename': '{file}.{ext}'
... }
>>> my_configs = {'root': 'ROOT', 'file': 'FILE', 'ext': 'EXT'}
>>> format_str_vals_of_dict(d, **my_configs)
{'filepath': 'ROOT/FILE.EXT', 'filename': 'FILE.EXT'}
```

# TODO: Could make the above work if filename is give, but not file nor ext!
#  At least as an option.

### pipoke.distribution.get_version(package, url_pattern='https://pypi.python.org/pypi/{package}/json')

Return version of package on pypi.python.org using json.

```pycon
>>> get_version('py2store')
'0.1.15'
```

### pipoke.distribution.json_package_info(package, url_pattern='https://pypi.python.org/pypi/{package}/json')

Return version of package on pypi.python.org using json.

Makes a real HTTPS request to PyPI, so this example is illustrative only
and is skipped by the doctest runner (pipoke#6): a PyPI outage or a
network-restricted CI runner must not fail the test suite. See
`pipoke.tests.test_distribution.test_json_package_info` for a
network-free, mocked equivalent.

```pycon
>>> d = json_package_info('ps')
>>> isinstance(d, dict)
True
>>> {'name', 'author', 'version'}.issubset(d['info'])
True
```

### pipoke.distribution.package_info(package, url_pattern='https://pypi.python.org/pypi/{package}/json')

Return version of package on pypi.python.org using json.

Makes a real HTTPS request to PyPI, so this example is illustrative only
and is skipped by the doctest runner (pipoke#6): a PyPI outage or a
network-restricted CI runner must not fail the test suite. See
`pipoke.tests.test_distribution.test_json_package_info` for a
network-free, mocked equivalent.

```pycon
>>> d = json_package_info('ps')
>>> isinstance(d, dict)
True
>>> {'name', 'author', 'version'}.issubset(d['info'])
True
```

### pipoke.distribution.ujoin(\*args)

Join strings with the url seperator (/).

Note that will add a / where it’s missing (as in between ‘[https://pypi.org](https://pypi.org)’ and ‘project/’),
and only use one if two consecutive tokens use respectively end and start with a /
(as in ‘project/’ and ‘/pipoke/’).

```pycon
>>> ujoin('https://pypi.org', 'project/', '/pipoke/')
'https://pypi.org/project/pipoke/'
```

Extremal cases

```pycon
>>> ujoin('https://pypi.org')
'https://pypi.org'
>>> ujoin('https://pypi.org/')
'https://pypi.org/'
>>> ujoin('')
''
>>> ujoin()
''
```


# _autosummary/pipoke.misc.html.md

# pipoke.misc

Miscellaneous helpers for relating python objects to modules and package names.

### Functions

| [`is_from_module`](_autosummary/pipoke.misc.html.md#pipoke.misc.is_from_module)(obj, module)                 | Check if an object "belongs" to a module.                                             |
|----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| [`multiple_word_vs_pkgs_regex_stats`](_autosummary/pipoke.misc.html.md#pipoke.misc.multiple_word_vs_pkgs_regex_stats)(patterns) | Get proportions of english and pkg names that satisfy a regex pattern                 |
| [`second_party_names`](_autosummary/pipoke.misc.html.md#pipoke.misc.second_party_names)(module[, obj_filt])      | Generator of module attribute names that point to object the module actually defines. |
| [`subsequence_counts`](_autosummary/pipoke.misc.html.md#pipoke.misc.subsequence_counts)([n, n_of_top_counts])    | Get counts of subsequences of letters in english and pypi pkg words                   |
| `word_vs_pkgs_regex_stats`(regex)                                                            |                                                                                       |
| `words_containing_py_free_for_pkg`()                                                         |                                                                                       |
| `words_ending_with_py_free_for_pkg`()                                                        |                                                                                       |
| `words_starting_with_py_free_for_pkg`()                                                      |                                                                                       |

### pipoke.misc.is_from_module(obj, module)

Check if an object “belongs” to a module.

```pycon
>>> import collections
>>> is_from_module(collections.ChainMap, collections)
True
>>> is_from_module(is_from_module, collections)
False
```

### pipoke.misc.multiple_word_vs_pkgs_regex_stats(patterns)

Get proportions of english and pkg names that satisfy a regex pattern

* **Parameters:**
  **patterns**
* **Returns:**

### pipoke.misc.second_party_names(module, obj_filt=None)

Generator of module attribute names that point to object the module actually defines.

* **Parameters:**
  * **module** – Module (object)
  * **obj_filt** – Boolean function applied to object to filter it in
* **Returns:**

```pycon
>>> import collections
>>> names = sorted(second_party_names(collections))
>>> 'ChainMap' in names and 'OrderedDict' in names
True
```

Names the module merely imports are excluded:

```pycon
>>> 'abc' in names
False
```

`obj_filt` narrows the result further:

```pycon
>>> classes = sorted(second_party_names(collections, lambda o: isinstance(o, type)))
>>> 'Counter' in classes and 'namedtuple' not in classes
True
```

### pipoke.misc.subsequence_counts(n=2, n_of_top_counts=10)

Get counts of subsequences of letters in english and pypi pkg words

* **Parameters:**
  * **n**
  * **n_of_top_counts**
* **Returns:**


# _autosummary/pipoke.pkg_diagnosis.html.md

# pipoke.pkg_diagnosis

Pip installed package diagnosis
The tools here will help you install and diagnose packages in a test virtual
environment.

Here, checkout diagnose_pkgs, which takes a list of packages and runs a list of
diagnoses on each package, returning a dictionary of the results.
This functionality is also available from the command line using the script
diagnose_pkgs.py (or the shell script diagnose-pkgs).

### Functions

| [`activate_virtualenv`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.activate_virtualenv)(virtualenv_path)              | Activate a virtual environment given its path.                                                                   |
|----------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| [`activate_virtualenv_with_pyenv`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.activate_virtualenv_with_pyenv)(...)               | Activate a virtual environment using pyenv given its name.                                                       |
| [`create_virtualenv`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.create_virtualenv)([virtual_env, ...])             | Create a virtual environment using specified managers if it doesn't exist.                                       |
| [`create_virtualenv_with_pyenv`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.create_virtualenv_with_pyenv)(...)                 | Create a virtual environment using pyenv if it doesn't exist.                                                    |
| [`current_virtual_environment_path`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.current_virtual_environment_path)()                | Returns the path of the current virtual environment the function is called from                                  |
| `dflt_folder_diagnosis`(pkg_folder)                                                                |                                                                                                                  |
| `dflt_json_info_extractor`(pkg_name)                                                               |                                                                                                                  |
| `dflt_pkg_diagnosis`(imported_pkg)                                                                 |                                                                                                                  |
| [`diagnose_pkg`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.diagnose_pkg)(pkg_name[, diagnoses, ...])          | Diagnose a package, given it's name                                                                              |
| [`diagnose_pkgs`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.diagnose_pkgs)(pkgs[, diagnoses, ...])             | Diagnose a list of packages                                                                                      |
| `fullpath`(path)                                                                                   |                                                                                                                  |
| [`generate_diagnoses`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.generate_diagnoses)(pkg_name[, diagnoses, ...])    | Runs through the diagnoses and yields the results.                                                               |
| [`get_pyenv_virtualenv_path`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.get_pyenv_virtualenv_path)(...)                    | Get the path of a virtual environment managed by pyenv given its name.                                           |
| [`install_package`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.install_package)(pkg_name[, virtual_env, verbose]) | Install a package in the virtual environment if not already installed.                                           |
| [`is_package_installed`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.is_package_installed)(pkg_name)                    | Check if a package is installed in the virtual environment.                                                      |
| [`json_package_info`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.json_package_info)(package[, url_pattern])         | Return version of package on pypi.python.org using json.                                                         |
| `main`()                                                                                           |                                                                                                                  |
| [`manage_installation`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.manage_installation)(pkg_name[, ...])              | Make `pkg_name` available for the block, and remove it after if this added it.                                   |
| [`pyenv_exists`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.pyenv_exists)()                                    | Check if pyenv is installed.                                                                                     |
| [`run_folder_diagnosis`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.run_folder_diagnosis)(pkg_name[, ...])             | Run a diagnosis function on the folder containing the package's code folder.                                     |
| [`run_pkg_diagnosis`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.run_pkg_diagnosis)(pkg_name[, pkg_diagnosis])      | Run a diagnosis function on the imported package.                                                                |
| [`run_pkg_tests`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.run_pkg_tests)(pkg_name[, virtual_env])            | Run tests (including doctests, unittest tests, and pytest tests) for the installed package.                      |
| `venv_virtualenv_exists`(virtual_env)                                                              |                                                                                                                  |
| [`virtualenv_manager`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.virtualenv_manager)(virtual_env[, ...])            | Check if a virtual environment was created using a specific manager, returning the name of the manager if found. |
| [`virtualenv_path`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.virtualenv_path)(virtual_env[, virtual_envs_dir])  | Get the path of a virtual environment given its name.                                                            |

### Classes

| [`Settable`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.Settable)(\*args, \*\*kwargs)   | A protocol for objects obj that support obj[k] = v   |
|---------------------------------------------------------------------------------|------------------------------------------------------|

### *class* pipoke.pkg_diagnosis.Settable(\*args, \*\*kwargs)

Bases: [`Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol)

A protocol for objects obj that support obj[k] = v

### pipoke.pkg_diagnosis.activate_virtualenv(virtualenv_path)

Activate a virtual environment given its path.

### pipoke.pkg_diagnosis.activate_virtualenv_with_pyenv(virtual_environment_name)

Activate a virtual environment using pyenv given its name.

### pipoke.pkg_diagnosis.create_virtualenv(virtual_env=None, virtual_envs_dir='')

Create a virtual environment using specified managers if it doesn’t exist.

* **Parameters:**
  **virtual_env** – The path to the virtual environment
  :return True if the virtual environment exists or was created successfully, False otherwise

### pipoke.pkg_diagnosis.create_virtualenv_with_pyenv(virtual_environment_name)

Create a virtual environment using pyenv if it doesn’t exist.

* **Parameters:**
  **virtual_environment_name** – The name of the virtual environment
  :return True if the virtual environment exists or was created successfully, False otherwise

### pipoke.pkg_diagnosis.current_virtual_environment_path()

Returns the path of the current virtual environment the function is called from

### pipoke.pkg_diagnosis.diagnose_pkg(pkg_name, diagnoses=(('json_info', <function dflt_json_info_extractor>), ('pkg_diagnosis_result', <function run_pkg_diagnosis>), ('pkg_folder_diagnosis_result', <function run_folder_diagnosis>), ('test_diagnosis_result', <function run_pkg_tests>)), \*, install_pkg_if_not_installed=True, error_logger=<built-in function print>, verbose=True)

Diagnose a package, given it’s name

* **Parameters:**
  * **pkg_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the package to diagnose
  * **diagnoses** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable)[[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)], [`object`](https://docs.python.org/3/builtins/functions.html#object)]]], [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`object`](https://docs.python.org/3/builtins/functions.html#object)]]) – A dictionary of diagnoses (name and function pairs)
  * **install_pkg_if_not_installed** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to install the package if it’s not installed
  * **error_logger** ([`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable)) – A function to log errors

### pipoke.pkg_diagnosis.diagnose_pkgs(pkgs, diagnoses=(('json_info', <function dflt_json_info_extractor>), ('pkg_diagnosis_result', <function run_pkg_diagnosis>), ('pkg_folder_diagnosis_result', <function run_folder_diagnosis>), ('test_diagnosis_result', <function run_pkg_tests>)), store_factory=<class 'dict'>, \*, install_pkg_if_not_installed=True, error_logger=<built-in function print>, verbose=True)

Diagnose a list of packages

* **Parameters:**
  * **pkgs** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – A list of packages to diagnose (or a filepath to a requirements file)
  * **diagnoses** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable)[[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)], [`object`](https://docs.python.org/3/builtins/functions.html#object)]]], [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`object`](https://docs.python.org/3/builtins/functions.html#object)], [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]) – What diagnoses to run
    (dict, (name, func) pairs, or requirements file)
  * **store_factory** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable)[[], [`Settable`](_autosummary/pipoke.pkg_diagnosis.html.md#pipoke.pkg_diagnosis.Settable)]) – A factory that makes a store to store the results.
    If an (existing) folder path, will be stored in json files under that folder

### pipoke.pkg_diagnosis.generate_diagnoses(pkg_name, diagnoses=(('json_info', <function dflt_json_info_extractor>), ('pkg_diagnosis_result', <function run_pkg_diagnosis>), ('pkg_folder_diagnosis_result', <function run_folder_diagnosis>), ('test_diagnosis_result', <function run_pkg_tests>)), \*, error_logger=<built-in function print>)

Runs through the diagnoses and yields the results.

* **Parameters:**
  * **diagnoses** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable)[[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)], [`object`](https://docs.python.org/3/builtins/functions.html#object)]]], [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`object`](https://docs.python.org/3/builtins/functions.html#object)]]) – A dictionary of diagnoses
  * **pkg_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the package to diagnose
* **Returns:**
  A generator of the results of the diagnoses

Really, just goes through all (name, diagnosis_func) pairs in the diagnoses and
applies the diagnosis_func to the pkg_name, yielding the (name, result) pairs.

Here’s an example using simple functions applied to the string ‘pipoke’
(but obviously, the intended use is to apply functions that actually analyze the
package bearing the name pkg_name):

```pycon
>>> pkg_name = 'pipoke'
>>> diagnoses = {'length': len, 'first_letter': lambda x: x[0]}
>>> dict(generate_diagnoses(pkg_name, diagnoses))
{'length': 6, 'first_letter': 'p'}
```

### pipoke.pkg_diagnosis.get_pyenv_virtualenv_path(virtual_environment_name)

Get the path of a virtual environment managed by pyenv given its name.

### pipoke.pkg_diagnosis.install_package(pkg_name, virtual_env=None, `*`, verbose=True)

Install a package in the virtual environment if not already installed.

### pipoke.pkg_diagnosis.is_package_installed(pkg_name)

Check if a package is installed in the virtual environment.

`pkg_name` can be a bare distribution name or any pip-installable
requirement string (version specifier, extras, environment markers).

### pipoke.pkg_diagnosis.json_package_info(package, url_pattern='https://pypi.python.org/pypi/{package}/json')

Return version of package on pypi.python.org using json.

Makes a real HTTPS request to PyPI, so this example is illustrative only
and is skipped by the doctest runner (pipoke#6): a PyPI outage or a
network-restricted CI runner must not fail the test suite. See
`pipoke.tests.test_pkg_diagnosis.test_json_package_info` for a
network-free, mocked equivalent.

```pycon
>>> d = json_package_info('ps')
>>> isinstance(d, dict)
True
>>> {'name', 'author', 'version'}.issubset(d['info'])
True
```

### pipoke.pkg_diagnosis.manage_installation(pkg_name, install_pkg_if_not_installed=True, `*`, verbose=True)

Make `pkg_name` available for the block, and remove it after if this added it.

The check, the install and the uninstall all use the running Python’s
environment (`sys.executable -m pip`). Only a package this call installed is
uninstalled; a failed install is reported with a warning and uninstalls nothing.
Dependencies the install brought in stay installed. Yields whether the package was
already installed.

### pipoke.pkg_diagnosis.pyenv_exists()

Check if pyenv is installed.

### pipoke.pkg_diagnosis.run_folder_diagnosis(pkg_name, folder_diagnosis=<function dflt_folder_diagnosis>)

Run a diagnosis function on the folder containing the package’s code folder.

### pipoke.pkg_diagnosis.run_pkg_diagnosis(pkg_name, pkg_diagnosis=<function dflt_pkg_diagnosis>)

Run a diagnosis function on the imported package.

### pipoke.pkg_diagnosis.run_pkg_tests(pkg_name, virtual_env=None)

Run tests (including doctests, unittest tests, and pytest tests) for the installed package.

### pipoke.pkg_diagnosis.virtualenv_manager(virtual_env, virtual_envs_dir='')

Check if a virtual environment was created using a specific manager,
returning the name of the manager if found.

* **Parameters:**
  * **virtual_env** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the virtual environment
  * **virtual_envs_dir** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – The directory where virtual environments are stored
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None)
* **Returns:**
  The name of the virtual environment manager if found, None otherwise

### pipoke.pkg_diagnosis.virtualenv_path(virtual_env, virtual_envs_dir='')

Get the path of a virtual environment given its name.


# _autosummary/pipoke.pkg_vs_words.html.md

# pipoke.pkg_vs_words

Compare package names with words (e.g. which package names are also dictionary words).

### Functions

| `disp_str_for_counts`(words, pkgs, pkgs_words)                                               |                                                                                             |
|----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| `get_all_words_from_wordnet`()                                                               |                                                                                             |
| [`is_not_a_pkg_name`](_autosummary/pipoke.pkg_vs_words.html.md#pipoke.pkg_vs_words.is_not_a_pkg_name)([regex, words])           | Filter words, keeping only those that are not already pypi package names.                   |
| `is_standard_lib_path`(path)                                                                 |                                                                                             |
| `standard_lib_module_names`([...])                                                           |                                                                                             |
| `str_for_func`(func)                                                                         |                                                                                             |
| `words_and_pkg_names_satisfying_condition`(cond)                                             |                                                                                             |
| [`words_and_pkg_names_satisfying_regex`](_autosummary/pipoke.pkg_vs_words.html.md#pipoke.pkg_vs_words.words_and_pkg_names_satisfying_regex)(regex) | Get (English) words, pypi package names, and strings that are both words and package names. |

### pipoke.pkg_vs_words.is_not_a_pkg_name(regex='.\*', words=None)

Filter words, keeping only those that are not already pypi package names.

* **Parameters:**
  * **regex** – Extra (regular expression) filter to apply
  * **words** – The words you want to filter. By default will take all (simple) words of the (wordnet) dictionary.
* **Returns:**
  The subset of input words that are not pypi package names

### pipoke.pkg_vs_words.words_and_pkg_names_satisfying_regex(regex, print_counts=False)

Get (English) words, pypi package names, and strings that are both words and package names.

* **Parameters:**
  * **regex** – Regular expression that should match the WHOLE string
  * **print_counts** – Print count statistics
* **Returns:**


# _autosummary/pipoke.pypi_store.html.md

# pipoke.pypi_store

A mapping view to pypi projects
Is now maintained in the `https://pypi.org/project/yp/` project.

Kept as a backward-compatible re-export shim: everything here comes from
`yp.base`.


# _autosummary/pipoke.word_conditions.html.md

# pipoke.word_conditions

Small predicates on words, used to characterize package names.

### Functions

| `contains_py`(w)    |    |
|---------------------|----|
| `ends_with_py`(w)   |    |
| `starts_with_py`(w) |    |


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-23 15:10 UTC** from commit ad4cea2 on branch master, for **pipoke 0.0.24** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.24) is behind the latest release on PyPI (0.0.25): `pip install pipoke` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | ad4cea259a229152ea9b3fa6a632ccf41241240c |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/pipoke     |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/pipoke                                                             |
| Run          | 51364804988                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | ad4cea259a229152ea9b3fa6a632ccf41241240c (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.26  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                           |
|---------------|---------------------------|
| theme         | auto (Sphinx theme furo)  |
| accent        | #00658d                   |
| api_generator | autosummary               |
| ignore        | tests/, scrap/, examples/ |
| agent_outputs | true                      |
| aggregates    | md                        |
| ai_artifacts  | true                      |

## Package on PyPI

Latest release: 0.0.25, newer than the documented version (0.0.24).

## Reproduce

```bash
git clone https://github.com/thorwhalen/pipoke && cd pipoke
git checkout ad4cea259a229152ea9b3fa6a632ccf41241240c
pip install "epythet==0.2.26"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


