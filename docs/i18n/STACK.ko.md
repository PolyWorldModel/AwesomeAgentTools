[English](../../STACK.md) · [简体中文](STACK.zh-CN.md) · [日本語](STACK.ja.md) · **한국어**

# 개발 환경과 보조 도구

[Awesome Agent Tools로 돌아가기](README.ko.md)

에이전트 개발과 실행에 필요한 라이브러리, 인프라, 기기입니다.

## 목차

- [빌드와 테스트](#빌드와-테스트) (9)
- [애플리케이션 프레임워크](#애플리케이션-프레임워크) (19)
- [저장소와 큐](#저장소와-큐) (10)
- [호스팅과 네트워크](#호스팅과-네트워크) (6)
- [데스크톱 유틸리티](#데스크톱-유틸리티) (4)
- [하드웨어](#하드웨어) (5)

## 빌드와 테스트

- **[Oxc](https://oxc.rs/)** — oxlint와 oxfmt로 JavaScript 및 TypeScript 코드를 검사하고 포맷을 정리합니다.
- **[Playwright](https://playwright.dev/docs/intro)** — 여러 브라우저에서 동작을 자동화하고 웹 앱을 처음부터 끝까지 테스트합니다.
- **[pnpm](https://pnpm.io/)** — 공유 의존성 저장소를 이용해 JavaScript 패키지를 관리합니다.
- **[Rolldown](https://rolldown.rs/)** — JavaScript와 TypeScript 앱을 번들로 묶습니다.
- **[rust-embed](https://docs.rs/rust-embed/latest/rust_embed/)** — 정적 파일을 Rust 실행 파일에 포함합니다.
- **[tsrs](https://github.com/oxc-project/tsrs)** — Rust로 이식한 TypeScript 7 타입 검사기로 코드의 타입 오류를 찾습니다.
- **[uv](https://docs.astral.sh/uv/guides/scripts/)** — Python 환경을 관리하고 의존성이 명시된 스크립트를 실행합니다.
- **[Vite+](https://github.com/voidzero-dev/vite-plus)** — 하나의 도구 모음으로 웹 프로젝트를 빌드하고 테스트하며 코드를 검사합니다.
- **[Vitest](https://vitest.dev/)** — JavaScript와 TypeScript 단위 테스트를 실행합니다.

[↑ 목차](#목차)

## 애플리케이션 프레임워크

- **[Axum](https://github.com/tokio-rs/axum)** — Rust로 비동기 HTTP 서비스를 개발합니다.
- **[Base UI](https://base-ui.com/)** — 스타일이 지정되지 않은 컴포넌트로 접근성을 갖춘 React 인터페이스를 만듭니다.
- **[Better Auth](https://www.better-auth.com/)** — TypeScript 앱에 로그인과 세션 관리 기능을 추가합니다.
- **[Gin](https://gin-gonic.com/)** — Go로 HTTP API를 개발합니다.
- **[Hono](https://hono.dev/)** — JavaScript 런타임과 엣지 서비스용 경량 HTTP API를 개발합니다.
- **[Jetpack Compose](https://developer.android.com/compose)** — Kotlin으로 안드로이드 네이티브 인터페이스를 만듭니다.
- **[Longbridge NSH](https://nsh.dev/)** — Rust 셸과 TSX 사용자 인터페이스로 네이티브 앱을 만듭니다.
- **[Motion](https://motion.dev/)** — 웹 인터페이스의 화면 전환과 제스처에 애니메이션을 적용합니다.
- **[React 19](https://react.dev/)** — 재사용 가능한 컴포넌트로 대화형 웹 인터페이스를 만듭니다.
- **[SwiftUI](https://developer.apple.com/swiftui/)** — Apple 플랫폼용 네이티브 인터페이스를 만듭니다.
- **[Tailwind CSS v4](https://tailwindcss.com/)** — 유틸리티 클래스로 웹 인터페이스의 스타일을 지정합니다.
- **[TanStack Query](https://tanstack.com/query)** — 웹 앱에서 서버 데이터를 가져와 캐시하고 동기화합니다.
- **[TanStack Router](https://tanstack.com/router)** — 웹 앱에서 타입 안전성을 보장하는 경로를 정의합니다.
- **[TanStack Start](https://tanstack.com/start)** — TanStack Router로 풀스택 웹 앱을 개발합니다.
- **[Tokio](https://tokio.rs/)** — Rust에서 비동기 작업과 네트워크 연산을 스케줄링합니다.
- **[Tone UI](https://github.com/realchendahuang/tonenote)** — 앱 인터페이스와 코딩 에이전트가 같은 디자인 토큰을 사용하도록 합니다.
- **[utoipa](https://github.com/juhaku/utoipa)** — Rust 앱 코드에서 OpenAPI 문서를 생성합니다.
- **[Wails v3](https://v3.wails.io/)** — Go와 웹 인터페이스로 데스크톱 앱을 만듭니다.
- **[Zod](https://zod.dev/)** — TypeScript 스키마로 입력 데이터를 검증합니다.

[↑ 목차](#목차)

## 저장소와 큐

- **[Drizzle](https://orm.drizzle.team/)** — TypeScript로 타입을 정의한 스키마를 사용해 관계형 데이터베이스를 조회합니다.
- **[object_store](https://github.com/apache/arrow-rs-object-store)** — 공통 Rust API로 로컬 파일과 클라우드 객체 스토리지에 접근합니다.
- **[pgmq](https://github.com/pgmq/pgmq)** — PostgreSQL에서 직접 백그라운드 작업을 큐에 넣습니다.
- **[Pigsty](https://github.com/pgsty/pigsty)** — PostgreSQL 인스턴스를 배포하고 모니터링하며 관리합니다.
- **[PostgreSQL 17](https://www.postgresql.org/)** — 구조화된 앱 데이터를 저장하고 SQL로 조회합니다.
- **[Redis](https://redis.io/)** — 메모리에 응답을 캐시하고 작업 큐를 관리합니다.
- **[RustFS](https://github.com/rustfs/rustfs)** — 자체 인프라에서 S3 호환 객체 스토리지를 운영합니다.
- **[SQLite](https://sqlite.org/)** — 앱 데이터를 로컬 데이터베이스 파일 하나에 저장합니다.
- **[SQLx](https://github.com/transact-rs/sqlx)** — Rust에서 비동기 SQL 쿼리를 실행합니다.
- **[Valkey](https://valkey.io/)** — 메모리에서 공유 캐시와 작업 큐를 관리합니다.

[↑ 목차](#목차)

## 호스팅과 네트워크

- **[Caddy](https://caddyserver.com/)** — HTTPS를 자동으로 적용해 웹사이트를 호스팅하고 요청을 프록시로 전달합니다.
- **[Cloudflare](https://developers.cloudflare.com/)** — Workers, D1, KV, R2, Queues로 에이전트 API와 백그라운드 작업을 배포합니다.
- **[Docker Compose](https://docs.docker.com/compose/)** — 여러 컨테이너로 구성된 앱의 서비스를 정의하고 실행합니다.
- **[OrbStack](https://docs.orbstack.dev/)** — macOS에서 컨테이너와 리눅스 가상 머신을 실행합니다.
- **[Tailscale](https://tailscale.com/docs/)** — 서로 다른 네트워크의 기기를 연결해 로컬 서비스에 원격으로 접근합니다.
- **[Wasmtime](https://docs.wasmtime.dev/security.html)** — 호스트 환경을 명시적으로 설정해 WebAssembly 플러그인을 실행합니다.

[↑ 목차](#목차)

## 데스크톱 유틸리티

- **[Mos](https://mos.caldis.me/)** — macOS에서 마우스 휠 스크롤을 부드럽게 만듭니다.
- **[Stats](https://github.com/exelban/stats)** — macOS 메뉴 막대에서 시스템 자원 사용량을 확인합니다.
- **[UU Remote](https://apps.apple.com/cn/app/uu%E8%BF%9C%E7%A8%8B-%E6%B5%81%E7%95%85%E5%8F%AF%E9%9D%A0-%E5%B0%B1%E6%98%AF%E5%A5%BD%E7%94%A8/id1642306791)** — 다른 기기에서 원격 데스크톱에 접속합니다.
- **[WeChat Input](https://apps.apple.com/cn/app/%E5%BE%AE%E4%BF%A1%E8%BE%93%E5%85%A5%E6%B3%95/id1618175312)** — 음성으로 작업 지시를 입력합니다.

[↑ 목차](#목차)

## 하드웨어

- **[CUKTECH 25 Power Bank SE](https://cuktech.com.cn/products/lpb252n.html)** — 콘센트가 없는 곳에서 노트북이나 태블릿을 충전합니다.
- **[Logitech MX Anywhere 3S](https://www.logitech.com/en-us/products/mice/mx-anywhere-3s.html)** — 소형 무선 마우스로 노트북이나 데스크톱을 조작합니다.
- **[Mac mini](https://www.apple.com/mac-mini/specs/)** — 소형 Mac을 로컬 호스트로 상시 가동합니다.
- **[MacBook](https://www.apple.com/mac/)** — 이동 중에도 macOS 개발 환경을 사용합니다.
- **[OPPO Pad Mini](https://store.oppo.com/cn/app/product/index?skuId=39996)** — 소형 태블릿에서 문서를 검토하고 대시보드를 확인합니다.

[↑ 목차](#목차)
