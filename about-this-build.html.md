# About this build

This documentation was built on **2026-12-24 08:43 UTC** from commit 25cb0e5 on branch master, for **pipoke 0.0.26** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 25cb0e5bf5c41f2817d2a17e7c408f15ea777d52 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/pipoke     |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/pipoke                                                             |
| Run          | 51547869593                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 25cb0e5bf5c41f2817d2a17e7c408f15ea777d52 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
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

Latest release: 0.0.26, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/thorwhalen/pipoke && cd pipoke
git checkout 25cb0e5bf5c41f2817d2a17e7c408f15ea777d52
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
