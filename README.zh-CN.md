# Beaver 习惯追踪：简体中文与本地离线版

本项目基于 [daya0576/beaverhabits](https://github.com/daya0576/beaverhabits) 开发，保留原有 Python + NiceGUI 架构和数据格式。

## 在这台 Windows 电脑上使用

项目请放在 **E 盘**。本地脚本会将 Python 环境、依赖缓存、临时文件和习惯数据保存在项目目录中，并拒绝在其他盘运行。

1. 首次安装：联网运行 `prepare-local.cmd`。需要已有 Python 和 pip 以准备安装工具；之后下载的独立 Python 3.13 和应用依赖会放在 E 盘。
2. 日常使用：双击 `start-local.cmd`，保持服务窗口打开。
3. 浏览器访问 **http://127.0.0.1:8081**。不需要注册账号，可以断开外网继续使用。
4. 关闭服务窗口或按 `Ctrl+C` 可停止服务。

日常启动直接调用已经安装的 Python，不调用 uv、pip，也不会下载、更新依赖。离线是指不需要外部互联网；浏览器与本机服务之间仍然通过本地 HTTP / WebSocket 通信。服务关闭后不能继续读写。

如果 8081 端口被其他程序占用，可在 PowerShell 中运行：

```powershell
.\scripts\start-local.ps1 -Port 8082
```

然后打开 `http://127.0.0.1:8082`。脚本可以从其他工作目录调用；内部会切换到项目目录。

## 使用方法

- 右上角菜单 → **添加**：输入习惯名称，按回车保存。可以添加 `#标签`，例如 `每天阅读 #学习`。
- 首页点击日期方格完成打卡；长按方格可输入笔记，选择“完成”或“未完成”保存。
- 点击习惯名称查看日历、历史图表和笔记；编辑按钮可设置周期及完成状态。
- **工具 → 排序与归档**：调整顺序，查看归档习惯。
- **工具 → 导出**：将数据导出为 JSON 备份；**工具 → 导入**：恢复 JSON 或 CSV。

## 数据位置与备份

项目目录中的：

| 路径 | 内容 |
| --- | --- |
| `.user/local@beaverhabits.com.json` | 本地账号的习惯、打卡、标签及笔记 |
| `.user/local@beaverhabits.com.json.bak` | 上一次有效保存的习惯文件；主文件损坏时自动尝试恢复 |
| `.user/habits.db` | SQLite 账号配置、笔记图片等数据 |
| `.user/.nicegui/` | 本地界面会话 |
| `.user/local-secrets.json` | 本地会话密钥，启动时自动生成 |
| `.venv/` | 应用运行环境 |
| `.runtime/python/` | 首次准备下载的 Python 运行时 |
| `.runtime/cache/`、`.runtime/tmp/` | 下载缓存与临时文件 |

可以随时导出 JSON 备份习惯记录。如需完整备份，包括笔记图片和配置，请先停止服务，再复制整个 `.user` 文件夹。请勿只依赖浏览器缓存保存数据。

习惯文件采用完整写入临时文件、刷新到磁盘后原子替换的方式保存，并保留上一份有效 JSON。电脑磁盘故障仍需要额外的导出或文件夹备份来恢复。

这些目录都被 Git 忽略，不会上传到仓库。首次准备完成后，运行应用不需要 GitHub、云端账户、Docker 或远程数据库。

## 离线模式与语言

`start-local.cmd` 默认启用 `OFFLINE_MODE=true`，只监听 `127.0.0.1`，默认使用简体中文和 `Asia/Shanghai` 时区。本地账号名只是磁盘中的标识，不会发送邮件。

离线模式会关闭在线登录、支付、分析、错误上报、邮件和 Telegram 备份；页面的脚本、样式、图标和字体由本机提供，并通过内容安全策略阻止页面访问外部资源。帮助说明也可离线查看。外部网页地址如果出现在原始笔记或文档中，仍需要外网才能访问。

可在项目根目录创建 `.env`，改用英文或其他时区：

```dotenv
LANGUAGE=en
TIME_ZONE=Asia/Shanghai
```

修改后重启服务。支持 `LANGUAGE=zh-CN` 和 `LANGUAGE=en`。内置完成状态只翻译显示文字，原有 `yes`、`no` 等数据值不变；用户自定义状态和习惯名称不会被自动翻译。

## 开发与验证

如需安装测试依赖，在已经准备好的项目目录中运行：

```powershell
. .\scripts\local-paths.ps1
& .\.runtime\bootstrap\bin\uv.exe sync --locked --python 3.13 --managed-python
& .\.venv\Scripts\python.exe -m pytest tests --basetemp=.runtime/test-tmp -q
```

不要把 `.user`、`.venv`、`.runtime` 上传到 GitHub。保留上游 BSD-3-Clause 许可证和原作者声明。
