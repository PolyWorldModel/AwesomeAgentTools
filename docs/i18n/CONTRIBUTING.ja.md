[English](../../CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md) · **日本語** · [한국어](CONTRIBUTING.ko.md)

# AwesomeAgentTools への貢献

リンク切れ、より適した代替ツール、未掲載のツールに気づいたら、Issue に公式リンクとそのツールで解決できる課題を記載してください。既存の項目を修正する場合は、ツール名もお知らせください。

## プルリクエストを送る

1. [catalog.json](../../catalog.json) で、すでに掲載されていないか確認します。
2. 一度に追加または更新するのは 1 件です。ツール選びに役立つ短い説明を添えてください。プロジェクトの関係者である場合は、プルリクエストにその旨を明記してください。
3. ツールを追加したり、名前や用途を変更したりする場合は、`i18n/zh-CN.json`、`i18n/ja.json`、`i18n/ko.json` の `uses` も更新します。キーには `catalog.json` のツール名をそのまま使います。
4. `python build.py` と `python build.py --check` を実行し、変更したソースファイルと生成ファイルをプルリクエストに含めてください。

## サイトをプレビューする

Python の仮想環境を有効にし、プロジェクトのルートディレクトリで次のコマンドを実行します。

```sh
python -m pip install -r site/requirements.txt
python site/generate.py
```

ブラウザで `_site/index.html` を開きます。
