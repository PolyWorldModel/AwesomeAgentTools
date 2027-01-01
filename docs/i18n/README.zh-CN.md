[![Awesome Agent Tools — 2026 年版](../../site/cover.svg)](https://polyworldmodel.github.io/AwesomeAgentTools/index.zh-CN.html)

[English](../../README.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Discord](https://discord.gg/3MFVmUaV7B)

把任务交给 Agent，让它从 **13 类、111 款工具** 中找到合适的工具。

**搜索工具**　[https://polyworldmodel.github.io/AwesomeAgentTools/index.zh-CN.html](https://polyworldmodel.github.io/AwesomeAgentTools/index.zh-CN.html#index)

## 试试这四件事

| 点击找工具 | 结果示例 |
| --- | --- |
| [安排出差](https://polyworldmodel.github.io/AwesomeAgentTools/index.zh-CN.html?task=trip#index) · 从邮件里找出机票和酒店，按时间排好。 | 09:30 从上海飞深圳，15:00 入住酒店。 |
| [剪短视频](https://polyworldmodel.github.io/AwesomeAgentTools/index.zh-CN.html?task=video#index) · 从访谈里剪出 30 秒，加上中文字幕。 | 一段带中文字幕的完整问答。 |
| [分析订单](https://polyworldmodel.github.io/AwesomeAgentTools/index.zh-CN.html?task=orders#index) · 合并各店订单，按渠道比较两周单量。 | 本周少了 100 单，其中直播渠道少了 90 单。 |
| [排查网站故障](https://polyworldmodel.github.io/AwesomeAgentTools/index.zh-CN.html?task=web#index) · 点了提交没反应，问题出在哪？ | 按钮已响应，服务器处理提交时出错（HTTP 500）。 |

## 怎么用

把下面这段话和仓库链接一起发给 Codex 或 Claude Code。

> 学一下这个仓库。以后帮我做任务时，先用你已有的工具。缺什么就来这里找，选好工具后接着做。
>
> [https://github.com/PolyWorldModel/AwesomeAgentTools](https://github.com/PolyWorldModel/AwesomeAgentTools)

接着发一个任务和相关文件。比如发两周的订单表，问它“哪个渠道掉单最多？少了多少单？”

部分工具需要安装或授权。新对话里如果 Agent 不记得这个仓库，再发一次链接即可。

## 目录

- [按任务选工具](#按任务选工具)
- **构建** · [编程智能体](#编程智能体) · [个人智能体](#个人智能体) · [软件交付](#软件交付) · [智能体框架](#智能体框架)
- **连接** · [浏览器与设备](#浏览器与设备) · [搜索与研究](#搜索与研究) · [MCP 与应用集成](#mcp-与应用集成) · [工作流自动化](#工作流自动化)
- **检索** · [文档与数据](#文档与数据) · [检索与记忆](#检索与记忆)
- **运行** · [推理与执行](#推理与执行) · [评测与追踪](#评测与追踪) · [语音与多媒体](#语音与多媒体)
- **配套工具** · [程序库、基础设施和设备 (53)](STACK.zh-CN.md)

## 按任务选工具

| 任务 | 首选方案 | 其他选择 |
| --- | --- | --- |
| 阅读论文 | [MinerU](https://github.com/opendatalab/MinerU) — 提取 PDF 中的公式和表格 | [arXiv MCP](https://github.com/blazickjp/arxiv-mcp-server) — 按章节阅读 LaTeX 源文 |
| 浏览网页 | [Jina Reader](https://github.com/Jina-ai/reader) — 提取单个网页的正文 | [Agent Browser](https://github.com/vercel-labs/agent-browser) — 点击页面元素、填写表单 |
| 接入应用 | [Composio](https://github.com/ComposioHQ/composio) — 使用现成的连接器 | [FastMCP](https://github.com/PrefectHQ/fastmcp) — 接入自己的 Python 函数 |
| 记住上下文 | [Mem0](https://github.com/mem0ai/mem0) — 记录用户偏好 | [Graphiti](https://github.com/getzep/graphiti) — 追踪随时间变化的关系 |
| 运行生成的代码 | [E2B](https://github.com/e2b-dev/E2B) — 使用托管沙箱 | [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) — 自行部署沙箱 |
| 追踪 Agent 运行故障 | [Langfuse](https://github.com/langfuse/langfuse) — 追踪单次运行过程 | [Promptfoo](https://github.com/promptfoo/promptfoo) — 重复运行回归测试 |

## 编程智能体

- **[Aider](https://github.com/Aider-AI/aider)** · `CLI` — 与模型一起修改指定文件，并用 Git 跟踪改动。
- **[Antigravity CLI](https://github.com/google-antigravity/antigravity-cli)** · `CLI` — 在终端中或通过 SSH 运行 Google 的编程智能体。
- **[Claude Code](https://github.com/anthropics/claude-code)** · `CLI` — 在同一会话中浏览代码库、修改相关文件并运行项目检查。
- **[Cline](https://github.com/cline/cline)** · `IDE` — 在编辑器中对照代码查看智能体修改的文件和执行的命令。
- **[Codex CLI](https://github.com/openai/codex)** · `CLI` — 在终端中把代码修改任务交给智能体，再审阅变更差异。
- **[GitHub Copilot CLI](https://github.com/GitHub/copilot-cli)** · `CLI` — 用 Copilot 浏览代码仓库并执行命令。
- **[Kimi Code CLI](https://github.com/MoonshotAI/kimi-code)** · `CLI` — 用 Kimi 编辑代码，再根据终端输出决定下一步改动。
- **[OpenCode](https://github.com/anomalyco/opencode)** · `CLI` — 使用你选择的模型服务，在规划和代码编辑模式之间切换。
- **[Pi](https://github.com/earendil-works/pi)** · `CLI` — 通过扩展和终端界面定制轻量级编程智能体。
- **[Qwen Code](https://github.com/QwenLM/qwen-code)** · `CLI` — 在终端或编辑器中用 Qwen 编写和修改代码。
- **[T3 Code](https://github.com/pingdotgg/t3code)** · `App` — 在本机启动编程会话，再从另一台设备跟进进度。
- **[Zed](https://github.com/zed-industries/zed)** · `IDE` — 在支持外部智能体的协作式编辑器中与智能体一起编程。

[↑ 目录](#目录)

## 个人智能体

- **[Agent Zero](https://github.com/agent0ai/agent-zero)** · `App` — 让智能体在 Linux 工作区中运行，必要时由你接手。
- **[goose](https://github.com/aaif-goose/goose)** · `App` — 为本地助手添加扩展，用于处理文件、开展研究和完成日常任务。
- **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** · `CLI` — 跨会话保留技能和上下文，并定时执行重复任务。
- **[LobeHub](https://github.com/lobehub/lobehub)** · `Web` — 在共享工作区中集中管理助手和知识库。
- **[Open WebUI](https://github.com/open-webui/open-webui)** · `Web` — 让团队通过浏览器使用模型和文档库。
- **[OpenClaw](https://github.com/openclaw/openclaw)** · `App` — 通过常用的即时通信渠道与个人助手互动。

[↑ 目录](#目录)

## 软件交付

- **[Anthropic Skills](https://github.com/anthropics/skills)** · `Skills` — 将重复任务的操作说明和示例打包成智能体技能。
- **[Beads](https://github.com/gastownhall/beads)** · `CLI` — 用任务关系图记录依赖和未完成事项，方便下次编程时继续。
- **[Dagger](https://github.com/dagger/dagger)** · `SDK` — 在本地和持续集成环境中运行同一套构建与测试流程。
- **[GitHub CLI](https://github.com/cli/cli)** · `CLI` — 将 GitHub 议题、拉取请求和持续集成结果以 JSON 格式交给命令行智能体。
- **[GitHub MCP Server](https://github.com/github/github-mcp-server)** · `MCP` — 通过 MCP 客户端访问 GitHub 议题、拉取请求和仓库文件。
- **[mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)** · `Python` — 研究或定制精简的智能体执行循环，用命令行解决代码问题。
- **[OpenHands](https://github.com/OpenHands/OpenHands)** · `App` — 将代码问题交给在独立工作区中运行的开发智能体。
- **[Ruff](https://github.com/astral-sh/ruff)** · `CLI` — 提交审查前，检查并格式化修改过的 Python 代码。
- **[Superpowers](https://github.com/obra/superpowers)** · `Skills` — 引导编程智能体明确需求、制订计划、测试和审查代码。
- **[Symphony](https://github.com/openai/symphony)** · `Service` — 将问题跟踪系统中的任务交给智能体执行，每项任务使用独立工作区。
- **[UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** · `Skills` — 为编程助手提供网页和移动应用的界面设计指导。

[↑ 目录](#目录)

## 智能体框架

- **[Agno](https://github.com/agno-agi/agno)** · `Python` — 组建共享知识、可持久保存会话状态的智能体团队。
- **[AI SDK](https://github.com/vercel/ai)** · `TypeScript` — 在网页应用中实时展示模型输出和工具调用过程。
- **[Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python)** · `Python` — 将 Claude Code 的工具调用循环嵌入 Python 应用。
- **[CrewAI](https://github.com/crewAIInc/crewAI)** · `Python` — 为智能体分配不同角色，并协调各自的任务。
- **[Deep Agents](https://github.com/langchain-ai/deepagents)** · `SDK` — 为智能体配备任务规划、文件操作和委派子任务的能力。
- **[DSPy](https://github.com/stanfordnlp/dspy)** · `Python` — 根据示例和评估指标优化多步骤语言模型程序。
- **[Google ADK](https://github.com/google/adk-python)** · `Python` — 构建和评估能调用工具、委派任务的智能体。
- **[LangChain](https://github.com/langchain-ai/langchain)** · `SDK` — 在智能体的执行循环中组合不同供应商的模型和工具。
- **[LangGraph](https://github.com/langchain-ai/langgraph)** · `SDK` — 暂停工作流等待审批，获批后从检查点恢复执行。
- **[Mastra](https://github.com/mastra-ai/mastra)** · `TypeScript` — 在 TypeScript 服务中整合智能体、工作流和记忆功能。
- **[OpenAI Agents SDK](https://github.com/openai/openai-agents-python)** · `Python` — 协调工具调用、智能体交接和安全检查，并追踪执行过程。
- **[Pydantic AI](https://github.com/pydantic/pydantic-ai)** · `Python` — 用带类型的 Python 数据模型校验智能体输出，再交给后续程序处理。
- **[smolagents](https://github.com/huggingface/smolagents)** · `Python` — 试用以短代码片段表达操作的智能体。

[↑ 目录](#目录)

## 浏览器与设备

- **[Agent Browser](https://github.com/vercel-labs/agent-browser)** · `CLI` — 在命令行中根据页面快照和元素引用操作网页。
- **[Agent Device](https://github.com/callstack/agent-device)** · `CLI` — 在真机或模拟器上检查移动应用并回放交互操作。
- **[Browser Use](https://github.com/browser-use/browser-use)** · `Python` — 将任务描述转化为一系列浏览器操作。
- **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)** · `MCP` — 调试 Chrome 时查看控制台输出、网络请求和性能数据。
- **[Ego Lite](https://github.com/citrolabs/ego-lite)** · `Browser` — 在已登录的浏览器标签页中与智能体协作。
- **[Playwright MCP](https://github.com/microsoft/playwright-mcp)** · `MCP` — 让 MCP 客户端根据网页的无障碍树快照操作浏览器。
- **[Stagehand](https://github.com/browserbase/stagehand)** · `SDK` — 将浏览器脚本与自然语言操作结合，并按指定类型提取数据。

[↑ 目录](#目录)

## 搜索与研究

- **[arXiv MCP](https://github.com/blazickjp/arxiv-mcp-server)** · `MCP` — 检索论文，有 LaTeX 源码时可直接阅读指定章节。
- **[Brave Search MCP](https://github.com/brave/brave-search-mcp-server)** · `MCP` — 通过 Brave API 搜索网页、新闻和本地信息。
- **[Context7](https://github.com/upstash/context7)** · `MCP` — 查找项目所用依赖库的文档和代码示例。
- **[Crawl4AI](https://github.com/unclecode/crawl4ai)** · `Python` — 用 Python 控制网页抓取和内容提取，定制文档处理流程。
- **[Firecrawl](https://github.com/firecrawl/firecrawl)** · `API` — 将网站内容转换为 Markdown 或结构化记录，供后续导入。
- **[Jina Reader](https://github.com/Jina-ai/reader)** · `API` — 将公开网页转换为智能体可读的文本。
- **[SearXNG](https://github.com/searxng/searxng)** · `Service` — 自建聚合搜索服务，合并多个搜索引擎的结果。
- **[Tavily MCP](https://github.com/Tavily-AI/tavily-mcp)** · `MCP` — 先搜索网页，再从选定的搜索结果中提取内容。
- **[Zotero MCP](https://github.com/54yyyu/zotero-mcp)** · `MCP` — 在已有的 Zotero 文献库中查找论文并处理批注。

[↑ 目录](#目录)

## MCP 与应用集成

- **[Composio](https://github.com/ComposioHQ/composio)** · `SDK` — 让每位用户的智能体连接到该用户自己的应用账号。
- **[FastMCP](https://github.com/PrefectHQ/fastmcp)** · `Python` — 把 Python 函数封装成工具，或为已有的 MCP 服务器构建客户端。
- **[Google Workspace MCP](https://github.com/taylorwilsdon/google_workspace_mcp)** · `MCP` — 搜索 Gmail 邮件、查看日历并读取 Google 云端硬盘中的文件。
- **[Himalaya](https://github.com/pimalaya/himalaya)** · `CLI` — 在终端中筛选邮件，将 JSON 格式的结果传给智能体。
- **[iMCP](https://github.com/mattt/iMCP)** · `macOS` — 让 Mac 上的兼容助手访问你选定的 Apple 应用。
- **[Lark CLI](https://github.com/larksuite/cli)** · `CLI` — 通过脚本操作飞书或 Lark 的文档、消息和日历。
- **[MCP Inspector](https://github.com/modelcontextprotocol/inspector)** · `Web` — 开发 MCP 服务器时列出工具并检查请求和响应。
- **[MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox)** · `MCP` — 将预定义的数据库查询封装成智能体可调用的工具。
- **[mcporter](https://github.com/openclaw/mcporter)** · `CLI` — 在命令行中调用 MCP 工具，或为脚本生成带类型的客户端。
- **[Microsoft 365 MCP](https://github.com/Softeria/ms-365-mcp-server)** · `MCP` — 让客户端连接 Outlook 和其他 Microsoft Graph 服务。
- **[Obsidian MCP](https://github.com/MarkusPfundstein/mcp-obsidian)** · `MCP` — 通过 Obsidian 的 Local REST API 插件搜索和更新笔记库。

[↑ 目录](#目录)

## 工作流自动化

- **[Activepieces](https://github.com/activepieces/activepieces)** · `Web` — 在可视化工作流中连接不同应用的触发条件和操作。
- **[Dify](https://github.com/langgenius/dify)** · `Web` — 构建接入知识库的助手，并将其工作流发布为 API。
- **[n8n](https://github.com/n8n-io/n8n)** · `Web` — 在可视化工作流中串联触发条件、应用操作和智能体任务。
- **[ntfy](https://github.com/binwiederhier/ntfy)** · `HTTP` — 任务完成或失败时，向订阅通知的设备推送消息。
- **[Prefect](https://github.com/PrefectHQ/prefect)** · `Python` — 调度 Python 数据处理任务，查看失败和重试记录。
- **[Temporal](https://github.com/temporalio/temporal)** · `SDK` — 在工作进程重启或长时间等待后恢复工作流。
- **[Windmill](https://github.com/Windmill-Labs/windmill)** · `Web` — 将脚本转成定时任务，或为脚本配上表单，供团队内部使用。

[↑ 目录](#目录)

## 文档与数据

- **[Docling](https://github.com/docling-project/docling)** · `Python` — 将文档切分为便于检索的文本块，同时保留版面结构。
- **[DuckDB](https://github.com/duckdb/duckdb)** · `SQL` — 直接用 SQL 查询本地 CSV 和 Parquet 文件，无需部署数据库服务器。
- **[MarkItDown](https://github.com/microsoft/markitdown)** · `Python` — 将 Office 文件和 PDF 转换为 Markdown。
- **[MinerU](https://github.com/opendatalab/MinerU)** · `CLI` — 从版面复杂的论文中提取公式、插图和表格。
- **[Pandoc](https://github.com/jgm/pandoc)** · `CLI` — 将智能体生成的 Markdown 草稿导出为 Word、HTML 等格式。
- **[Unstructured](https://github.com/Unstructured-IO/unstructured)** · `Python` — 将多种格式的文件拆分为文档元素，再建立索引。

[↑ 目录](#目录)

## 检索与记忆

- **[Chroma](https://github.com/chroma-core/chroma)** · `SDK` — 在应用代码中创建和查询向量集合。
- **[Graphiti](https://github.com/getzep/graphiti)** · `Python` — 追踪事实与关系如何随时间变化。
- **[Haystack](https://github.com/deepset-ai/haystack)** · `Python` — 将搜索和排序组件组合成可定制的检索流程。
- **[Letta](https://github.com/letta-ai/letta)** · `SDK` — 跨对话保留智能体状态和可编辑的记忆块。
- **[LightRAG](https://github.com/HKUDS/LightRAG)** · `Python` — 将实体关系与文本匹配结合起来检索信息。
- **[LlamaIndex](https://github.com/run-llama/llama_index)** · `SDK` — 为智能体接入文档导入、索引和检索功能。
- **[Mem0](https://github.com/mem0ai/mem0)** · `SDK` — 在后续会话中调用已保存的用户偏好。
- **[Qdrant](https://github.com/qdrant/qdrant)** · `Service` — 提供向量搜索服务，支持按租户、日期等元数据筛选结果。
- **[RAGFlow](https://github.com/infiniflow/ragflow)** · `Web` — 导入文档并查看检索问答所依据的原始资料。

[↑ 目录](#目录)

## 推理与执行

- **[E2B](https://github.com/e2b-dev/E2B)** · `SDK` — 为每个代码执行会话分配一个云端沙箱。
- **[LiteLLM](https://github.com/BerriAI/litellm)** · `Gateway` — 通过共享网关统一转发多个应用的模型调用。
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** · `CLI` — 运行 GGUF 模型，按需调整量化方式和分配给加速硬件的计算量。
- **[Ollama](https://github.com/ollama/ollama)** · `CLI` — 为桌面助手或应用原型启动本地模型服务。
- **[OpenSandbox](https://github.com/opensandbox-group/OpenSandbox)** · `SDK` — 在团队自有的基础设施上管理代码执行沙箱。
- **[SGLang](https://github.com/sgl-project/sglang)** · `Service` — 为大量复用相同提示词前缀的请求提供模型推理服务。
- **[tmux](https://github.com/tmux/tmux)** · `CLI` — 远程连接中断后，重新接入仍在运行的终端任务。
- **[vLLM](https://github.com/vllm-project/vllm)** · `Service` — 将并发的生成请求合并成批次，交给模型服务处理。

[↑ 目录](#目录)

## 评测与追踪

- **[DeepEval](https://github.com/confident-ai/deepeval)** · `Python` — 为模型输出编写断言，与 Python 测试一起运行。
- **[Langfuse](https://github.com/langfuse/langfuse)** · `Web` — 追踪失败的运行，查看模型调用、工具执行步骤、延迟和费用。
- **[Phoenix](https://github.com/arize-ai/phoenix)** · `Web` — 查看 OpenTelemetry 调用链，逐个评估流程中的执行片段。
- **[Promptfoo](https://github.com/promptfoo/promptfoo)** · `CLI` — 对不同提示词和模型运行回归测试。
- **[Ragas](https://github.com/vibrantlabsai/ragas)** · `Python` — 评估检索质量以及回答对所给上下文的利用程度。

[↑ 目录](#目录)

## 语音与多媒体

- **[ComfyUI](https://github.com/Comfy-Org/ComfyUI)** · `Web` — 通过节点搭建可重复运行的图像生成和编辑工作流。
- **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** · `Python` — 通过 CTranslate2 运行 Whisper 模型，并按需设置计算精度。
- **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** · `CLI` — 剪辑音视频，并转换为后续工具支持的格式。
- **[LiveKit Agents](https://github.com/LiveKit/agents)** · `SDK` — 让实时语音智能体与音视频房间中的参与者对话。
- **[Pipecat](https://github.com/pipecat-ai/pipecat)** · `Python` — 以流式方式串联语音识别、模型处理和音频播放。
- **[Remotion](https://github.com/remotion-dev/remotion)** · `React` — 结合数据和 React 组件，按指定参数渲染视频。
- **[Whisper](https://github.com/openai/whisper)** · `Python` — 将录音转写成文字，再交给研究助手处理。

[↑ 目录](#目录)

---

[Agent 入口](../../agent.json) · [JSON 目录](https://polyworldmodel.github.io/AwesomeAgentTools/catalog.zh-CN.json) · [参与贡献](CONTRIBUTING.zh-CN.md)
