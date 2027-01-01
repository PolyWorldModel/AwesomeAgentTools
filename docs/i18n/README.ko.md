[![Awesome Agent Tools — 2026년판](../../site/cover.svg)](https://polyworldmodel.github.io/AwesomeAgentTools/index.ko.html)

[English](../../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Discord](https://discord.gg/3MFVmUaV7B)

원하는 결과를 알려 주면 에이전트가 **13개 분야의 도구 111개** 중에서 적합한 도구를 고릅니다.

**도구 검색**　[https://polyworldmodel.github.io/AwesomeAgentTools/index.ko.html](https://polyworldmodel.github.io/AwesomeAgentTools/index.ko.html#index)

## 바로 해 볼 수 있는 네 가지 작업

| 작업과 도구 찾기 | 결과 예시 |
| --- | --- |
| [출장 일정 정리](https://polyworldmodel.github.io/AwesomeAgentTools/index.ko.html?task=trip#index) · 항공권과 호텔 예약 메일로 일정표를 만든다. | 09:30 상하이발 선전행 항공편, 15:00 호텔 체크인. |
| [짧은 영상 편집](https://polyworldmodel.github.io/AwesomeAgentTools/index.ko.html?task=video#index) · 인터뷰에서 30초 분량을 골라 중국어 자막을 넣는다. | 질문과 답변이 온전히 담긴 중국어 자막 영상 30초. |
| [주문 분석](https://polyworldmodel.github.io/AwesomeAgentTools/index.ko.html?task=orders#index) · 여러 매장의 주문을 합쳐 채널별로 지난주와 비교한다. | 이번 주 주문은 100건 줄었고, 이 중 90건은 라이브 판매에서 감소했다. |
| [웹사이트 오류 진단](https://polyworldmodel.github.io/AwesomeAgentTools/index.ko.html?task=web#index) · 제출 버튼을 눌러도 반응이 없는 이유를 찾는다. | 클릭은 감지됐지만 서버가 HTTP 500을 반환했다. |

## 사용 방법

아래 메시지와 저장소 링크를 Codex 또는 Claude Code에 보내세요.

> 이 저장소를 익혀 둬. 앞으로 작업을 맡기면 먼저 지금 쓸 수 있는 도구를 활용해 줘. 더 필요한 도구가 있으면 여기서 찾아서 작업을 이어 가 줘.
>
> [https://github.com/PolyWorldModel/AwesomeAgentTools](https://github.com/PolyWorldModel/AwesomeAgentTools)

위 작업 중 하나를 골라 필요한 파일과 함께 보내세요. 예를 들어 2주간의 주문 내역을 첨부하고 채널별 증감과 주문이 가장 많이 줄어든 채널을 물어보세요.

도구에 따라 설치나 접근 권한이 필요할 수 있습니다. 새 대화에서 에이전트가 이 저장소를 기억하지 못하면 링크를 다시 보내세요.

## 목차

- [작업별 도구 선택](#작업별-도구-선택)
- **개발** · [코딩 에이전트](#코딩-에이전트) · [개인 에이전트](#개인-에이전트) · [소프트웨어 배포](#소프트웨어-배포) · [에이전트 프레임워크](#에이전트-프레임워크)
- **연결** · [브라우저와 기기](#브라우저와-기기) · [검색과 연구](#검색과-연구) · [MCP 및 앱 연동](#mcp-및-앱-연동) · [워크플로 자동화](#워크플로-자동화)
- **정보 활용** · [문서와 데이터](#문서와-데이터) · [정보 검색과 메모리](#정보-검색과-메모리)
- **실행** · [추론과 실행](#추론과-실행) · [평가와 추적](#평가와-추적) · [음성과 미디어](#음성과-미디어)
- **개발 환경** · [라이브러리, 인프라, 기기 (53)](STACK.ko.md)

## 작업별 도구 선택

| 작업 | 먼저 살펴볼 도구 | 다른 선택지 |
| --- | --- | --- |
| 논문 읽기 | [MinerU](https://github.com/opendatalab/MinerU) — PDF의 수식과 표 추출 | [arXiv MCP](https://github.com/blazickjp/arxiv-mcp-server) — LaTeX 원문을 섹션별로 읽기 |
| 웹 탐색 | [Jina Reader](https://github.com/Jina-ai/reader) — 웹페이지 하나의 본문 추출 | [Agent Browser](https://github.com/vercel-labs/agent-browser) — 클릭과 양식 입력 |
| 앱 연결 | [Composio](https://github.com/ComposioHQ/composio) — 기존 커넥터 사용 | [FastMCP](https://github.com/PrefectHQ/fastmcp) — 직접 작성한 Python 함수 연동 |
| 맥락 기억 | [Mem0](https://github.com/mem0ai/mem0) — 사용자 선호도 저장 | [Graphiti](https://github.com/getzep/graphiti) — 시간에 따른 관계 변화 추적 |
| 생성한 코드 실행 | [E2B](https://github.com/e2b-dev/E2B) — 관리형 샌드박스 | [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) — 직접 호스팅하는 샌드박스 |
| 에이전트 실행 오류 진단 | [Langfuse](https://github.com/langfuse/langfuse) — 개별 실행 추적 | [Promptfoo](https://github.com/promptfoo/promptfoo) — 반복 가능한 회귀 테스트 |

## 코딩 에이전트

- **[Aider](https://github.com/Aider-AI/aider)** · `CLI` — 선택한 파일을 모델과 함께 수정하고 Git으로 변경 사항을 추적합니다.
- **[Antigravity CLI](https://github.com/google-antigravity/antigravity-cli)** · `CLI` — 터미널이나 SSH 세션에서 Google의 코딩 에이전트를 실행합니다.
- **[Claude Code](https://github.com/anthropics/claude-code)** · `CLI` — 한 세션에서 코드베이스를 탐색하고 관련 파일을 수정한 뒤 프로젝트 검사를 실행합니다.
- **[Cline](https://github.com/cline/cline)** · `IDE` — 편집기에서 코드와 함께 에이전트의 파일 수정 내역과 실행 명령을 확인합니다.
- **[Codex CLI](https://github.com/openai/codex)** · `CLI` — 터미널에서 저장소 수정 작업을 맡기고 변경 전후 코드를 비교합니다.
- **[GitHub Copilot CLI](https://github.com/GitHub/copilot-cli)** · `CLI` — Copilot으로 저장소를 탐색하고 셸 명령을 실행합니다.
- **[Kimi Code CLI](https://github.com/MoonshotAI/kimi-code)** · `CLI` — Kimi와 함께 코드를 수정하고 셸 실행 결과를 바탕으로 다음 변경 사항을 정합니다.
- **[OpenCode](https://github.com/anomalyco/opencode)** · `CLI` — 원하는 모델 제공업체를 선택하고 계획 모드와 편집 모드를 전환합니다.
- **[Pi](https://github.com/earendil-works/pi)** · `CLI` — 터미널 인터페이스와 확장 기능으로 경량 코딩 에이전트를 맞춤 설정합니다.
- **[Qwen Code](https://github.com/QwenLM/qwen-code)** · `CLI` — 터미널이나 편집기에서 Qwen으로 코딩합니다.
- **[T3 Code](https://github.com/pingdotgg/t3code)** · `App` — 내 컴퓨터에서 코딩 세션을 시작하고 다른 기기에서 진행 상황을 확인합니다.
- **[Zed](https://github.com/zed-industries/zed)** · `IDE` — 외부 에이전트를 지원하는 협업 편집기에서 에이전트와 함께 코딩합니다.

[↑ 목차](#목차)

## 개인 에이전트

- **[Agent Zero](https://github.com/agent0ai/agent-zero)** · `App` — 리눅스 작업 공간에서 에이전트를 실행하고 필요할 때 직접 제어합니다.
- **[goose](https://github.com/aaif-goose/goose)** · `App` — 로컬 어시스턴트에 파일 관리, 자료 조사, 일상 업무용 확장 기능을 연결합니다.
- **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** · `CLI` — 세션이 바뀌어도 스킬과 맥락을 유지하고 반복 작업을 예약합니다.
- **[LobeHub](https://github.com/lobehub/lobehub)** · `Web` — 공유 작업 공간에서 어시스턴트와 지식 자료를 함께 관리합니다.
- **[Open WebUI](https://github.com/open-webui/open-webui)** · `Web` — 팀이 브라우저에서 모델과 문서 모음을 이용할 수 있는 인터페이스를 제공합니다.
- **[OpenClaw](https://github.com/openclaw/openclaw)** · `App` — 평소 사용하는 메신저에서 개인 어시스턴트를 호출합니다.

[↑ 목차](#목차)

## 소프트웨어 배포

- **[Anthropic Skills](https://github.com/anthropics/skills)** · `Skills` — 에이전트가 반복하는 작업의 지침과 예시를 하나의 스킬로 묶습니다.
- **[Beads](https://github.com/gastownhall/beads)** · `CLI` — 이슈 그래프에 작업 간 의존 관계와 미완료 작업을 기록해 다음 코딩 세션에서 이어갑니다.
- **[Dagger](https://github.com/dagger/dagger)** · `SDK` — 로컬 환경과 CI에서 동일한 빌드 및 테스트 파이프라인을 실행합니다.
- **[GitHub CLI](https://github.com/cli/cli)** · `CLI` — 이슈, 풀 리퀘스트, CI 결과를 JSON으로 변환해 셸 기반 에이전트에 전달합니다.
- **[GitHub MCP Server](https://github.com/github/github-mcp-server)** · `MCP` — MCP 클라이언트에서 GitHub 이슈, 풀 리퀘스트, 저장소 파일에 접근합니다.
- **[mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)** · `Python` — 셸 명령으로 이슈를 해결하는 간단한 에이전트 루프를 분석하거나 수정합니다.
- **[OpenHands](https://github.com/OpenHands/OpenHands)** · `App` — 별도 작업 공간에서 동작하는 개발 에이전트에 이슈 처리를 맡깁니다.
- **[Ruff](https://github.com/astral-sh/ruff)** · `CLI` — 코드 리뷰 전에 Python 변경 사항을 검사하고 포맷을 정리합니다.
- **[Superpowers](https://github.com/obra/superpowers)** · `Skills` — 코딩 에이전트가 명세 작성, 계획 수립, 테스트, 리뷰를 차례로 진행하도록 안내합니다.
- **[Symphony](https://github.com/openai/symphony)** · `Service` — 이슈 트래커의 작업마다 별도의 작업 공간을 마련해 에이전트를 개별 실행합니다.
- **[UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** · `Skills` — 코딩 어시스턴트에 웹과 모바일 인터페이스 디자인 지침을 제공합니다.

[↑ 목차](#목차)

## 에이전트 프레임워크

- **[Agno](https://github.com/agno-agi/agno)** · `Python` — 지식을 공유하고 세션 상태를 유지하는 에이전트 팀을 구성합니다.
- **[AI SDK](https://github.com/vercel/ai)** · `TypeScript` — 모델의 응답과 도구 호출 과정을 웹 앱에 실시간으로 전송합니다.
- **[Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python)** · `Python` — Python 앱에 Claude Code의 도구 호출 루프를 통합합니다.
- **[CrewAI](https://github.com/crewAIInc/crewAI)** · `Python` — 역할별로 에이전트에게 업무를 배분하고 작업을 조율합니다.
- **[Deep Agents](https://github.com/langchain-ai/deepagents)** · `SDK` — 계획 수립 모듈, 파일 도구, 하위 에이전트를 갖춘 에이전트를 만듭니다.
- **[DSPy](https://github.com/stanfordnlp/dspy)** · `Python` — 예제와 평가 지표로 다단계 언어 모델 프로그램을 최적화합니다.
- **[Google ADK](https://github.com/google/adk-python)** · `Python` — 도구를 호출하고 작업을 위임하는 에이전트를 개발하고 평가합니다.
- **[LangChain](https://github.com/langchain-ai/langchain)** · `SDK` — 여러 제공업체의 모델과 도구를 하나의 에이전트 루프에 연결합니다.
- **[LangGraph](https://github.com/langchain-ai/langgraph)** · `SDK` — 승인이 필요한 시점에 워크플로를 멈추고 체크포인트에서 상태를 복원해 재개합니다.
- **[Mastra](https://github.com/mastra-ai/mastra)** · `TypeScript` — TypeScript 서비스에서 에이전트, 워크플로, 메모리를 결합합니다.
- **[OpenAI Agents SDK](https://github.com/openai/openai-agents-python)** · `Python` — 도구 호출, 에이전트 간 작업 인계, 가드레일을 조율하고 실행 과정을 추적합니다.
- **[Pydantic AI](https://github.com/pydantic/pydantic-ai)** · `Python` — 에이전트 출력을 다음 단계에 넘기기 전에 Python 타입 모델로 검증합니다.
- **[smolagents](https://github.com/huggingface/smolagents)** · `Python` — 짧은 코드 조각으로 동작을 표현하는 에이전트를 실험합니다.

[↑ 목차](#목차)

## 브라우저와 기기

- **[Agent Browser](https://github.com/vercel-labs/agent-browser)** · `CLI` — 셸에서 페이지 스냅샷과 요소 참조값을 이용해 웹페이지를 탐색합니다.
- **[Agent Device](https://github.com/callstack/agent-device)** · `CLI` — 모바일 앱을 점검하고 실기기나 시뮬레이터에서 사용자 동작을 재현합니다.
- **[Browser Use](https://github.com/browser-use/browser-use)** · `Python` — 작업 설명을 브라우저에서 실행할 일련의 동작으로 변환합니다.
- **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)** · `MCP` — Chrome에서 디버깅하면서 콘솔 출력, 네트워크 요청, 성능을 확인합니다.
- **[Ego Lite](https://github.com/citrolabs/ego-lite)** · `Browser` — 이미 로그인한 브라우저 탭에서 에이전트와 함께 작업합니다.
- **[Playwright MCP](https://github.com/microsoft/playwright-mcp)** · `MCP` — MCP 클라이언트가 페이지 접근성 스냅샷을 바탕으로 브라우저를 조작하도록 합니다.
- **[Stagehand](https://github.com/browserbase/stagehand)** · `SDK` — 브라우저 자동화 스크립트에 자연어 명령과 타입 기반 데이터 추출을 결합합니다.

[↑ 목차](#목차)

## 검색과 연구

- **[arXiv MCP](https://github.com/blazickjp/arxiv-mcp-server)** · `MCP` — 논문을 검색하고 LaTeX 소스가 공개된 경우 원하는 절만 골라 읽습니다.
- **[Brave Search MCP](https://github.com/brave/brave-search-mcp-server)** · `MCP` — Brave API 계정으로 웹, 뉴스, 지역 정보를 검색합니다.
- **[Context7](https://github.com/upstash/context7)** · `MCP` — 프로젝트에서 사용하는 라이브러리의 문서와 예제 코드를 찾습니다.
- **[Crawl4AI](https://github.com/unclecode/crawl4ai)** · `Python` — Python으로 문서 처리 파이프라인에 맞춰 크롤링과 데이터 추출을 제어합니다.
- **[Firecrawl](https://github.com/firecrawl/firecrawl)** · `API` — 웹사이트 내용을 수집 파이프라인에 넣을 Markdown이나 구조화된 레코드로 변환합니다.
- **[Jina Reader](https://github.com/Jina-ai/reader)** · `API` — 공개 URL의 내용을 에이전트가 읽기 쉬운 텍스트로 변환합니다.
- **[SearXNG](https://github.com/searxng/searxng)** · `Service` — 여러 검색 엔진의 결과를 한데 모으는 메타 검색 엔드포인트를 운영합니다.
- **[Tavily MCP](https://github.com/Tavily-AI/tavily-mcp)** · `MCP` — 웹 검색 결과에서 원하는 항목을 골라 내용을 추출합니다.
- **[Zotero MCP](https://github.com/54yyyu/zotero-mcp)** · `MCP` — 기존 Zotero 라이브러리에서 논문을 검색하고 주석을 관리합니다.

[↑ 목차](#목차)

## MCP 및 앱 연동

- **[Composio](https://github.com/ComposioHQ/composio)** · `SDK` — 사용자별로 에이전트를 각자의 앱 계정에 연결합니다.
- **[FastMCP](https://github.com/PrefectHQ/fastmcp)** · `Python` — Python 함수를 도구로 제공하거나 기존 서버에 연결할 클라이언트를 만듭니다.
- **[Google Workspace MCP](https://github.com/taylorwilsdon/google_workspace_mcp)** · `MCP` — Gmail을 검색하고 일정을 확인하며 Google Drive의 파일을 읽습니다.
- **[Himalaya](https://github.com/pimalaya/himalaya)** · `CLI` — 터미널에서 이메일을 필터링하고 결과를 JSON으로 에이전트에 전달합니다.
- **[iMCP](https://github.com/mattt/iMCP)** · `macOS` — Mac에서 선택한 Apple 앱을 호환되는 어시스턴트와 연결합니다.
- **[Lark CLI](https://github.com/larksuite/cli)** · `CLI` — 스크립트로 Feishu나 Lark의 문서, 메시지, 일정을 관리합니다.
- **[MCP Inspector](https://github.com/modelcontextprotocol/inspector)** · `Web` — MCP 서버를 개발하면서 도구 목록과 요청·응답 내용을 확인합니다.
- **[MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox)** · `MCP` — 미리 정의한 데이터베이스 쿼리를 에이전트용 도구로 제공합니다.
- **[mcporter](https://github.com/openclaw/mcporter)** · `CLI` — 셸에서 MCP 도구를 호출하거나 타입 정보를 갖춘 스크립트용 클라이언트를 생성합니다.
- **[Microsoft 365 MCP](https://github.com/Softeria/ms-365-mcp-server)** · `MCP` — 클라이언트를 Outlook 등 Microsoft Graph 기반 서비스에 연결합니다.
- **[Obsidian MCP](https://github.com/MarkusPfundstein/mcp-obsidian)** · `MCP` — Obsidian의 Local REST API 플러그인을 통해 보관함을 검색하고 노트를 수정합니다.

[↑ 목차](#목차)

## 워크플로 자동화

- **[Activepieces](https://github.com/activepieces/activepieces)** · `Web` — 시각적 워크플로 편집기에서 앱별 트리거와 동작을 연결합니다.
- **[Dify](https://github.com/langgenius/dify)** · `Web` — 지식 기반 어시스턴트를 만들고 워크플로를 API로 제공합니다.
- **[n8n](https://github.com/n8n-io/n8n)** · `Web` — 시각적 워크플로 편집기에서 트리거, 앱 동작, 에이전트 작업을 연결합니다.
- **[ntfy](https://github.com/binwiederhier/ntfy)** · `HTTP` — 작업이 완료되거나 실패하면 구독 중인 기기로 알림을 보냅니다.
- **[Prefect](https://github.com/PrefectHQ/prefect)** · `Python` — Python 데이터 처리 작업을 예약하고 실패 및 재시도 내역을 확인합니다.
- **[Temporal](https://github.com/temporalio/temporal)** · `SDK` — 워커가 재시작되거나 대기 시간이 길어져도 저장된 상태에서 워크플로를 재개합니다.
- **[Windmill](https://github.com/Windmill-Labs/windmill)** · `Web` — 스크립트를 예약 작업이나 입력 양식이 있는 내부 도구로 만듭니다.

[↑ 목차](#목차)

## 문서와 데이터

- **[Docling](https://github.com/docling-project/docling)** · `Python` — 검색용 텍스트를 분할할 때 원본 문서의 레이아웃을 유지합니다.
- **[DuckDB](https://github.com/duckdb/duckdb)** · `SQL` — 별도 데이터베이스 서버 없이 로컬 CSV와 Parquet 파일을 쿼리합니다.
- **[MarkItDown](https://github.com/microsoft/markitdown)** · `Python` — Office 문서와 PDF를 Markdown으로 변환합니다.
- **[MinerU](https://github.com/opendatalab/MinerU)** · `CLI` — 레이아웃이 복잡한 논문에서 수식, 그림, 표를 추출합니다.
- **[Pandoc](https://github.com/jgm/pandoc)** · `CLI` — 에이전트가 작성한 Markdown 초안을 Word, HTML 등 원하는 형식으로 내보냅니다.
- **[Unstructured](https://github.com/Unstructured-IO/unstructured)** · `Python` — 다양한 형식의 문서를 색인하기 전에 구성 요소별로 나눕니다.

[↑ 목차](#목차)

## 정보 검색과 메모리

- **[Chroma](https://github.com/chroma-core/chroma)** · `SDK` — 앱 코드에서 임베딩 컬렉션을 만들고 검색합니다.
- **[Graphiti](https://github.com/getzep/graphiti)** · `Python` — 시간에 따른 사실과 관계의 변화를 추적합니다.
- **[Haystack](https://github.com/deepset-ai/haystack)** · `Python` — 검색과 순위 결정 단계를 분리해 검색 파이프라인을 구성합니다.
- **[Letta](https://github.com/letta-ai/letta)** · `SDK` — 대화가 바뀌어도 에이전트 상태와 편집 가능한 메모리 블록을 유지합니다.
- **[LightRAG](https://github.com/HKUDS/LightRAG)** · `Python` — 개체 간 관계와 텍스트 일치를 결합한 검색 방식을 실험합니다.
- **[LlamaIndex](https://github.com/run-llama/llama_index)** · `SDK` — 문서 수집, 색인, 검색 단계를 에이전트에 연결합니다.
- **[Mem0](https://github.com/mem0ai/mem0)** · `SDK` — 이전 세션에서 파악한 사용자 선호도를 불러옵니다.
- **[Qdrant](https://github.com/qdrant/qdrant)** · `Service` — 테넌트, 날짜 등 메타데이터로 범위를 좁혀 벡터 검색을 수행합니다.
- **[RAGFlow](https://github.com/infiniflow/ragflow)** · `Web` — 문서를 수집하고 검색 기반 답변의 근거가 된 원문을 확인합니다.

[↑ 목차](#목차)

## 추론과 실행

- **[E2B](https://github.com/e2b-dev/E2B)** · `SDK` — 코드 실행 세션마다 클라우드 샌드박스를 생성합니다.
- **[LiteLLM](https://github.com/BerriAI/litellm)** · `Gateway` — 여러 앱의 모델 호출을 공용 게이트웨이로 라우팅합니다.
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** · `CLI` — 양자화 방식과 하드웨어 오프로딩 설정을 조정해 GGUF 모델을 실행합니다.
- **[Ollama](https://github.com/ollama/ollama)** · `CLI` — 데스크톱 어시스턴트나 시제품에서 사용할 로컬 모델 엔드포인트를 실행합니다.
- **[OpenSandbox](https://github.com/opensandbox-group/OpenSandbox)** · `SDK` — 팀이 직접 운영하는 인프라에서 코드 실행용 샌드박스를 관리합니다.
- **[SGLang](https://github.com/sgl-project/sglang)** · `Service` — 긴 프롬프트 접두사를 반복해서 사용하는 워크로드에 모델을 서빙합니다.
- **[tmux](https://github.com/tmux/tmux)** · `CLI` — 원격 연결이 끊긴 뒤에도 실행 중인 터미널 작업에 다시 접속합니다.
- **[vLLM](https://github.com/vllm-project/vllm)** · `Service` — 동시에 들어오는 생성 요청을 묶어 모델 서빙 엔드포인트에서 처리합니다.

[↑ 목차](#목차)

## 평가와 추적

- **[DeepEval](https://github.com/confident-ai/deepeval)** · `Python` — 모델 출력에 대한 검증 조건을 작성해 Python 테스트와 함께 실행합니다.
- **[Langfuse](https://github.com/langfuse/langfuse)** · `Web` — 실패한 실행의 모델 호출, 도구 사용 단계, 지연 시간과 비용을 추적합니다.
- **[Phoenix](https://github.com/arize-ai/phoenix)** · `Web` — OpenTelemetry 트레이스를 확인하고 파이프라인의 개별 스팬을 평가합니다.
- **[Promptfoo](https://github.com/promptfoo/promptfoo)** · `CLI` — 여러 프롬프트와 모델을 대상으로 회귀 테스트를 실행합니다.
- **[Ragas](https://github.com/vibrantlabsai/ragas)** · `Python` — 검색 품질과 답변이 주어진 맥락을 얼마나 잘 활용했는지 평가합니다.

[↑ 목차](#목차)

## 음성과 미디어

- **[ComfyUI](https://github.com/Comfy-Org/ComfyUI)** · `Web` — 이미지 생성과 편집을 반복 실행할 수 있는 노드 기반 워크플로를 만듭니다.
- **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** · `Python` — CTranslate2에서 연산 정밀도를 지정해 Whisper 모델을 실행합니다.
- **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** · `CLI` — 녹음이나 녹화 파일을 자르고 다음 단계의 도구가 지원하는 형식으로 변환합니다.
- **[LiveKit Agents](https://github.com/LiveKit/agents)** · `SDK` — 실시간 음성 에이전트를 미디어 룸 참가자와 연결합니다.
- **[Pipecat](https://github.com/pipecat-ai/pipecat)** · `Python` — 음성 인식, 모델 처리, 재생을 하나의 스트리밍 파이프라인으로 구성합니다.
- **[Remotion](https://github.com/remotion-dev/remotion)** · `React` — 데이터와 React 컴포넌트로 매개변수에 따라 달라지는 영상을 렌더링합니다.
- **[Whisper](https://github.com/openai/whisper)** · `Python` — 녹음 내용을 텍스트로 변환해 자료 조사 에이전트에 전달합니다.

[↑ 목차](#목차)

---

[에이전트용 안내](../../agent.json) · [JSON 목록](https://polyworldmodel.github.io/AwesomeAgentTools/catalog.ko.json) · [기여하기](CONTRIBUTING.ko.md)
