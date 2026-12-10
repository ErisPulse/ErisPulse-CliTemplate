"""本地预览：模拟 epsdk 发现并运行 DemoCommand（不依赖入口点扫描）。

用法（SDK venv）：
    PYTHONPATH=src python tests/manual/preview.py demo --name 世界
    PYTHONPATH=src python tests/manual/preview.py demo --help
"""

import sys
from argparse import ArgumentParser

from erispulse_cli_template.command import DemoCommand


def main(argv: list[str] | None = None) -> int:
    parser = ArgumentParser(prog="epsdk (preview)")
    sub = parser.add_subparsers(dest="command")

    cmd = DemoCommand()
    cmd_parser = sub.add_parser(cmd.name, help=cmd.description, aliases=cmd.aliases)
    cmd.add_arguments(cmd_parser)

    args = parser.parse_args(argv)
    if getattr(args, "command", None):
        cmd.execute(args)
    else:
        parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
