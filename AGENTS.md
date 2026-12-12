# ErisPulse-CliTemplate 开发事项

你必须遵守以下规则：

## 协议与兼容
- 1. 命令经入口点组 `erispulse.cli.commands` 注册，值为 `Command` 子类；`name`/`description` 必填，`aliases`/`category` 可选
- 2. `category` 取 `project`/`components`/`config`/`misc`，空串归入 misc
- 3. 框架为软依赖：不声明 ErisPulse 硬依赖，运行时探测版本；`Command` 子类须声明类属性 `min_sdk_version`，地板按实际使用的 SDK API 推断
- 4. 兼容优先：已发布的命令名、别名、参数名与输出结构不得破坏；变更走新参数或新命令

## 代码与测试
- 5. 公共方法完整 docstring（:param/:return/:raises）与类型标注；注释只写客观事实，不写设计缘由与历史叙事
- 6. `add_arguments` 只注册参数，`execute` 只执行；`execute` 为同步方法，不得抛出未捕获异常
- 7. 文案集中在 i18n 键表，缺语言回落 `en`；行为参数集中定义，不散落硬编码
- 8. 修 bug 先有红测试；测试离线运行，禁止真实网络请求与读取用户 config；异常路径与正常路径同等对待
- 9. 手工预览脚本入 `tests/manual/`，conftest `collect_ignore` 排除
- 10. 用法示例只走 `epsdk <命令>`，不展示绕过入口点机制的直接 import

## 文档与发布
- 11. 用户可感知变更更新 CHANGELOG.md（净差异，不记过程）；版本号三处一致：pyproject.toml、包内 `__version__`、CHANGELOG
- 12. README 分语言（英 README.md + 中 README.zh-CN.md + 繁中/日/俄），简洁事实式；发布走 GitHub Release 触发 PyPI

## 提交信息
- 13. 一行主题：Conventional Commits 类型前缀 + 中文概述；禁括号副标题、禁过程状态注记；细节归 CHANGELOG