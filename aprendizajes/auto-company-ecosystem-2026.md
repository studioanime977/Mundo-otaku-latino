# Auto-Company & Ecosystem IA Autónoma 2026 — Investigación Completa

> **Fecha**: 2026-07-22  
> **Fuente**: Investigación sistemática de 30+ repos GitHub, docs oficiales, artículos técnicos  
> **Estado**: ✅ Completo — listo para integración en Open IA

---

## 📋 RESUMEN EJECUTIVO

Este documento consolida la investigación de **30+ proyectos open-source** que forman el ecosistema de IA autónoma 2026. Cada herramienta está clasificada, con su repo oficial, capacidades clave, y **cómo integrarla a Open IA** (MCP, agents, skills, commands).

---

## 🏢 1. AUTO-COMPANY — Empresa Autónoma 24/7

| Campo | Detalle |
|-------|---------|
| **Repo** | `MaxMiksa/Auto-Company` (2,036★) / `NikitaDmitrieff/auto-co-meta` (Auto-Co) |
| **Desarrollador** | Max (Carnegie Mellon) |
| **Arquitectura** | 14 agentes expertos + memoria compartida (`consensus.md`) + 30+ skills reutilizables |
| **Agentes** | CEO (Bezos), CTO (Vogels), CFO (Campbell), Munger (Crítico), Research (Thompson), Product, UI, Eng (DHH), QA (Bach), DevOps, Marketing (Godin), Sales, Ops, Interaction (IX) |
| **Workflows** | 6 estándar: New Product Eval, Feature Dev, Product Launch, Pricing, Weekly Review, Opportunity Discovery |
| **Stack** | Bash + Claude Code / Codex CLI + `memories/consensus.md` como baton de relevo |
| **Plataformas** | macOS (launchd), Windows/WSL (PowerShell daemon), Linux (systemd --user) |
| **Dashboard** | Local web dashboard tiempo real |
| **Licencia** | MIT |
| **Coste/ciclo** | ~$0.34–$1.93 (Claude API) |

### Integración Open IA
- **MCP Server**: Crear `auto-company-mcp` que exponga: `start_cycle`, `get_consensus`, `get_agents_status`, `steer_direction`
- **Agent**: `@auto-company` — lanza ciclos, lee consensus.md, inyecta dirección
- **Command**: `/auto-company` — quick start/stop/status
- **Skill**: `auto-company-loop` — patrón de loop autónomo con convergencia

---

## 🌐 2. AGENT ROUTER — Gateway Unificado Multi-Modelo

| Campo | Detalle |
|-------|---------|
| **URL** | `agentrouter.org` / `docs.agentrouter.org` |
| **Modelos** | 500+ modelos, 271+ proveedores, 90+ gratis |
| **Gateway** | OpenAI-compatible: `https://agentrouter.org/v1` |
| **Credits** | $200 gratis por referral (`aff=ej6E`) |
| **Modelos clave** | `claude-sonnet-4-5-20250929`, `gpt-5`, `glm-4.5`, `deepseek` |
| **Integración** | `ANTHROPIC_BASE_URL=https://agentrouter.org`, `ANTHROPIC_API_KEY=<token>` |
| **CLI support** | Claude Code, Codex, Gemini CLI, Roo Code, Kilo Code, Cline, OpenClaw, Hermes, Pi |
| **SDK** | Python (`pip install agentrouter`), Node.js |

### Integración Open IA
- **Config por defecto**: Usar AgentRouter como proveedor principal en `opencode.jsonc`
- **Model routing**: `/model-route` command → selecciona óptimo por tarea
- **Fallback chain**: AgentRouter → OpenRouter → Groq → Local (Ollama)
- **Cost tracking**: Dashboard AgentRouter + logging local

---

## 🖼️ 3. IMG2THREEJS — Imagen → Three.js Procedural

| Campo | Detalle |
|-------|---------|
| **Repo** | `hoainho/img2threejs` (633★, MIT) |
| **Demo** | `hoainho.github.io/img2threejs-showcase/` |
| **HuggingFace** | `Yosun/img2three` (space) |
| **Output** | TypeScript Three.js limpio, animation-ready, sin meshes pesados |
| **Pipeline** | Imagen → Análisis + Spec → Código procedural → Quality gates → Validación visual |
| **Tokens/objeto** | ~80k–180k |
| **Uso** | `pip install img2threejs` o CLI |

### Integración Open IA
- **MCP Tool**: `img2threejs.generate(image_url, options)`
- **Agent**: `@img2threejs` — convierte assets 2D a 3D web-ready
- **Command**: `/img2threejs <image>` → genera Three.js scene
- **Skill**: `asset-3d-pipeline` — batch processing para catálogos

