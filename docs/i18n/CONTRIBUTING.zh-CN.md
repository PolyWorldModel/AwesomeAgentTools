[English](../../CONTRIBUTING.md) · **简体中文** · [日本語](CONTRIBUTING.ja.md) · [한국어](CONTRIBUTING.ko.md)

# 参与 AwesomeAgentTools

发现失效链接、更好的替代方案或遗漏的工具？欢迎在 Issue 中附上官方链接，并说明这款工具能解决什么问题。如需更正已有条目，请注明工具名称。

## 提交拉取请求

1. 先在 [catalog.json](../../catalog.json) 中检查是否已收录该工具。
2. 每次添加或更新一个条目。用简短的描述帮助读者选工具。如果你与该项目有关联，请在拉取请求中说明。
3. 新增工具、修改名称或用途时，同步更新 `i18n/zh-CN.json`、`i18n/ja.json` 和 `i18n/ko.json` 中的 `uses`。键名与 `catalog.json` 中的工具名称保持一致。
4. 运行 `python build.py` 和 `python build.py --check`，将改动的源文件和生成文件一并提交到拉取请求。

## 预览网站

在项目根目录下，使用 Python 虚拟环境运行以下命令。

```sh
python -m pip install -r site/requirements.txt
python site/generate.py
```

在浏览器中打开 `_site/index.html`。
