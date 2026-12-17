# NotepadCP systemd 单元高亮

[English](README.md) · [实现细节和验证](docs/development.md#中文)

给 systemd 的服务、定时器、套接字、挂载等单元文件着色。支持常见段名、指令、注释、引号字符串和数字；编辑器也可以补全常用指令。

在支持当前插件格式的 NotepadCP 0.2.6 或更新版本中，打开「插件 → 插件管理 → 安装 JSON 清单」，选择 [systemd-units.json](systemd-units.json)，再打开单元文件或[示例服务](examples/archive-report.service)。

只做高亮，不执行代码，不修改 systemd。[MIT](LICENSE)
