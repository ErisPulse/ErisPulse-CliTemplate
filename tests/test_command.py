"""CLI 扩展命令骨架离线单元测试。"""

import importlib
import json
from argparse import ArgumentParser, Namespace
from pathlib import Path

from erispulse_cli_template.command import DemoCommand

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib


def test_metadata():
    cmd = DemoCommand()
    assert cmd.name == "demo"
    assert cmd.description
    assert "dm" in cmd.aliases
    assert cmd.category in {"project", "components", "config", "misc"}


def test_add_arguments():
    parser = ArgumentParser()
    DemoCommand().add_arguments(parser)
    args = parser.parse_args(["--name", "world", "--lang", "en", "--json"])
    assert args.name == "world"
    assert args.lang == "en"
    assert args.json is True


def test_add_arguments_defaults():
    parser = ArgumentParser()
    DemoCommand().add_arguments(parser)
    args = parser.parse_args([])
    assert args.name == "ErisPulse"
    assert args.lang == "zh-CN"
    assert args.json is False


def test_execute_json_en(capsys):
    DemoCommand().execute(Namespace(name="world", lang="en", json=True))
    payload = json.loads(capsys.readouterr().out)
    assert payload["greeting"] == "Hello, world"
    assert payload["framework"]


def test_execute_text_zh(capsys):
    DemoCommand().execute(Namespace(name="世界", lang="zh-CN", json=False))
    out = capsys.readouterr().out
    assert "你好，世界" in out
    assert "ErisPulse 版本" in out


def test_execute_lang_fallback(capsys):
    DemoCommand().execute(Namespace(name="world", lang="xx", json=True))
    payload = json.loads(capsys.readouterr().out)
    assert payload["greeting"] == "Hello, world"


def test_execute_all_languages(capsys):
    for lang in ("zh-CN", "zh-TW", "en", "ja", "ru"):
        DemoCommand().execute(Namespace(name="X", lang=lang, json=True))
        payload = json.loads(capsys.readouterr().out)
        assert "X" in payload["greeting"]


def test_entry_point_declaration_resolves():
    root = Path(__file__).resolve().parents[1]
    with (root / "pyproject.toml").open("rb") as fh:
        data = tomllib.load(fh)
    eps = data["project"]["entry-points"]["erispulse.cli.commands"]
    assert eps["demo"] == "erispulse_cli_template.command:DemoCommand"
    module, _, attr = eps["demo"].partition(":")
    assert getattr(importlib.import_module(module), attr) is DemoCommand
