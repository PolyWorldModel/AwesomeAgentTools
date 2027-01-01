[![Awesome Agent Tools — 2026 edition](site/cover.svg)](https://polyworldmodel.github.io/AwesomeAgentTools/)

**English** · [简体中文](docs/i18n/README.zh-CN.md) · [日本語](docs/i18n/README.ja.md) · [한국어](docs/i18n/README.ko.md) · [Discord](https://discord.gg/3MFVmUaV7B)

Tell your agent what you need. It can choose from **111 tools across 13 categories**.

**Search the directory**　[https://polyworldmodel.github.io/AwesomeAgentTools/](https://polyworldmodel.github.io/AwesomeAgentTools/#index)

## Four tasks to try

| Task · find tools | Example result |
| --- | --- |
| [Plan a trip](https://polyworldmodel.github.io/AwesomeAgentTools/?task=trip#index) · Turn flight and hotel emails into an itinerary. | 09:30 flight from Shanghai to Shenzhen, 15:00 hotel check-in. |
| [Clip a video](https://polyworldmodel.github.io/AwesomeAgentTools/?task=video#index) · Cut a 30-second highlight from an interview and add Chinese subtitles. | A 30-second clip with Chinese subtitles and a complete exchange. |
| [Analyze orders](https://polyworldmodel.github.io/AwesomeAgentTools/?task=orders#index) · Combine orders from multiple stores and compare sales channels. | Orders fell by 100 this week. Livestream sales accounted for 90 of the drop. |
| [Debug a website](https://polyworldmodel.github.io/AwesomeAgentTools/?task=web#index) · Find out why the submit button appears unresponsive. | The click fired. The server returned HTTP 500. |

## How to use it

Send the message and repository link below to Codex or Claude Code.

> Get familiar with this repository. When I give you a task, start with the tools you already have. If something is missing, find the right tool here and carry on with the task.
>
> [https://github.com/PolyWorldModel/AwesomeAgentTools](https://github.com/PolyWorldModel/AwesomeAgentTools)

Send a task above along with the files it needs. Try attaching two weeks of orders and asking which channel lost the most orders.

Tools may require installation or account access. If your agent forgets this directory in a new chat, send the link again.

## Contents

- [Choose by task](#choose-by-task)
- **Build** · [Coding agents](#coding-agents) · [Personal agents](#personal-agents) · [Software delivery](#software-delivery) · [Agent frameworks](#agent-frameworks)
- **Connect** · [Browsers and devices](#browsers-and-devices) · [Search and research](#search-and-research) · [MCP and app integrations](#mcp-and-app-integrations) · [Workflow automation](#workflow-automation)
- **Retrieve** · [Documents and data](#documents-and-data) · [Retrieval and memory](#retrieval-and-memory)
- **Run** · [Inference and execution](#inference-and-execution) · [Evaluation and tracing](#evaluation-and-tracing) · [Voice and media](#voice-and-media)
- **Stack** · [Libraries, infrastructure and devices (53)](STACK.md)

## Choose by task

| Task | Start here | Also consider |
| --- | --- | --- |
| Read a paper | [MinerU](https://github.com/opendatalab/MinerU) for equations and tables in a PDF | [arXiv MCP](https://github.com/blazickjp/arxiv-mcp-server) for sections from the original LaTeX |
| Browse the web | [Jina Reader](https://github.com/Jina-ai/reader) for text from one URL | [Agent Browser](https://github.com/vercel-labs/agent-browser) for clicks and form interactions |
| Connect an app | [Composio](https://github.com/ComposioHQ/composio) for existing connectors | [FastMCP](https://github.com/PrefectHQ/fastmcp) for your own Python functions |
| Remember context | [Mem0](https://github.com/mem0ai/mem0) for user preferences | [Graphiti](https://github.com/getzep/graphiti) for relationships that change over time |
| Run generated code | [E2B](https://github.com/e2b-dev/E2B) for managed sandboxes | [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) for self-hosted sandboxes |
| Diagnose an agent run | [Langfuse](https://github.com/langfuse/langfuse) for a trace of one run | [Promptfoo](https://github.com/promptfoo/promptfoo) for a repeatable regression test |

## Coding agents

- **[Aider](https://github.com/Aider-AI/aider)** · `CLI` — Pair with a model on a selected set of files and track changes through Git.
- **[Antigravity CLI](https://github.com/google-antigravity/antigravity-cli)** · `CLI` — Run Google’s coding agent in a terminal or over SSH.
- **[Claude Code](https://github.com/anthropics/claude-code)** · `CLI` — Explore a codebase, edit related files and run project checks in one session.
- **[Cline](https://github.com/cline/cline)** · `IDE` — Inspect an agent's file edits and commands alongside the code in your editor.
- **[Codex CLI](https://github.com/openai/codex)** · `CLI` — Delegate a repository change from the terminal and review the resulting diff.
- **[GitHub Copilot CLI](https://github.com/GitHub/copilot-cli)** · `CLI` — Use Copilot to navigate a repository and run shell commands.
- **[Kimi Code CLI](https://github.com/MoonshotAI/kimi-code)** · `CLI` — Edit code with Kimi and use shell output to guide the next change.
- **[OpenCode](https://github.com/anomalyco/opencode)** · `CLI` — Switch between planning and editing with your preferred model provider.
- **[Pi](https://github.com/earendil-works/pi)** · `CLI` — Customize a minimal coding agent with extensions and a terminal interface.
- **[Qwen Code](https://github.com/QwenLM/qwen-code)** · `CLI` — Use Qwen to work on code in a terminal or editor.
- **[T3 Code](https://github.com/pingdotgg/t3code)** · `App` — Start a coding session on your machine and follow it from another device.
- **[Zed](https://github.com/zed-industries/zed)** · `IDE` — Work with agents inside a collaborative editor that supports external agents.

[↑ Contents](#contents)

## Personal agents

- **[Agent Zero](https://github.com/agent0ai/agent-zero)** · `App` — Run an agent in a Linux workspace and take over when needed.
- **[goose](https://github.com/aaif-goose/goose)** · `App` — Combine a local assistant with extensions for files, research and routine work.
- **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** · `CLI` — Carry skills and context between sessions and schedule recurring tasks.
- **[LobeHub](https://github.com/lobehub/lobehub)** · `Web` — Organize assistants and knowledge into a shared workspace.
- **[Open WebUI](https://github.com/open-webui/open-webui)** · `Web` — Give a team a browser interface to models and document collections.
- **[OpenClaw](https://github.com/openclaw/openclaw)** · `App` — Reach a personal assistant through the messaging channels you already use.

[↑ Contents](#contents)

## Software delivery

- **[Anthropic Skills](https://github.com/anthropics/skills)** · `Skills` — Package instructions and examples for tasks an agent repeats.
- **[Beads](https://github.com/gastownhall/beads)** · `CLI` — Keep dependencies and unfinished work across coding sessions in an issue graph.
- **[Dagger](https://github.com/dagger/dagger)** · `SDK` — Run the same build and test pipeline locally and in CI.
- **[GitHub CLI](https://github.com/cli/cli)** · `CLI` — Return issues, pull requests and CI results as JSON to a shell-based agent.
- **[GitHub MCP Server](https://github.com/github/github-mcp-server)** · `MCP` — Connect an MCP client to GitHub issues, pull requests and repository files.
- **[mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)** · `Python` — Study or customize a small issue-solving loop driven by shell commands.
- **[OpenHands](https://github.com/OpenHands/OpenHands)** · `App` — Give an issue to a development agent working in a separate workspace.
- **[Ruff](https://github.com/astral-sh/ruff)** · `CLI` — Lint and format Python changes before review.
- **[Superpowers](https://github.com/obra/superpowers)** · `Skills` — Guide a coding agent through specification, planning, tests and review.
- **[Symphony](https://github.com/openai/symphony)** · `Service` — Turn issue tracker work into separate agent runs with per-task workspaces.
- **[UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** · `Skills` — Give a coding assistant design guidance for web and mobile interfaces.

[↑ Contents](#contents)

## Agent frameworks

- **[Agno](https://github.com/agno-agi/agno)** · `Python` — Build teams of agents with shared knowledge and persistent session state.
- **[AI SDK](https://github.com/vercel/ai)** · `TypeScript` — Stream model output and tool interactions into a web application.
- **[Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python)** · `Python` — Embed Claude Code's tool loop inside a Python application.
- **[CrewAI](https://github.com/crewAIInc/crewAI)** · `Python` — Assign work to agents with distinct roles and coordinate their tasks.
- **[Deep Agents](https://github.com/langchain-ai/deepagents)** · `SDK` — Build agents with a planner, file tools and subagents.
- **[DSPy](https://github.com/stanfordnlp/dspy)** · `Python` — Optimize a multi-step language program against examples and a metric.
- **[Google ADK](https://github.com/google/adk-python)** · `Python` — Build and evaluate agents that call tools and delegate tasks.
- **[LangChain](https://github.com/langchain-ai/langchain)** · `SDK` — Combine models and tools from different providers in an agent loop.
- **[LangGraph](https://github.com/langchain-ai/langgraph)** · `SDK` — Pause a stateful workflow for approval and resume it from a checkpoint.
- **[Mastra](https://github.com/mastra-ai/mastra)** · `TypeScript` — Combine agents, workflows and memory in a TypeScript service.
- **[OpenAI Agents SDK](https://github.com/openai/openai-agents-python)** · `Python` — Coordinate tools, handoffs and guardrails while tracing a run.
- **[Pydantic AI](https://github.com/pydantic/pydantic-ai)** · `Python` — Validate an agent's output against typed Python models before using it downstream.
- **[smolagents](https://github.com/huggingface/smolagents)** · `Python` — Experiment with agents that express their actions as short code snippets.

[↑ Contents](#contents)

## Browsers and devices

- **[Agent Browser](https://github.com/vercel-labs/agent-browser)** · `CLI` — Navigate pages from a shell using snapshots and element references.
- **[Agent Device](https://github.com/callstack/agent-device)** · `CLI` — Inspect a mobile app and replay interactions on a device or simulator.
- **[Browser Use](https://github.com/browser-use/browser-use)** · `Python` — Turn a task description into a sequence of browser actions.
- **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)** · `MCP` — Inspect console output, network requests and performance while debugging Chrome.
- **[Ego Lite](https://github.com/citrolabs/ego-lite)** · `Browser` — Work with an agent in a signed-in browser tab.
- **[Playwright MCP](https://github.com/microsoft/playwright-mcp)** · `MCP` — Give an MCP client browser actions based on page accessibility snapshots.
- **[Stagehand](https://github.com/browserbase/stagehand)** · `SDK` — Mix scripted browser steps with natural-language actions and typed extraction.

[↑ Contents](#contents)

## Search and research

- **[arXiv MCP](https://github.com/blazickjp/arxiv-mcp-server)** · `MCP` — Find papers and read specific LaTeX sections when the source is available.
- **[Brave Search MCP](https://github.com/brave/brave-search-mcp-server)** · `MCP` — Search the web, news and local results with a Brave API account.
- **[Context7](https://github.com/upstash/context7)** · `MCP` — Look up library documentation and examples for a specific dependency.
- **[Crawl4AI](https://github.com/unclecode/crawl4ai)** · `Python` — Control crawling and extraction in Python for a custom document pipeline.
- **[Firecrawl](https://github.com/firecrawl/firecrawl)** · `API` — Turn a site into Markdown or structured records for an ingestion pipeline.
- **[Jina Reader](https://github.com/Jina-ai/reader)** · `API` — Turn a public URL into readable text for an agent.
- **[SearXNG](https://github.com/searxng/searxng)** · `Service` — Host a metasearch endpoint that combines results from multiple engines.
- **[Tavily MCP](https://github.com/Tavily-AI/tavily-mcp)** · `MCP` — Combine a web query with follow-up extraction from selected results.
- **[Zotero MCP](https://github.com/54yyyu/zotero-mcp)** · `MCP` — Search papers and work with annotations in your existing Zotero library.

[↑ Contents](#contents)

## MCP and app integrations

- **[Composio](https://github.com/ComposioHQ/composio)** · `SDK` — Connect each user’s agent to their own app accounts.
- **[FastMCP](https://github.com/PrefectHQ/fastmcp)** · `Python` — Expose Python functions as tools or build a client for an existing server.
- **[Google Workspace MCP](https://github.com/taylorwilsdon/google_workspace_mcp)** · `MCP` — Search Gmail, check calendars and read files in Google Drive.
- **[Himalaya](https://github.com/pimalaya/himalaya)** · `CLI` — Filter email from the terminal and pass JSON results to an agent.
- **[iMCP](https://github.com/mattt/iMCP)** · `macOS` — Make selected Apple apps available to a compatible assistant on your Mac.
- **[Lark CLI](https://github.com/larksuite/cli)** · `CLI` — Work with Feishu or Lark documents, messages and calendars from a script.
- **[MCP Inspector](https://github.com/modelcontextprotocol/inspector)** · `Web` — List tools and inspect requests and responses while developing a server.
- **[MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox)** · `MCP` — Expose predefined database queries as tools for agents.
- **[mcporter](https://github.com/openclaw/mcporter)** · `CLI` — Call MCP tools from a shell or generate a typed client for a script.
- **[Microsoft 365 MCP](https://github.com/Softeria/ms-365-mcp-server)** · `MCP` — Connect a client to Outlook and other Microsoft Graph services.
- **[Obsidian MCP](https://github.com/MarkusPfundstein/mcp-obsidian)** · `MCP` — Search and update a vault through Obsidian's Local REST API plugin.

[↑ Contents](#contents)

## Workflow automation

- **[Activepieces](https://github.com/activepieces/activepieces)** · `Web` — Connect app triggers and actions in a visual workflow.
- **[Dify](https://github.com/langgenius/dify)** · `Web` — Build a knowledge-backed assistant and publish its workflow as an API.
- **[n8n](https://github.com/n8n-io/n8n)** · `Web` — Connect triggers, app actions and agent steps in a visual workflow.
- **[ntfy](https://github.com/binwiederhier/ntfy)** · `HTTP` — Send a completion or failure notification to a subscribed device.
- **[Prefect](https://github.com/PrefectHQ/prefect)** · `Python` — Schedule Python data tasks and inspect failures and retries.
- **[Temporal](https://github.com/temporalio/temporal)** · `SDK` — Resume a durable workflow after a worker restarts or a long wait.
- **[Windmill](https://github.com/Windmill-Labs/windmill)** · `Web` — Turn scripts into scheduled jobs and internal tools with forms.

[↑ Contents](#contents)

## Documents and data

- **[Docling](https://github.com/docling-project/docling)** · `Python` — Preserve document layout when splitting text for retrieval.
- **[DuckDB](https://github.com/duckdb/duckdb)** · `SQL` — Query local CSV and Parquet files without provisioning a database server.
- **[MarkItDown](https://github.com/microsoft/markitdown)** · `Python` — Convert Office files and PDFs to Markdown.
- **[MinerU](https://github.com/opendatalab/MinerU)** · `CLI` — Extract equations, figures and tables from layout-heavy research papers.
- **[Pandoc](https://github.com/jgm/pandoc)** · `CLI` — Export an agent's Markdown draft to Word, HTML or another delivery format.
- **[Unstructured](https://github.com/Unstructured-IO/unstructured)** · `Python` — Partition varied file formats into elements before indexing them.

[↑ Contents](#contents)

## Retrieval and memory

- **[Chroma](https://github.com/chroma-core/chroma)** · `SDK` — Create and query embedding collections from application code.
- **[Graphiti](https://github.com/getzep/graphiti)** · `Python` — Track how facts and relationships change over time.
- **[Haystack](https://github.com/deepset-ai/haystack)** · `Python` — Build a retrieval pipeline with explicit search and ranking components.
- **[Letta](https://github.com/letta-ai/letta)** · `SDK` — Keep agent state and editable memory blocks across conversations.
- **[LightRAG](https://github.com/HKUDS/LightRAG)** · `Python` — Explore retrieval that combines entity relationships with text matching.
- **[LlamaIndex](https://github.com/run-llama/llama_index)** · `SDK` — Connect document ingestion, indexing and retrieval to an agent.
- **[Mem0](https://github.com/mem0ai/mem0)** · `SDK` — Recall user preferences across sessions.
- **[Qdrant](https://github.com/qdrant/qdrant)** · `Service` — Serve vector search with filters over metadata such as tenant or date.
- **[RAGFlow](https://github.com/infiniflow/ragflow)** · `Web` — Ingest documents and inspect the source material behind retrieved answers.

[↑ Contents](#contents)

## Inference and execution

- **[E2B](https://github.com/e2b-dev/E2B)** · `SDK` — Provision a cloud sandbox for each code execution session.
- **[LiteLLM](https://github.com/BerriAI/litellm)** · `Gateway` — Route calls from several applications through a shared model gateway.
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** · `CLI` — Run GGUF models with control over quantization and hardware offload.
- **[Ollama](https://github.com/ollama/ollama)** · `CLI` — Start a local model endpoint for a desktop assistant or prototype.
- **[OpenSandbox](https://github.com/opensandbox-group/OpenSandbox)** · `SDK` — Manage execution sandboxes on infrastructure your team operates.
- **[SGLang](https://github.com/sgl-project/sglang)** · `Service` — Serve models for workloads that reuse substantial prompt prefixes.
- **[tmux](https://github.com/tmux/tmux)** · `CLI` — Reconnect to a terminal job after a remote session disconnects.
- **[vLLM](https://github.com/vllm-project/vllm)** · `Service` — Batch concurrent generation requests behind a model serving endpoint.

[↑ Contents](#contents)

## Evaluation and tracing

- **[DeepEval](https://github.com/confident-ai/deepeval)** · `Python` — Write assertions for model outputs and run them alongside Python tests.
- **[Langfuse](https://github.com/langfuse/langfuse)** · `Web` — Follow a failed run across model calls, tool steps, latency and cost.
- **[Phoenix](https://github.com/arize-ai/phoenix)** · `Web` — Inspect OpenTelemetry traces and evaluate individual spans in a pipeline.
- **[Promptfoo](https://github.com/promptfoo/promptfoo)** · `CLI` — Run regression tests across prompts and models.
- **[Ragas](https://github.com/vibrantlabsai/ragas)** · `Python` — Score retrieval quality and how well answers use their supplied context.

[↑ Contents](#contents)

## Voice and media

- **[ComfyUI](https://github.com/Comfy-Org/ComfyUI)** · `Web` — Build a repeatable node-based workflow for image generation and editing.
- **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** · `Python` — Run Whisper models through CTranslate2 with configurable compute precision.
- **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** · `CLI` — Trim and convert recordings into formats accepted by downstream tools.
- **[LiveKit Agents](https://github.com/LiveKit/agents)** · `SDK` — Connect a real-time voice agent to participants in a media room.
- **[Pipecat](https://github.com/pipecat-ai/pipecat)** · `Python` — Compose speech recognition, model and playback stages in a streaming pipeline.
- **[Remotion](https://github.com/remotion-dev/remotion)** · `React` — Render a parameterized video from data and React components.
- **[Whisper](https://github.com/openai/whisper)** · `Python` — Transcribe a recording before passing the text to a research agent.

[↑ Contents](#contents)

---

[For agents](agent.json) · [JSON catalog](catalog.json) · [Contribute](CONTRIBUTING.md)
