# Development and verification

The single UTF-8 manifest is the installation artifact. This repository was generated from NotepadCP plugin template commit `c1fc6bf61f63cd6ffea020b6926159272ad374dd` and then narrowed to the syntax capability. No systemd implementation code or external syntax pack is bundled.

- File detection covers the 11 extensions documented by [systemd.unit(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html). No built-in NotepadCP suffix is overridden. Drop-ins named `.conf` still use the editor’s general config syntax by default; select **Language → Systemd-unit** manually.
- The lexer is not a systemd parser or validator. At this host version brackets and operators aren’t styled separately; only the words in known section names are. Because comment markers aren’t anchored by the host, an unquoted inline hash or semicolon may be miscolored. Continuations, expansion, directive context, validation and embedded-language parsing are outside scope. Quotes protect comment punctuation inside quoted strings. There are no block comment rules.
- This plugin reads only through the editor’s existing syntax engine; the example unit files are non-deployment fixtures. Syntax is based on [systemd.syntax(7)](https://www.freedesktop.org/software/systemd/man/latest/systemd.syntax.html) and common directives from the upstream [service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html), [execution](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html), [resource control](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html) and [timer](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html) reference pages.

Run `python3 -m unittest discover -s tests -v` for manifest/fixture checks. For a host smoke test, start NotepadCP with `NOTEPADCP_CONFIG_DIR` pointed at an empty absolute directory, install the manifest through Plugins, open both examples, and verify common directives, comments, both quotes, a numbered duration and a string containing Chinese. Remove the plugin and confirm that the dedicated language is gone. Do not install or start the example units in systemd.

## 中文

插件从 NotepadCP 模板创建，安装件只有一个 JSON。按 systemd 官方文档中的 11 种后缀识别，不抢占宿主内置的通用 `.conf`；需要时可在「语言 → Systemd-unit」手选。宿主不为方括号或操作符单独着色；注释匹配没有行首限制，未加引号的行内井号或分号可能误着色。不验证单元配置，不处理续行、命令内嵌语言或变量展开。

运行上述 Python 检查后，用空配置目录手动安装插件并打开示例，检查段名、指令、注释、引号、数字和中文。示例仅供编辑器预览，不部署。
