[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-CliTemplate" />

# ErisPulse-CliTemplate

**ErisPulse CLI 擴充模板——透過入口點向 `epsdk` 註冊子命令。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) CLI 擴充的腳手架。在入口點群組 `erispulse.cli.commands` 下宣告 `Command` 子類別，安裝套件後 `epsdk` 自動發現並註冊為子命令。

自帶命令骨架、離線單元測試、本地預覽腳本與 lint + test + build 門禁。

## 使用模板

用本模板建立你的倉庫，然後改四處名稱：

| 位置 | 模板值 | 改成 |
|---|---|---|
| 套件目錄 / `pyproject.toml` 的 `name` | `erispulse_cli_template` / `ErisPulse-CliTemplate` | 你的套件名 |
| 命令類別 `name` | `demo` | 你的子命令名 |
| `aliases` | `["dm"]` | 你的簡寫 |
| entry-point 鍵與值 | `demo = "erispulse_cli_template.command:DemoCommand"` | 你的類別路徑 |

也可直接用 `epsdk create cli -n MyCommand` 產生同類骨架，無需複製本模板。

## 結構

```
src/erispulse_cli_template/
├── __init__.py        # __version__
└── command.py         # DemoCommand(Command)
tests/
├── conftest.py        # collect_ignore = ["manual"]
├── test_command.py    # 離線
└── manual/preview.py  # 本地預覽，CI 不收集
```

## 實作

`add_arguments` 只註冊參數，`execute` 只執行，兩者都是同步方法。

```python
from argparse import ArgumentParser, Namespace

from ErisPulse.CLI.base import Command


class HelloCommand(Command):
    name = "hello"
    description = "列印問候"
    aliases = ["hi"]
    category = "misc"

    def add_arguments(self, parser: ArgumentParser) -> None:
        parser.add_argument("--name", default="ErisPulse", help="稱呼")

    def execute(self, args: Namespace) -> None:
        print(f"你好，{args.name}")
```

`category` 取 `project` / `components` / `config` / `misc`，空字串歸入 `misc`。

## 宣告入口點

```toml
[project.entry-points."erispulse.cli.commands"]
hello = "erispulse_cli_hello.command:HelloCommand"
```

值可指向 `Command` 子類別，也可指向含多個子類別的模組——模組內每個子類別都會被註冊。

## 安裝並驗證

```bash
pip install -e .
epsdk hello --name 世界
epsdk --help
```

## 本地預覽

不安裝套件也能跑命令：

```bash
PYTHONPATH=src python tests/manual/preview.py demo --name 世界
PYTHONPATH=src python tests/manual/preview.py demo --help
```

## 檢查

```bash
ruff check .
pytest -q
python -m build
```

框架為軟依賴：`dependencies` 留空、執行期探測版本，因此未安裝 ErisPulse 也能匯入本套件並跑測試。

開發規則見 [AGENTS.md](AGENTS.md)。完整指南見框架 `docs/zh-CN/developer-guide/cli/`。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [StorageDriverTemplate](https://github.com/ErisPulse/ErisPulse-StorageDriverTemplate) · [文件](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-CliTemplate/issues)

</div>