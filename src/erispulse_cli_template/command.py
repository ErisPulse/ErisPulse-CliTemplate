"""CLI 扩展命令示例（epsdk 经 erispulse.cli.commands 入口点发现并注册）。"""

from __future__ import annotations

import json
from argparse import ArgumentParser, Namespace
from typing import ClassVar

from ErisPulse.CLI.base import Command

_I18N = {
    "greeting": {
        "zh-CN": "你好，{name}",
        "zh-TW": "你好，{name}",
        "en": "Hello, {name}",
        "ja": "こんにちは、{name}",
        "ru": "Привет, {name}",
    },
    "framework": {
        "zh-CN": "ErisPulse 版本",
        "zh-TW": "ErisPulse 版本",
        "en": "ErisPulse version",
        "ja": "ErisPulse バージョン",
        "ru": "Версия ErisPulse",
    },
}

_LANGS = ("zh-CN", "zh-TW", "en", "ja", "ru")


def _t(key: str, lang: str, **fmt: str) -> str:
    table = _I18N.get(key, {})
    text = table.get(lang) or table.get("en") or key
    return text.format(**fmt) if fmt else text


def _framework_version() -> str:
    """软依赖探测：ErisPulse 未安装时返回 unknown，不抛错。"""
    try:
        from ErisPulse import __version__ as fw_version
    except ImportError:
        return "unknown"
    return str(fw_version)


class DemoCommand(Command):
    """示例命令：打印问候与框架版本。"""

    name = "demo"
    description = "示例 CLI 扩展命令"
    aliases: ClassVar[list[str]] = ["dm"]
    category = "misc"
    min_sdk_version = "2.13.0.dev0"

    def add_arguments(self, parser: ArgumentParser) -> None:
        """
        注册命令参数。

        :param parser: [ArgumentParser] 该命令的解析器。
        :return: [None] 无返回值。
        """
        parser.add_argument("--name", default="ErisPulse", help="称呼")
        parser.add_argument("--lang", default="zh-CN", choices=list(_LANGS), help="输出语言")
        parser.add_argument("--json", action="store_true", help="以 JSON 输出")

    def execute(self, args: Namespace) -> None:
        """
        执行命令。

        :param args: [Namespace] 解析后的参数。
        :return: [None] 无返回值。
        """
        payload = {
            "greeting": _t("greeting", args.lang, name=args.name),
            "framework": _framework_version(),
        }
        if args.json:
            print(json.dumps(payload, ensure_ascii=False))
            return
        print(payload["greeting"])
        print(f"{_t('framework', args.lang)}: {payload['framework']}")
