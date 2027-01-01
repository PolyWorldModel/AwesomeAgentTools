[English](../../STACK.md) · **简体中文** · [日本語](STACK.ja.md) · [한국어](STACK.ko.md)

# 配套工具

[返回 Awesome Agent Tools](README.zh-CN.md)

用于开发和运行智能体的程序库、基础设施和设备。

## 目录

- [构建与测试](#构建与测试) (9)
- [应用框架](#应用框架) (19)
- [存储与队列](#存储与队列) (10)
- [托管与网络](#托管与网络) (6)
- [桌面实用工具](#桌面实用工具) (4)
- [硬件](#硬件) (5)

## 构建与测试

- **[Oxc](https://oxc.rs/)** — 用 oxlint 和 oxfmt 检查并格式化 JavaScript 和 TypeScript 代码。
- **[Playwright](https://playwright.dev/docs/intro)** — 自动执行跨浏览器操作，对网页应用进行端到端测试。
- **[pnpm](https://pnpm.io/)** — 通过共享依赖存储管理 JavaScript 软件包。
- **[Rolldown](https://rolldown.rs/)** — 打包 JavaScript 和 TypeScript 应用。
- **[rust-embed](https://docs.rs/rust-embed/latest/rust_embed/)** — 将静态文件嵌入 Rust 可执行文件。
- **[tsrs](https://github.com/oxc-project/tsrs)** — 用 Rust 移植版的 TypeScript 7 类型检查器检查代码。
- **[uv](https://docs.astral.sh/uv/guides/scripts/)** — 管理 Python 环境并运行已声明依赖的脚本。
- **[Vite+](https://github.com/voidzero-dev/vite-plus)** — 用同一套工具构建、测试和检查网页项目。
- **[Vitest](https://vitest.dev/)** — 运行 JavaScript 和 TypeScript 单元测试。

[↑ 目录](#目录)

## 应用框架

- **[Axum](https://github.com/tokio-rs/axum)** — 用 Rust 构建异步 HTTP 服务。
- **[Base UI](https://base-ui.com/)** — 用不预设样式的组件构建支持无障碍访问的 React 界面。
- **[Better Auth](https://www.better-auth.com/)** — 为 TypeScript 应用添加登录和会话管理功能。
- **[Gin](https://gin-gonic.com/)** — 用 Go 构建 HTTP API。
- **[Hono](https://hono.dev/)** — 为 JavaScript 运行环境和边缘服务构建轻量级 HTTP API。
- **[Jetpack Compose](https://developer.android.com/compose)** — 用 Kotlin 构建原生 Android 界面。
- **[Longbridge NSH](https://nsh.dev/)** — 用 Rust 构建原生应用外壳，用 TSX 编写用户界面。
- **[Motion](https://motion.dev/)** — 为网页界面添加过渡动画和手势动效。
- **[React 19](https://react.dev/)** — 用可复用组件构建交互式网页界面。
- **[SwiftUI](https://developer.apple.com/swiftui/)** — 为 Apple 平台构建原生界面。
- **[Tailwind CSS v4](https://tailwindcss.com/)** — 用工具类设置网页界面样式。
- **[TanStack Query](https://tanstack.com/query)** — 在网页应用中获取、缓存并同步服务端数据。
- **[TanStack Router](https://tanstack.com/router)** — 为网页应用定义类型安全的路由。
- **[TanStack Start](https://tanstack.com/start)** — 基于 TanStack Router 构建全栈网页应用。
- **[Tokio](https://tokio.rs/)** — 在 Rust 中调度异步任务和网络操作。
- **[Tone UI](https://github.com/realchendahuang/tonenote)** — 让应用界面和编程智能体共用设计变量（Design Tokens）。
- **[utoipa](https://github.com/juhaku/utoipa)** — 从 Rust 应用代码生成 OpenAPI 文档。
- **[Wails v3](https://v3.wails.io/)** — 结合 Go 和网页界面开发桌面应用。
- **[Zod](https://zod.dev/)** — 根据 TypeScript 定义的数据结构校验输入数据。

[↑ 目录](#目录)

## 存储与队列

- **[Drizzle](https://orm.drizzle.team/)** — 用 TypeScript 定义带类型的表结构并查询关系数据库。
- **[object_store](https://github.com/apache/arrow-rs-object-store)** — 通过统一的 Rust API 访问本地文件和云端对象存储。
- **[pgmq](https://github.com/pgmq/pgmq)** — 直接在 PostgreSQL 中将后台任务加入队列。
- **[Pigsty](https://github.com/pgsty/pigsty)** — 部署、监控和管理 PostgreSQL 实例。
- **[PostgreSQL 17](https://www.postgresql.org/)** — 存储应用的结构化数据，并用 SQL 查询。
- **[Redis](https://redis.io/)** — 在内存中缓存响应并管理任务队列。
- **[RustFS](https://github.com/rustfs/rustfs)** — 在自有基础设施上部署兼容 S3 的对象存储服务。
- **[SQLite](https://sqlite.org/)** — 将应用数据保存在本地的单个数据库文件中。
- **[SQLx](https://github.com/transact-rs/sqlx)** — 在 Rust 中异步执行 SQL 查询。
- **[Valkey](https://valkey.io/)** — 在内存中维护共享缓存和任务队列。

[↑ 目录](#目录)

## 托管与网络

- **[Caddy](https://caddyserver.com/)** — 托管网站、代理请求并自动启用 HTTPS。
- **[Cloudflare](https://developers.cloudflare.com/)** — 用 Workers、D1、KV、R2 和 Queues 部署智能体 API 和后台任务。
- **[Docker Compose](https://docs.docker.com/compose/)** — 定义并运行多容器应用中的各项服务。
- **[OrbStack](https://docs.orbstack.dev/)** — 在 macOS 上运行容器和 Linux 虚拟机。
- **[Tailscale](https://tailscale.com/docs/)** — 跨网络连接设备，远程访问本地服务。
- **[Wasmtime](https://docs.wasmtime.dev/security.html)** — 在明确配置的宿主环境中运行 WebAssembly 插件。

[↑ 目录](#目录)

## 桌面实用工具

- **[Mos](https://mos.caldis.me/)** — 让 macOS 上的鼠标滚轮滚动更平滑。
- **[Stats](https://github.com/exelban/stats)** — 在 macOS 菜单栏中监控系统资源使用情况。
- **[UU Remote](https://apps.apple.com/cn/app/uu%E8%BF%9C%E7%A8%8B-%E6%B5%81%E7%95%85%E5%8F%AF%E9%9D%A0-%E5%B0%B1%E6%98%AF%E5%A5%BD%E7%94%A8/id1642306791)** — 从另一台设备访问远程桌面。
- **[WeChat Input](https://apps.apple.com/cn/app/%E5%BE%AE%E4%BF%A1%E8%BE%93%E5%85%A5%E6%B3%95/id1618175312)** — 将口述指令转换成文字。

[↑ 目录](#目录)

## 硬件

- **[CUKTECH 25 Power Bank SE](https://cuktech.com.cn/products/lpb252n.html)** — 在没有插座的地方为笔记本电脑或平板电脑供电。
- **[Logitech MX Anywhere 3S](https://www.logitech.com/en-us/products/mice/mx-anywhere-3s.html)** — 用小巧的无线鼠标操作笔记本或台式电脑。
- **[Mac mini](https://www.apple.com/mac-mini/specs/)** — 将小型 Mac 用作常在线的本地主机。
- **[MacBook](https://www.apple.com/mac/)** — 随身携带 macOS 开发环境，外出时也能编程。
- **[OPPO Pad Mini](https://store.oppo.com/cn/app/product/index?skuId=39996)** — 用小型平板电脑审阅文档、查看监控面板。

[↑ 目录](#目录)
