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
