# About this build

This documentation was built on **2026-12-23 15:52 UTC** from commit 420965f on branch master, for **pipoke 0.0.25** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 420965faa98d2648ff65ad8670bc7f609c7e3a7c |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/pipoke     |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/pipoke                                                             |
| Run          | 51373813037                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 420965faa98d2648ff65ad8670bc7f609c7e3a7c (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.28  |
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

Latest release: 0.0.25, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/thorwhalen/pipoke && cd pipoke
git checkout 420965faa98d2648ff65ad8670bc7f609c7e3a7c
pip install "epythet==0.2.28"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
