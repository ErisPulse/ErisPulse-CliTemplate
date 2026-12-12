[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-CliTemplate" />

# ErisPulse-CliTemplate

**Шаблон CLI-расширения ErisPulse — регистрация подкоманд `epsdk` через entry-points.**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

Каркас CLI-расширения [ErisPulse](https://github.com/ErisPulse/ErisPulse). Объявите подкласс `Command` в группе entry-points `erispulse.cli.commands` — после установки `epsdk` обнаружит его и зарегистрирует как подкоманду.

В комплекте: каркас команды, офлайн-тесты, скрипт локального предпросмотра и гейт lint + test + build.

## Использование шаблона

Создайте репозиторий из этого шаблона и переименуйте четыре места:

| Место | Значение в шаблоне | Заменить на |
|---|---|---|
| Каталог пакета / `name` в `pyproject.toml` | `erispulse_cli_template` / `ErisPulse-CliTemplate` | имя вашего пакета |
| `name` класса команды | `demo` | имя вашей подкоманды |
| `aliases` | `["dm"]` | ваши сокращения |
| Ключ и значение entry-point | `demo = "erispulse_cli_template.command:DemoCommand"` | путь к вашему классу |

Аналогичный каркас можно создать напрямую командой `epsdk create cli -n MyCommand` — клонировать шаблон не нужно.

## Структура

```
src/erispulse_cli_template/
├── __init__.py        # __version__
└── command.py         # DemoCommand(Command)
tests/
├── conftest.py        # collect_ignore = ["manual"]
├── test_command.py    # офлайн
└── manual/preview.py  # локальный предпросмотр, CI не собирает
```

## Реализация

`add_arguments` только регистрирует аргументы, `execute` только выполняет. Оба метода синхронные.

```python
from argparse import ArgumentParser, Namespace

from ErisPulse.CLI.base import Command


class HelloCommand(Command):
    name = "hello"
    description = "Вывести приветствие"
    aliases = ["hi"]
    category = "misc"

    def add_arguments(self, parser: ArgumentParser) -> None:
        parser.add_argument("--name", default="ErisPulse", help="к кому обратиться")

    def execute(self, args: Namespace) -> None:
        print(f"Привет, {args.name}")
```

`category` принимает `project` / `components` / `config` / `misc`; пустая строка попадает в `misc`.

## Объявление entry-point

```toml
[project.entry-points."erispulse.cli.commands"]
hello = "erispulse_cli_hello.command:HelloCommand"
```

Значение может указывать на подкласс `Command` или на модуль с несколькими подклассами — регистрируется каждый подкласс модуля.

## Установка и проверка

```bash
pip install -e .
epsdk hello --name мир
epsdk --help
```

## Локальный предпросмотр

Запуск команды без установки пакета:

```bash
PYTHONPATH=src python tests/manual/preview.py demo --name мир
PYTHONPATH=src python tests/manual/preview.py demo --help
```

## Проверки

```bash
ruff check .
pytest -q
python -m build
```

Фреймворк — мягкая зависимость: `dependencies` пуст, версия определяется во время выполнения, поэтому пакет импортируется и тестируется без установленного ErisPulse.

Правила разработки: [AGENTS.md](AGENTS.md). Полное руководство: `docs/zh-CN/developer-guide/cli/` во фреймворке.

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [StorageDriverTemplate](https://github.com/ErisPulse/ErisPulse-StorageDriverTemplate) · [Документация](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-CliTemplate/issues)

</div>