[![Awesome Agent Tools — 2026 年版](../../site/cover.svg)](https://polyworldmodel.github.io/AwesomeAgentTools/index.ja.html)

[English](../../README.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Discord](https://discord.gg/3MFVmUaV7B)

必要な成果を伝えると、エージェントが **13 分野のツール 111 件**から適切なものを選びます。

**ツールを検索**　[https://polyworldmodel.github.io/AwesomeAgentTools/index.ja.html](https://polyworldmodel.github.io/AwesomeAgentTools/index.ja.html#index)

## 試せる4つのタスク

| 依頼とツール | 結果の例 |
| --- | --- |
| [出張の手配](https://polyworldmodel.github.io/AwesomeAgentTools/index.ja.html?task=trip#index) · 航空券とホテルの確認メールから旅程表を作る。 | 9:30 上海発・深圳行きの便、15:00 ホテルにチェックイン。 |
| [動画の編集](https://polyworldmodel.github.io/AwesomeAgentTools/index.ja.html?task=video#index) · インタビューから30秒を切り出し、中国語の字幕を付ける。 | やり取りが完結する中国語字幕付きの30秒動画。 |
| [注文の分析](https://polyworldmodel.github.io/AwesomeAgentTools/index.ja.html?task=orders#index) · 各店舗の注文をまとめ、販売チャネル別に前週と比較する。 | 前週比で100件減少。うち90件はライブ配信経由。 |
| [サイトの不具合調査](https://polyworldmodel.github.io/AwesomeAgentTools/index.ja.html?task=web#index) · 送信ボタンが反応しない原因を調べる。 | クリックは検出され、送信先が HTTP 500 を返していた。 |

## 使い方

次のメッセージとリポジトリのリンクを Codex または Claude Code に送ります。

> このリポジトリを読んでおいてください。これから作業を頼んだら、まず手元のツールを使い、足りないものがあればここから探して作業を進めてください。
>
> [https://github.com/PolyWorldModel/AwesomeAgentTools](https://github.com/PolyWorldModel/AwesomeAgentTools)

上の依頼を一つ選び、必要なファイルを添えて送ります。例えば、2週間分の注文表からチャネル別の増減を求め、最も注文が減ったチャネルを挙げてもらいます。

ツールによってはインストールやアクセス許可が必要です。新しい会話でリポジトリを覚えていなければ、リンクをもう一度送ってください。

## 目次

- [タスク別の選び方](#タスク別の選び方)
- **開発** · [コーディングエージェント](#コーディングエージェント) · [パーソナルエージェント](#パーソナルエージェント) · [ソフトウェアのデリバリー](#ソフトウェアのデリバリー) · [エージェントフレームワーク](#エージェントフレームワーク)
- **連携** · [ブラウザとデバイス](#ブラウザとデバイス) · [検索と調査](#検索と調査) · [MCP とアプリ連携](#mcp-とアプリ連携) · [ワークフローの自動化](#ワークフローの自動化)
- **情報の活用** · [文書とデータ](#文書とデータ) · [検索とメモリ](#検索とメモリ)
- **実行** · [推論と実行](#推論と実行) · [評価とトレース](#評価とトレース) · [音声とメディア](#音声とメディア)
- **開発環境** · [ライブラリ、インフラ、デバイス (53)](STACK.ja.md)

## タスク別の選び方

| タスク | まず試すツール | 別の選択肢 |
| --- | --- | --- |
| 論文を読む | [MinerU](https://github.com/opendatalab/MinerU) — PDF 内の数式や表の抽出 | [arXiv MCP](https://github.com/blazickjp/arxiv-mcp-server) — LaTeX 原文のセクション別閲覧 |
| Web ページを閲覧する | [Jina Reader](https://github.com/Jina-ai/reader) — 単一ページの本文取得 | [Agent Browser](https://github.com/vercel-labs/agent-browser) — クリックやフォーム入力 |
| アプリと連携する | [Composio](https://github.com/ComposioHQ/composio) — 既存のコネクタの利用 | [FastMCP](https://github.com/PrefectHQ/fastmcp) — 自作の Python 関数の連携 |
| 文脈を保持する | [Mem0](https://github.com/mem0ai/mem0) — ユーザー設定の記憶 | [Graphiti](https://github.com/getzep/graphiti) — 時間とともに変化する関係の追跡 |
| 生成コードを実行する | [E2B](https://github.com/e2b-dev/E2B) — マネージドサンドボックス | [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) — サンドボックスの自前運用 |
| エージェントの実行エラーを調べる | [Langfuse](https://github.com/langfuse/langfuse) — 個別の実行トレース | [Promptfoo](https://github.com/promptfoo/promptfoo) — 繰り返し実行できる回帰テスト |

## コーディングエージェント

- **[Aider](https://github.com/Aider-AI/aider)** · `CLI` — 対象ファイルを指定してモデルとペアプログラミングを行い、変更を Git で追跡する。
- **[Antigravity CLI](https://github.com/google-antigravity/antigravity-cli)** · `CLI` — Google のコーディングエージェントをターミナルや SSH 経由で使う。
- **[Claude Code](https://github.com/anthropics/claude-code)** · `CLI` — コードの調査から関連ファイルの編集、プロジェクトの検証までを一つのセッションで行う。
- **[Cline](https://github.com/cline/cline)** · `IDE` — エージェントによるファイルの変更や実行コマンドをエディターでコードと見比べる。
- **[Codex CLI](https://github.com/openai/codex)** · `CLI` — ターミナルからリポジトリの変更を依頼し、差分を確認する。
- **[GitHub Copilot CLI](https://github.com/GitHub/copilot-cli)** · `CLI` — Copilot を使ってリポジトリを調べ、シェルコマンドを実行する。
- **[Kimi Code CLI](https://github.com/MoonshotAI/kimi-code)** · `CLI` — Kimi とコードを編集し、シェルの出力をもとに次の修正を決める。
- **[OpenCode](https://github.com/anomalyco/opencode)** · `CLI` — 好みのモデルプロバイダーを使い、計画モードと編集モードを切り替える。
- **[Pi](https://github.com/earendil-works/pi)** · `CLI` — ターミナルで動く軽量なコーディングエージェントを拡張機能でカスタマイズする。
- **[Qwen Code](https://github.com/QwenLM/qwen-code)** · `CLI` — ターミナルやエディターで Qwen を使ってコードを編集する。
- **[T3 Code](https://github.com/pingdotgg/t3code)** · `App` — 手元のマシンでコーディングセッションを開始し、別の端末から進行状況を確認する。
- **[Zed](https://github.com/zed-industries/zed)** · `IDE` — 共同編集に対応したエディターで外部エージェントと一緒に開発する。

[↑ 目次](#目次)

## パーソナルエージェント

- **[Agent Zero](https://github.com/agent0ai/agent-zero)** · `App` — Linux の作業環境でエージェントを動かし、必要に応じて人が操作を引き継ぐ。
- **[goose](https://github.com/aaif-goose/goose)** · `App` — ローカルのアシスタントに拡張機能を追加し、ファイル操作や調査、定型作業に使う。
- **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** · `CLI` — セッションをまたいでスキルや文脈を引き継ぎ、定期タスクをスケジュールする。
- **[LobeHub](https://github.com/lobehub/lobehub)** · `Web` — 共有ワークスペースでアシスタントやナレッジを一元管理する。
- **[Open WebUI](https://github.com/open-webui/open-webui)** · `Web` — チームがブラウザからモデルや文書コレクションを利用できる環境を整える。
- **[OpenClaw](https://github.com/openclaw/openclaw)** · `App` — 普段使っているメッセージアプリから個人用アシスタントに依頼する。

[↑ 目次](#目次)

## ソフトウェアのデリバリー

- **[Anthropic Skills](https://github.com/anthropics/skills)** · `Skills` — エージェントが繰り返す作業の手順と実例をスキルにまとめる。
- **[Beads](https://github.com/gastownhall/beads)** · `CLI` — 作業の依存関係や未完了の課題をグラフで管理し、次のコーディングセッションに引き継ぐ。
- **[Dagger](https://github.com/dagger/dagger)** · `SDK` — ローカルと CI で同じビルド・テストパイプラインを実行する。
- **[GitHub CLI](https://github.com/cli/cli)** · `CLI` — Issue、プルリクエスト、CI の結果を JSON で取得し、シェル上のエージェントに渡す。
- **[GitHub MCP Server](https://github.com/github/github-mcp-server)** · `MCP` — MCP クライアントから GitHub の Issue、プルリクエスト、リポジトリ内のファイルを扱う。
- **[mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)** · `Python` — シェルコマンドで課題に対処するシンプルなエージェントの処理ループを調べ、改良する。
- **[OpenHands](https://github.com/OpenHands/OpenHands)** · `App` — 独立した作業環境で動く開発エージェントに Issue の対応を任せる。
- **[Ruff](https://github.com/astral-sh/ruff)** · `CLI` — レビュー前に Python コードの変更箇所を静的解析・整形する。
- **[Superpowers](https://github.com/obra/superpowers)** · `Skills` — コーディングエージェントを仕様策定、計画、テスト、レビューの各段階で支援する。
- **[Symphony](https://github.com/openai/symphony)** · `Service` — 課題ごとに専用の作業環境を用意し、エージェントを個別に実行する。
- **[UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** · `Skills` — Web やモバイルの UI 設計に使うデザイン指針をコーディングアシスタントに提供する。

[↑ 目次](#目次)

## エージェントフレームワーク

- **[Agno](https://github.com/agno-agi/agno)** · `Python` — 知識を共有し、セッションの状態を保持するエージェントチームを構築する。
- **[AI SDK](https://github.com/vercel/ai)** · `TypeScript` — モデルの出力やツールとのやり取りを Web アプリに逐次配信する。
- **[Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python)** · `Python` — Claude Code がツールを繰り返し呼び出す仕組みを Python アプリに組み込む。
- **[CrewAI](https://github.com/crewAIInc/crewAI)** · `Python` — 役割の異なるエージェントに作業を割り振り、タスク間の連携を管理する。
- **[Deep Agents](https://github.com/langchain-ai/deepagents)** · `SDK` — 計画立案機能、ファイル操作ツール、サブエージェントを備えたエージェントを構築する。
- **[DSPy](https://github.com/stanfordnlp/dspy)** · `Python` — 入出力例と評価指標を使って、言語モデルを複数段階で呼び出すプログラムを最適化する。
- **[Google ADK](https://github.com/google/adk-python)** · `Python` — ツールの呼び出しやタスクの委任ができるエージェントを構築・評価する。
- **[LangChain](https://github.com/langchain-ai/langchain)** · `SDK` — 複数のプロバイダーのモデルとツールを組み合わせてエージェントの実行ループを構築する。
- **[LangGraph](https://github.com/langchain-ai/langgraph)** · `SDK` — 状態を保持したままワークフローを一時停止し、承認後にチェックポイントから再開する。
- **[Mastra](https://github.com/mastra-ai/mastra)** · `TypeScript` — TypeScript のサービスにエージェント、ワークフロー、メモリを組み込む。
- **[OpenAI Agents SDK](https://github.com/openai/openai-agents-python)** · `Python` — ツールの呼び出し、エージェント間の引き継ぎ、ガードレールを管理し、実行過程を追跡する。
- **[Pydantic AI](https://github.com/pydantic/pydantic-ai)** · `Python` — エージェントの出力を後続処理に渡す前に、Python の型付きモデルで検証する。
- **[smolagents](https://github.com/huggingface/smolagents)** · `Python` — 短いコード片で操作を表現するエージェントを試す。

[↑ 目次](#目次)

## ブラウザとデバイス

- **[Agent Browser](https://github.com/vercel-labs/agent-browser)** · `CLI` — ページのスナップショットと要素 ID を使い、シェルからブラウザを操作する。
- **[Agent Device](https://github.com/callstack/agent-device)** · `CLI` — モバイルアプリの画面を調べ、実機やシミュレーターで操作を再現する。
- **[Browser Use](https://github.com/browser-use/browser-use)** · `Python` — 自然言語で指示した作業を一連のブラウザ操作に変換する。
- **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)** · `MCP` — Chrome のデバッグ中にコンソール出力、通信内容、パフォーマンスを確認する。
- **[Ego Lite](https://github.com/citrolabs/ego-lite)** · `Browser` — ログイン済みのブラウザタブでエージェントと一緒に作業する。
- **[Playwright MCP](https://github.com/microsoft/playwright-mcp)** · `MCP` — ページのアクセシビリティツリーのスナップショットをもとに、MCP クライアントからブラウザを操作する。
- **[Stagehand](https://github.com/browserbase/stagehand)** · `SDK` — ブラウザ操作のスクリプトに自然言語の指示や型を指定したデータ抽出を組み込む。

[↑ 目次](#目次)

## 検索と調査

- **[arXiv MCP](https://github.com/blazickjp/arxiv-mcp-server)** · `MCP` — 論文を検索し、LaTeX ソースが公開されていれば指定した節を読む。
- **[Brave Search MCP](https://github.com/brave/brave-search-mcp-server)** · `MCP` — Brave の API アカウントで Web、ニュース、地域情報を検索する。
- **[Context7](https://github.com/upstash/context7)** · `MCP` — プロジェクトが依存するライブラリのドキュメントやコード例を調べる。
- **[Crawl4AI](https://github.com/unclecode/crawl4ai)** · `Python` — Python でクロールや情報抽出を制御し、独自の文書処理パイプラインに組み込む。
- **[Firecrawl](https://github.com/firecrawl/firecrawl)** · `API` — Web サイトをデータ取り込み用の Markdown や構造化レコードに変換する。
- **[Jina Reader](https://github.com/Jina-ai/reader)** · `API` — 公開 URL の内容をエージェントが読み取りやすいテキストに変換する。
- **[SearXNG](https://github.com/searxng/searxng)** · `Service` — 複数の検索エンジンの結果をまとめて返すメタ検索サービスを自前で運用する。
- **[Tavily MCP](https://github.com/Tavily-AI/tavily-mcp)** · `MCP` — Web 検索で候補を絞り、選んだページから情報を抽出する。
- **[Zotero MCP](https://github.com/54yyyu/zotero-mcp)** · `MCP` — 既存の Zotero ライブラリで論文を検索し、注釈を参照・編集する。

[↑ 目次](#目次)

## MCP とアプリ連携

- **[Composio](https://github.com/ComposioHQ/composio)** · `SDK` — 各ユーザーのエージェントを本人のアプリアカウントに接続する。
- **[FastMCP](https://github.com/PrefectHQ/fastmcp)** · `Python` — Python 関数をツールとして公開するほか、既存の MCP サーバー向けにクライアントを作成する。
- **[Google Workspace MCP](https://github.com/taylorwilsdon/google_workspace_mcp)** · `MCP` — Gmail の検索、カレンダーの確認、Google ドライブ内のファイルの閲覧を行う。
- **[Himalaya](https://github.com/pimalaya/himalaya)** · `CLI` — ターミナルでメールを絞り込み、結果を JSON でエージェントに渡す。
- **[iMCP](https://github.com/mattt/iMCP)** · `macOS` — Mac 上の対応アシスタントから、選択した Apple 製アプリを利用できるようにする。
- **[Lark CLI](https://github.com/larksuite/cli)** · `CLI` — スクリプトから Feishu や Lark のドキュメント、メッセージ、カレンダーを操作する。
- **[MCP Inspector](https://github.com/modelcontextprotocol/inspector)** · `Web` — MCP サーバーの開発中にツールの一覧やリクエスト、レスポンスを確認する。
- **[MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox)** · `MCP` — あらかじめ定義したデータベースクエリをエージェント用のツールとして公開する。
- **[mcporter](https://github.com/openclaw/mcporter)** · `CLI` — シェルから MCP ツールを呼び出すほか、スクリプト用の型付きクライアントを生成する。
- **[Microsoft 365 MCP](https://github.com/Softeria/ms-365-mcp-server)** · `MCP` — クライアントを Outlook などの Microsoft Graph 対応サービスに接続する。
- **[Obsidian MCP](https://github.com/MarkusPfundstein/mcp-obsidian)** · `MCP` — Obsidian の Local REST API プラグインを介して保管庫内のノートを検索・更新する。

[↑ 目次](#目次)

## ワークフローの自動化

- **[Activepieces](https://github.com/activepieces/activepieces)** · `Web` — アプリのトリガーとアクションを画面上でつなぎ、ワークフローを組み立てる。
- **[Dify](https://github.com/langgenius/dify)** · `Web` — ナレッジベースを参照するアシスタントを作り、ワークフローを API として公開する。
- **[n8n](https://github.com/n8n-io/n8n)** · `Web` — トリガー、アプリの操作、エージェントの処理を画面上でつなぎ、ワークフローを作る。
- **[ntfy](https://github.com/binwiederhier/ntfy)** · `HTTP` — ジョブの完了や失敗を登録済みの端末に通知する。
- **[Prefect](https://github.com/PrefectHQ/prefect)** · `Python` — Python のデータ処理をスケジュールし、失敗や再試行の履歴を確認する。
- **[Temporal](https://github.com/temporalio/temporal)** · `SDK` — ワーカーの再起動や長時間の待機を経ても、保存した状態からワークフローを再開する。
- **[Windmill](https://github.com/Windmill-Labs/windmill)** · `Web` — スクリプトを定期実行ジョブや入力フォーム付きの社内ツールに変換する。

[↑ 目次](#目次)

## 文書とデータ

- **[Docling](https://github.com/docling-project/docling)** · `Python` — 文書のレイアウトを保ちながら、検索用にテキストを分割する。
- **[DuckDB](https://github.com/duckdb/duckdb)** · `SQL` — データベースサーバーを立てずに、手元の CSV や Parquet ファイルを SQL で検索・集計する。
- **[MarkItDown](https://github.com/microsoft/markitdown)** · `Python` — Office ファイルや PDF を Markdown に変換する。
- **[MinerU](https://github.com/opendatalab/MinerU)** · `CLI` — 複雑なレイアウトの論文から数式、図、表を抽出する。
- **[Pandoc](https://github.com/jgm/pandoc)** · `CLI` — エージェントが作成した Markdown 原稿を Word や HTML などの形式に変換する。
- **[Unstructured](https://github.com/Unstructured-IO/unstructured)** · `Python` — さまざまな形式の文書を要素ごとに分割し、インデックス作成に備える。

[↑ 目次](#目次)

## 検索とメモリ

- **[Chroma](https://github.com/chroma-core/chroma)** · `SDK` — アプリのコードから埋め込みベクトルのコレクションを作成・検索する。
- **[Graphiti](https://github.com/getzep/graphiti)** · `Python` — 事実や関係性が時間の経過とともにどう変わったかを追跡する。
- **[Haystack](https://github.com/deepset-ai/haystack)** · `Python` — 検索とランキングを別々のコンポーネントとして組み合わせ、検索パイプラインを構築する。
- **[Letta](https://github.com/letta-ai/letta)** · `SDK` — エージェントの状態と編集可能なメモリブロックを会話間で保持する。
- **[LightRAG](https://github.com/HKUDS/LightRAG)** · `Python` — エンティティ間の関係とテキスト照合を組み合わせた検索を試す。
- **[LlamaIndex](https://github.com/run-llama/llama_index)** · `SDK` — 文書の取り込み、インデックス作成、検索をエージェントに組み込む。
- **[Mem0](https://github.com/mem0ai/mem0)** · `SDK` — セッションをまたいでユーザーの好みを記憶し、必要に応じて呼び出す。
- **[Qdrant](https://github.com/qdrant/qdrant)** · `Service` — テナントや日付などのメタデータで絞り込めるベクトル検索を提供する。
- **[RAGFlow](https://github.com/infiniflow/ragflow)** · `Web` — 文書を取り込み、検索結果に基づく回答の出典を確認する。

[↑ 目次](#目次)

## 推論と実行

- **[E2B](https://github.com/e2b-dev/E2B)** · `SDK` — コード実行セッションごとにクラウド上のサンドボックスを用意する。
- **[LiteLLM](https://github.com/BerriAI/litellm)** · `Gateway` — 複数のアプリからのモデル呼び出しを共通のゲートウェイに集約する。
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** · `CLI` — 量子化方式や処理のオフロード先を調整し、GGUF モデルを実行する。
- **[Ollama](https://github.com/ollama/ollama)** · `CLI` — デスクトップアシスタントや試作アプリから使えるモデルのエンドポイントをローカルで起動する。
- **[OpenSandbox](https://github.com/opensandbox-group/OpenSandbox)** · `SDK` — チームで運用するインフラ上でコード実行用のサンドボックスを管理する。
- **[SGLang](https://github.com/sgl-project/sglang)** · `Service` — 長いプロンプトの先頭部分を再利用する用途向けに、モデルの推論サーバーを構築する。
- **[tmux](https://github.com/tmux/tmux)** · `CLI` — リモート接続が切れた後も、実行中のターミナルセッションに再接続する。
- **[vLLM](https://github.com/vllm-project/vllm)** · `Service` — 同時に届いた生成リクエストをモデルの推論サーバーでまとめて処理する。

[↑ 目次](#目次)

## 評価とトレース

- **[DeepEval](https://github.com/confident-ai/deepeval)** · `Python` — モデルの出力に対するアサーションを記述し、Python のテストと一緒に実行する。
- **[Langfuse](https://github.com/langfuse/langfuse)** · `Web` — 失敗した実行をたどり、モデル呼び出しやツール操作ごとの遅延とコストを調べる。
- **[Phoenix](https://github.com/arize-ai/phoenix)** · `Web` — OpenTelemetry のトレースを調べ、パイプラインをスパン単位で評価する。
- **[Promptfoo](https://github.com/promptfoo/promptfoo)** · `CLI` — プロンプトやモデルを切り替えて回帰テストを実行する。
- **[Ragas](https://github.com/vibrantlabsai/ragas)** · `Python` — 検索の精度と、回答が与えられた文脈をどの程度活用しているかを評価する。

[↑ 目次](#目次)

## 音声とメディア

- **[ComfyUI](https://github.com/Comfy-Org/ComfyUI)** · `Web` — ノードを組み合わせて、繰り返し使える画像生成・編集ワークフローを作る。
- **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** · `Python` — 演算精度を指定し、CTranslate2 で Whisper モデルを実行する。
- **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** · `CLI` — 録音・録画を切り出し、後続のツールが扱える形式に変換する。
- **[LiveKit Agents](https://github.com/LiveKit/agents)** · `SDK` — メディアルームの参加者と音声エージェントがリアルタイムで会話できるようにする。
- **[Pipecat](https://github.com/pipecat-ai/pipecat)** · `Python` — 音声認識、モデル処理、音声再生をつないでストリーミング処理を構築する。
- **[Remotion](https://github.com/remotion-dev/remotion)** · `React` — データと React コンポーネントを使い、パラメーターを変えて動画を生成する。
- **[Whisper](https://github.com/openai/whisper)** · `Python` — 録音を文字起こしして調査用エージェントに渡す。

[↑ 目次](#目次)

---

[エージェント向け](../../agent.json) · [JSON カタログ](https://polyworldmodel.github.io/AwesomeAgentTools/catalog.ja.json) · [コントリビュート](CONTRIBUTING.ja.md)