---

## 📱 4. POSTIZ — Social Media Manager Open Source

| Campo | Detalle |
|-------|---------|
| **Repo** | `gitroomhq/postiz-app` (33.6k★, AGPL-3.0) |
| **Web** | `postiz.com` / `docs.postiz.com` |
| **Stack** | NX Monorepo, NextJS, NestJS, Prisma/PostgreSQL, Redis, Temporal |
| **Plataformas** | 30+: X, Instagram, LinkedIn, TikTok, YouTube, Facebook, Threads, Bluesky, Mastodon, Pinterest, Discord, Slack, Reddit |
| **AI** | Generación copy, visuales (Canva-like editor), analytics |
| **Self-host** | Docker Compose (~2GB RAM, VPS $5/mo) |
| **API** | REST + Node SDK + N8N custom node + Make/Zapier |
| **Licencia** | AGPL-3.0 (copyleft para SaaS) |

### Integración Open IA
- **MCP Server**: `postiz` — `schedule_post`, `get_analytics`, `generate_content`, `manage_clients`
- **Agent**: `@postiz` — gestiona calendarios, crea campañas, reportes
- **Command**: `/postiz <action>` — quick schedule/analytics
- **Skill**: `social-media-automation` — workflows n8n/Make integrados

---

## 🧠 5. LIGHTRAG — Graph RAG Producción

| Campo | Detalle |
|-------|---------|
| **Repo** | `HKUDS/LightRAG` (37.4k★, MIT, EMNLP 2025) |
| **PyPI** | `pip install lightrag-hku` |
| **Docker** | `ghcr.io/hkuds/lightrag` (signed, Cosign) |
| **Arquitectura** | Dual-layer: Knowledge Graph + Vector Embeddings |
| **Storage** | Neo4j, MongoDB, PostgreSQL, OpenSearch, NetworkX, ArangoDB |
| **Chunking** | Fix, Recursive, Vector, Paragraph |
| **Features** | Incremental updates, Document deletion, Reranker, RAGAS eval, Langfuse tracing |
| **Offline** | Funciona con Ollama 100% local |
| **Web UI** | Incluida en Docker |

### Integración Open IA
- **MCP Server**: `lightrag` — `insert_document`, `query`, `delete_document`, `get_graph`
- **Agent**: `@knowledge-graph` (ya existe) → migrar a LightRAG backend
- **Command**: `/lightrag <query>` — RAG con grafo
- **Skill**: `graph-rag-pipeline` — ingestión + consulta dual

---

## 🐜 6. LING 2.6-1T — Ant Group Trillion-Param MoE

| Campo | Detalle |
|-------|---------|
| **Org** | `inclusionAI` (Ant Group AGI division) |
| **Modelos** | `Ling-2.6-1T` (1T params, 63B activos, 1M ctx) · `Ling-2.6-flash` (104B, 7.4B activos) |
| **Licencia** | MIT — comercial libre |
| **HuggingFace** | `inclusionAI/Ling-2.6-1T` · `inclusionAI/Ling-2.6-flash` |
| **OpenRouter** | `inclusionai/ling-2.6-1t` (gratis en Kilo Code) |
| **Arquitectura** | MoE + Hybrid MLA + Linear Attention |
| **Benchmarks** | SWE-bench Verified 72.2%, AIME26 87.4%, PinchBench 87.4%, BFCL-V4 70.6%, TAU2-Bench 78.36% |
| **Agent frameworks** | Compatible: Claude Code, OpenCode, OpenClaw |
| **Coste** | ~1/4 de modelos comparables (fast thinking, no CoT verbose) |

### Integración Open IA
- **Model routing**: Añadir a AgentRouter/OpenRouter como `ling-2.6-1t` y `ling-2.6-flash`
- **Default para agents**: Usar `ling-2.6-flash` para tareas rápidas, `ling-2.6-1t` para coding complejo
- **Local**: Ollama support en desarrollo (weights MIT)

---

## 🌐 7. BROWSEROS — Navegador Agéntico Nativo

| Campo | Detalle |
|-------|---------|
| **Repo** | `browseros-ai/BrowserOS` (10k★, AGPL-3.0) |
| **Web** | `browseros.com` / `docs.browseros.com` |
| **YC** | S24 batch |
| **Core** | Chromium fork + Agent platform (Rust/TS/Go) |
| **MCP** | 53+ tools built-in, server preinstalado |
| **Providers** | 13+ (Kimi K2.5, Claude Opus 4.6, Gemini 3, Ollama, LM Studio) |
| **Integraciones** | 40+ via MCP: Gmail, Slack, Notion, Calendar, GitHub, Linear, Figma, Jira |
| **Interfaces** | Side panel chat, Split view, Scheduled tasks, Visual workflow builder |
| **Cowork** | Browser automation + local file ops en una sesión |
| **SOUL.md** | Personality system en markdown |

