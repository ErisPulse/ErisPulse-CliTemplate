[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-CliTemplate" />

# ErisPulse-CliTemplate

**ErisPulse CLI 拡張テンプレート — エントリポイントで `epsdk` にサブコマンドを登録。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) CLI 拡張のスキャフォールド。エントリポイントグループ `erispulse.cli.commands` に `Command` サブクラスを宣言すると、インストール後に `epsdk` が自動検出してサブコマンドとして登録する。

コマンドスケルトン、オフライン単体テスト、ローカルプレビュー、lint + test + build ゲートを同梱。

## テンプレートを使う

本テンプレートからリポジトリを作成し、4 か所の名前を変更する：

| 箇所 | テンプレート値 | 変更先 |
|---|---|---|
| パッケージディレクトリ / `pyproject.toml` の `name` | `erispulse_cli_template` / `ErisPulse-CliTemplate` | 自分のパッケージ名 |
| コマンドクラスの `name` | `demo` | 自分のサブコマンド名 |
| `aliases` | `["dm"]` | 自分の短縮形 |
| entry-point のキーと値 | `demo = "erispulse_cli_template.command:DemoCommand"` | 自分のクラスパス |

`epsdk create cli -n MyCommand` で同等のスケルトンを直接生成することもできます（このテンプレートのクローンは不要）。

## 構成

```
src/erispulse_cli_template/
├── __init__.py        # __version__
└── command.py         # DemoCommand(Command)
tests/
├── conftest.py        # collect_ignore = ["manual"]
├── test_command.py    # オフライン
└── manual/preview.py  # ローカルプレビュー、CI は収集しない
```

## 実装

`add_arguments` は引数登録のみ、`execute` は実行のみ。どちらも同期メソッド。

```python
from argparse import ArgumentParser, Namespace

from ErisPulse.CLI.base import Command


class HelloCommand(Command):
    name = "hello"
    description = "挨拶を出力"
    aliases = ["hi"]
    category = "misc"

    def add_arguments(self, parser: ArgumentParser) -> None:
        parser.add_argument("--name", default="ErisPulse", help="呼び名")

    def execute(self, args: Namespace) -> None:
        print(f"こんにちは、{args.name}")
```

`category` は `project` / `components` / `config` / `misc` を取り、空文字列は `misc` に入る。

## エントリポイントを宣言

```toml
[project.entry-points."erispulse.cli.commands"]
hello = "erispulse_cli_hello.command:HelloCommand"
```

値は `Command` サブクラスでも、複数のサブクラスを含むモジュールでもよい。モジュール内の各サブクラスが登録される。

## インストールと確認

```bash
pip install -e .
epsdk hello --name 世界
epsdk --help
```

## ローカルプレビュー

インストールせずにコマンドを実行できる：

```bash
PYTHONPATH=src python tests/manual/preview.py demo --name 世界
PYTHONPATH=src python tests/manual/preview.py demo --help
```

## チェック

```bash
ruff check .
pytest -q
python -m build
```

フレームワークはソフト依存：`dependencies` は空のまま、バージョンは実行時に探測する。ErisPulse 未インストールでも本パッケージの import とテストが可能。

開発ルールは [AGENTS.md](AGENTS.md)。完全なガイドはフレームワーク `docs/zh-CN/developer-guide/cli/`。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [StorageDriverTemplate](https://github.com/ErisPulse/ErisPulse-StorageDriverTemplate) · [ドキュメント](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-CliTemplate/issues)

</div>