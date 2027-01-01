**English** · [简体中文](docs/i18n/CONTRIBUTING.zh-CN.md) · [日本語](docs/i18n/CONTRIBUTING.ja.md) · [한국어](docs/i18n/CONTRIBUTING.ko.md)

# Contribute to AwesomeAgentTools

Found a broken link, a better alternative or a tool we missed? Open an issue with the official link and a task the tool solves. For a correction, include the name of the existing entry.

## Send a pull request

1. Check [catalog.json](catalog.json) for an existing entry.
2. Add or update one record. Use a short description that helps someone choose the tool. Mention any affiliation in the pull request.
3. When adding or renaming a tool or changing its description, update its entry in `uses` in `i18n/zh-CN.json`, `i18n/ja.json` and `i18n/ko.json`. Use the exact name from `catalog.json` as the key.
4. Run `python build.py` and `python build.py --check`. Include the changed source files and generated files in your pull request.

## Preview the website

From the project root, run these commands in a Python virtual environment.

```sh
python -m pip install -r site/requirements.txt
python site/generate.py
```

Open `_site/index.html` in your browser.
