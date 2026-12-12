[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-CliTemplate" />

# ErisPulse-CliTemplate

**ErisPulse CLI extension template — register `epsdk` subcommands via entry-points.**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

Scaffold for an [ErisPulse](https://github.com/ErisPulse/ErisPulse) CLI extension. Declare a `Command` subclass under the `erispulse.cli.commands` entry-point group; once installed, `epsdk` discovers and registers it as a subcommand.

Ships with the command skeleton, offline unit tests, a local preview harness and a lint + test + build gate.

## Use this template

Create your repository from this template, then rename four places:

| Place | Template value | Change to |
|---|---|---|
| Package dir / `pyproject.toml` `name` | `erispulse_cli_template` / `ErisPulse-CliTemplate` | your package name |
| Command class `name` | `demo` | your subcommand name |
| `aliases` | `["dm"]` | your shortcuts |
| entry-point key and value | `demo = "erispulse_cli_template.command:DemoCommand"` | your class path |

Alternatively, `epsdk create cli -n MyCommand` generates the same skeleton directly — no need to clone this template.

## Structure

```
src/erispulse_cli_template/
├── __init__.py        # __version__
└── command.py         # DemoCommand(Command)
tests/
├── conftest.py        # collect_ignore = ["manual"]
├── test_command.py    # offline
└── manual/preview.py  # local preview, not collected by CI
```

## Implement

`add_arguments` only registers arguments; `execute` only runs. Both are synchronous.

```python
from argparse import ArgumentParser, Namespace

from ErisPulse.CLI.base import Command


class HelloCommand(Command):
    name = "hello"
    description = "Print a greeting"
    aliases = ["hi"]
    category = "misc"

    def add_arguments(self, parser: ArgumentParser) -> None:
        parser.add_argument("--name", default="ErisPulse", help="who to greet")

    def execute(self, args: Namespace) -> None:
        print(f"Hello, {args.name}")
```

`category` takes `project` / `components` / `config` / `misc`; an empty string falls into `misc`.

## Declare the entry-point

```toml
[project.entry-points."erispulse.cli.commands"]
hello = "erispulse_cli_hello.command:HelloCommand"
```

The value may point at a `Command` subclass or at a module containing several — every subclass in the module gets registered.

## Install and verify

```bash
pip install -e .
epsdk hello --name world
epsdk --help
```

## Local preview

Run the command without installing the package:

```bash
PYTHONPATH=src python tests/manual/preview.py demo --name world
PYTHONPATH=src python tests/manual/preview.py demo --help
```

## Checks

```bash
ruff check .
pytest -q
python -m build
```

The framework is a soft dependency: `dependencies` stays empty and the version is probed at runtime, so the package imports and tests run without ErisPulse installed.

Development rules: [AGENTS.md](AGENTS.md). Full guide: framework `docs/zh-CN/developer-guide/cli/`.

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [StorageDriverTemplate](https://github.com/ErisPulse/ErisPulse-StorageDriverTemplate) · [Documentation](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-CliTemplate/issues)

</div>