### Integración Open IA
- **MCP Server**: `browseros` — controla navegador desde Claude Code, Gemini CLI, Codex
- **Agent**: `@browseros` — automatiza workflows web complejos
- **Command**: `/browseros <task>` — quick web automation
- **Skill**: `web-automation-pipeline` — scheduled tasks, visual workflows

---

## 🛠️ 8. HERRAMIENTAS FUNDAMENTALES (9 Repos que Reemplazan SaaS Caros)

| Herramienta | Repo | Qué Reemplaza |
|-------------|------|---------------|
| **yt-dlp** | `yt-dlp/yt-dlp` | Descarga videos 1000+ sitios |
| **Ollama** | `ollama/ollama` | Llama, Qwen, DeepSeek, Gemma local |
| **Fooocus** | `lllyasviel/Fooocus` | AI images ilimitados local |
| **Whisper** | `openai/whisper` | Transcripción 90+ idiomas offline |
| **Plausible** | `plausible/analytics` | Google Analytics privacy-first |
| **AppFlowy** | `AppFlowy-IO/AppFlowy` | Notion open source |
| **Penpot** | `penpot/penpot` | Figma sin suscripción |
| **n8n** | `n8n-io/n8n` | Workflows AI 400+ integraciones |
| **Cal.com** | `calcom/cal.com` | Calendly open source |

---

## 🔧 OTROS PROYECTOS CLAVE INVESTIGADOS

### Loop Engineering
- **Repo**: `cobusgreyling/loop-engineering` (9k★) — Patrones, starters, CLI tools para loop engineering con AI coding agents
- **Filosofía**: "Don't prompt agents. Design loops that prompt agents."

### VoidAccess
- **Repo**: `KatrielMoses/voidaccess` (334★) — Self-hosted dark web OSINT platform, 13-step pipeline

### Openship
- **Repo**: `oblien/openship` (6.3k★) — Self-hosted deployment platform con CI/CD built-in

### Digital Marketing Pro
- **Repo**: `indranilbanerjee/digital-marketing-pro` (368★) — 158 skills, 25 specialist agents, EU AI Act ready

### NetWatch / SysWatch
- **Repo**: `matthart1983/netwatch` (2.2k★) — Real-time network diagnostics TUI, TLS 1.3 decrypt, JA4 fingerprinting
- **Repo**: `matthart1983/syswatch` (695★) — Single-host system diagnostics TUI (12 tabs)

### Trippy
- **Repo**: `fujiapple852/trippy` (6.9k★) — Combina traceroute + ping, TUI, multi-platform

---

## 🎯 PRIORIDAD DE IMPLEMENTACIÓN

| Fase | Qué | Por Qué |
|------|-----|---------|
| **1** | AgentRouter + Model Routing | Base para todo — unifica 500+ modelos |
| **2** | LightRAG MCP Server | Upgrade knowledge graph a producción |
| **3** | Auto-Company Loop | Autonomía real 24/7 |
| **4** | BrowserOS MCP | Web automation nativa |
| **5** | Postiz MCP | Social media automation |
| **6** | img2threejs | Asset pipeline 2D→3D |
| **7** | Ling 2.6 | Modelo coste-eficiente para agents |
| **8** | 9 Fundamental Tools | Base tooling local (Ollama, Fooocus, Whisper, n8n, etc.) |

---

## 🔗 REFERENCIAS A REPOS OFICIALES

```
Auto-Company:      https://github.com/MaxMiksa/Auto-Company
Auto-Co:           https://github.com/NikitaDmitrieff/auto-co-meta
AgentRouter:       https://agentrouter.org / https://docs.agentrouter.org
img2threejs:       https://github.com/hoainho/img2threejs
Postiz:            https://github.com/gitroomhq/postiz-app
LightRAG:          https://github.com/HKUDS/LightRAG
Ling:              https://developer.ant-ling.com / https://huggingface.co/inclusionAI
BrowserOS:         https://github.com/browseros-ai/BrowserOS
VoidAccess:        https://github.com/KatrielMoses/voidaccess
Openship:          https://github.com/oblien/openship
Digital Mkt Pro:   https://github.com/indranilbanerjee/digital-marketing-pro
Loop Engineering:  https://github.com/cobusgreyling/loop-engineering
NetWatch:          https://github.com/matthart1983/netwatch
Trippy:            https://github.com/fujiapple852/trippy
```

---

*Documento generado por Open IA v2.0 — Auto-learn pipeline*  
*Última actualización: 2026-07-22*