[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-CliTemplate" />

# ErisPulse-CliTemplate

**ErisPulse CLI 扩展模板——经入口点向 `epsdk` 注册子命令。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) CLI 扩展的脚手架。在入口点组 `erispulse.cli.commands` 下声明 `Command` 子类，装包后 `epsdk` 自动发现并注册为子命令。

自带命令骨架、离线单元测试、本地预览脚本与 lint + test + build 门禁。

## 使用模板

用本模板创建你的仓库，然后改四处名字：

| 位置 | 模板值 | 改成 |
|---|---|---|
| 包目录 / `pyproject.toml` 的 `name` | `erispulse_cli_template` / `ErisPulse-CliTemplate` | 你的包名 |
| 命令类 `name` | `demo` | 你的子命令名 |
| `aliases` | `["dm"]` | 你的简写 |
| entry-point 键与值 | `demo = "erispulse_cli_template.command:DemoCommand"` | 你的类路径 |

也可直接用 `epsdk create cli -n MyCommand` 生成同类骨架，无需克隆本模板。

## 结构

```
src/erispulse_cli_template/
├── __init__.py        # __version__
└── command.py         # DemoCommand(Command)
tests/
├── conftest.py        # collect_ignore = ["manual"]
├── test_command.py    # 离线
└── manual/preview.py  # 本地预览，CI 不收集
```

## 实现

`add_arguments` 只注册参数，`execute` 只执行，两者都是同步方法。

```python
from argparse import ArgumentParser, Namespace

from ErisPulse.CLI.base import Command


class HelloCommand(Command):
    name = "hello"
    description = "打印问候"
    aliases = ["hi"]
    category = "misc"

    def add_arguments(self, parser: ArgumentParser) -> None:
        parser.add_argument("--name", default="ErisPulse", help="称呼")

    def execute(self, args: Namespace) -> None:
        print(f"你好，{args.name}")
```

`category` 取 `project` / `components` / `config` / `misc`，空串归入 `misc`。

## 声明入口点

```toml
[project.entry-points."erispulse.cli.commands"]
hello = "erispulse_cli_hello.command:HelloCommand"
```

值可指向 `Command` 子类，也可指向含多个子类的模块——模块内每个子类都会被注册。

## 安装并验证

```bash
pip install -e .
epsdk hello --name 世界
epsdk --help
```

## 本地预览

不装包也能跑命令：

```bash
PYTHONPATH=src python tests/manual/preview.py demo --name 世界
PYTHONPATH=src python tests/manual/preview.py demo --help
```

## 检查

```bash
ruff check .
pytest -q
python -m build
```

框架为软依赖：`dependencies` 留空、运行时探测版本，因此未安装 ErisPulse 也能导入本包并跑测试。

开发规则见 [AGENTS.md](AGENTS.md)。完整指南见框架 `docs/zh-CN/developer-guide/cli/`。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [StorageDriverTemplate](https://github.com/ErisPulse/ErisPulse-StorageDriverTemplate) · [文档](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-CliTemplate/issues)

</div>