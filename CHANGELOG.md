# 更新日志

记录发布状态之间的净差异，不记录开发过程。

## 0.1.0

- CLI 扩展脚手架：`DemoCommand(Command)` 骨架，经 entry-points 组 `erispulse.cli.commands` 注册为 `epsdk` 子命令
- 五语言文案键表（zh-CN / zh-TW / en / ja / ru），缺语言回落 en；`--json` 输出键名稳定
- 框架软依赖：`dependencies` 留空，运行时探测版本，未安装 ErisPulse 亦可导入与测试
- 离线单元测试、本地预览脚本（`tests/manual/`）与 lint + test + build 门禁
- `DemoCommand` 类属性声明 `min_sdk_version="2.13.0.dev0"`；CI lint job 内含 MIN_SDK 声明检查 step