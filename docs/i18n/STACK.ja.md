[English](../../STACK.md) · [简体中文](STACK.zh-CN.md) · **日本語** · [한국어](STACK.ko.md)

# 開発環境と周辺ツール

[Awesome Agent Tools に戻る](README.ja.md)

エージェントの開発と実行に使うライブラリ、インフラ、デバイス。

## 目次

- [ビルドとテスト](#ビルドとテスト) (9)
- [アプリケーションフレームワーク](#アプリケーションフレームワーク) (19)
- [ストレージとキュー](#ストレージとキュー) (10)
- [ホスティングとネットワーク](#ホスティングとネットワーク) (6)
- [デスクトップユーティリティ](#デスクトップユーティリティ) (4)
- [ハードウェア](#ハードウェア) (5)

## ビルドとテスト

- **[Oxc](https://oxc.rs/)** — oxlint と oxfmt で JavaScript と TypeScript のコードを静的解析・整形する。
- **[Playwright](https://playwright.dev/docs/intro)** — 複数のブラウザで操作を自動化し、Web アプリの E2E テストを実行する。
- **[pnpm](https://pnpm.io/)** — 依存パッケージの保存領域を共有し、JavaScript パッケージを管理する。
- **[Rolldown](https://rolldown.rs/)** — JavaScript や TypeScript のアプリをバンドルする。
- **[rust-embed](https://docs.rs/rust-embed/latest/rust_embed/)** — 静的ファイルを Rust の実行ファイルに埋め込む。
- **[tsrs](https://github.com/oxc-project/tsrs)** — Rust に移植された TypeScript 7 の型チェッカーでコードを検査する。
- **[uv](https://docs.astral.sh/uv/guides/scripts/)** — Python 環境を管理し、依存関係を記述したスクリプトを実行する。
- **[Vite+](https://github.com/voidzero-dev/vite-plus)** — 一つのツールチェーンで Web プロジェクトのビルド、テスト、検証を行う。
- **[Vitest](https://vitest.dev/)** — JavaScript と TypeScript のユニットテストを実行する。

[↑ 目次](#目次)

## アプリケーションフレームワーク

- **[Axum](https://github.com/tokio-rs/axum)** — Rust で非同期 HTTP サービスを構築する。
- **[Base UI](https://base-ui.com/)** — スタイル未設定のコンポーネントで、アクセシビリティに配慮した React の UI を構築する。
- **[Better Auth](https://www.better-auth.com/)** — TypeScript アプリにログイン機能とセッション管理を追加する。
- **[Gin](https://gin-gonic.com/)** — Go で HTTP API を構築する。
- **[Hono](https://hono.dev/)** — JavaScript ランタイムやエッジ環境向けに軽量な HTTP API を構築する。
- **[Jetpack Compose](https://developer.android.com/compose)** — Kotlin で Android のネイティブ UI を構築する。
- **[Longbridge NSH](https://nsh.dev/)** — Rust のネイティブシェルと TSX の UI を組み合わせてアプリを構築する。
- **[Motion](https://motion.dev/)** — Web の画面遷移やジェスチャーにアニメーションを加える。
- **[React 19](https://react.dev/)** — 再利用可能なコンポーネントを組み合わせて対話型の Web UI を構築する。
- **[SwiftUI](https://developer.apple.com/swiftui/)** — Apple プラットフォーム向けのネイティブ UI を構築する。
- **[Tailwind CSS v4](https://tailwindcss.com/)** — ユーティリティクラスで Web UI のスタイルを指定する。
- **[TanStack Query](https://tanstack.com/query)** — Web アプリでサーバーのデータを取得・キャッシュし、同期する。
- **[TanStack Router](https://tanstack.com/router)** — Web アプリのルートを型安全に定義する。
- **[TanStack Start](https://tanstack.com/start)** — TanStack Router を使ってフルスタックの Web アプリを構築する。
- **[Tokio](https://tokio.rs/)** — Rust で非同期タスクやネットワーク処理の実行を管理する。
- **[Tone UI](https://github.com/realchendahuang/tonenote)** — アプリの UI とコーディングエージェントでデザイントークンを共有する。
- **[utoipa](https://github.com/juhaku/utoipa)** — Rust アプリのコードから OpenAPI ドキュメントを生成する。
- **[Wails v3](https://v3.wails.io/)** — Go と Web UI を組み合わせてデスクトップアプリを構築する。
- **[Zod](https://zod.dev/)** — 入力データを TypeScript のスキーマに照らして検証する。

[↑ 目次](#目次)

## ストレージとキュー

- **[Drizzle](https://orm.drizzle.team/)** — TypeScript の型付きスキーマを使ってリレーショナルデータベースにクエリを発行する。
- **[object_store](https://github.com/apache/arrow-rs-object-store)** — 共通の Rust API でローカルファイルとクラウドのオブジェクトストレージにアクセスする。
- **[pgmq](https://github.com/pgmq/pgmq)** — PostgreSQL のキューにバックグラウンドジョブを直接登録する。
- **[Pigsty](https://github.com/pgsty/pigsty)** — PostgreSQL の導入、監視、運用管理を行う。
- **[PostgreSQL 17](https://www.postgresql.org/)** — アプリの構造化データを保存し、SQL で検索・集計する。
- **[Redis](https://redis.io/)** — メモリ上でレスポンスをキャッシュし、ジョブをキューに入れる。
- **[RustFS](https://github.com/rustfs/rustfs)** — 自前のインフラで S3 互換のオブジェクトストレージを運用する。
- **[SQLite](https://sqlite.org/)** — アプリのデータをローカルの単一データベースファイルに保存する。
- **[SQLx](https://github.com/transact-rs/sqlx)** — Rust から SQL クエリを非同期で実行する。
- **[Valkey](https://valkey.io/)** — 共有キャッシュやジョブキューをメモリ上で管理する。

[↑ 目次](#目次)

## ホスティングとネットワーク

- **[Caddy](https://caddyserver.com/)** — HTTPS の設定を自動化し、サイトを配信したりリクエストを転送したりする。
- **[Cloudflare](https://developers.cloudflare.com/)** — Workers、D1、KV、R2、Queues を使ってエージェント用 API やバックグラウンドジョブをデプロイする。
- **[Docker Compose](https://docs.docker.com/compose/)** — 複数のコンテナで構成されるアプリのサービスを定義し、まとめて起動する。
- **[OrbStack](https://docs.orbstack.dev/)** — macOS 上でコンテナや Linux 仮想マシンを動かす。
- **[Tailscale](https://tailscale.com/docs/)** — 異なるネットワーク上の端末を接続し、ローカルサービスにリモートアクセスする。
- **[Wasmtime](https://docs.wasmtime.dev/security.html)** — ホスト環境を明示的に設定し、WebAssembly プラグインを実行する。

[↑ 目次](#目次)

## デスクトップユーティリティ

- **[Mos](https://mos.caldis.me/)** — macOS でマウスホイールによるスクロールを滑らかにする。
- **[Stats](https://github.com/exelban/stats)** — macOS のメニューバーでシステムリソースの使用状況を確認する。
- **[UU Remote](https://apps.apple.com/cn/app/uu%E8%BF%9C%E7%A8%8B-%E6%B5%81%E7%95%85%E5%8F%AF%E9%9D%A0-%E5%B0%B1%E6%98%AF%E5%A5%BD%E7%94%A8/id1642306791)** — 別の端末からリモートデスクトップに接続する。
- **[WeChat Input](https://apps.apple.com/cn/app/%E5%BE%AE%E4%BF%A1%E8%BE%93%E5%85%A5%E6%B3%95/id1618175312)** — 音声入力で指示を伝える。

[↑ 目次](#目次)

## ハードウェア

- **[CUKTECH 25 Power Bank SE](https://cuktech.com.cn/products/lpb252n.html)** — 外出先でノート PC やタブレットに給電する。
- **[Logitech MX Anywhere 3S](https://www.logitech.com/en-us/products/mice/mx-anywhere-3s.html)** — 小型のワイヤレスマウスでノート PC やデスクトップ PC を操作する。
- **[Mac mini](https://www.apple.com/mac-mini/specs/)** — 小型の Mac を常時稼働させ、ローカルサーバーとして使う。
- **[MacBook](https://www.apple.com/mac/)** — 持ち運べる macOS の開発環境を整える。
- **[OPPO Pad Mini](https://store.oppo.com/cn/app/product/index?skuId=39996)** — 小型タブレットで文書やダッシュボードを確認する。

[↑ 目次](#目次)
