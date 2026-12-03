# Tender

A [Gemini](https://geminiprotocol.net/) (the protocol) low-level client, implemented in Python.

![Python versions](https://img.shields.io/pypi/pyversions/gemini-tender.svg) ![Version](https://img.shields.io/pypi/v/gemini-tender.svg) ![License](https://img.shields.io/pypi/l/gemini-tender.svg)

[PyPI](https://pypi.org/project/gemini-tender/) - [Documentation](https://epocdotfr.github.io/tender/) - [Source code](https://github.com/EpocDotFr/tender) - [Issue tracker](https://github.com/EpocDotFr/tender/issues) - [Changelog](https://github.com/EpocDotFr/tender/releases)

> [!TIP]
> See also: [Harbor](https://github.com/EpocDotFr/harbor), the accompanying server; and [Wayfarer](https://github.com/EpocDotFr/wayfarer), the accompanying [TUI](https://en.wikipedia.org/wiki/Text-based_user_interface) client.

## Development

### Getting source code and installing the package

Requires pip >= 25.1 in a virtualenv.

  1. Clone the repository
  2. From the package's root: `pip install --editable . --group dev`

### Previewing the documentation

```shell
zensical serve
```

### Releasing the package

  1. `__version__` in `src/tender/__init__.py` must be updated beforehand. It should adhere to [Semantic Versioning](https://semver.org/spec/v2.0.0.html)
  2. Create an associated Git tag (must exactly match the aforementioned version)
  3. `rm -rf dist/ && python -m build`
  4. `twine upload dist/*`
  5. An associated GitHub release must be created following the [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format
