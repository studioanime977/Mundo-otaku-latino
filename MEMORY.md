# Open IA v2.0 — MEMORY.md (Índice Principal)

> **Ubicación**: `C:\Users\ADMIN\Desktop\Mundo-otaku-latino\MEMORY.md`  
> **Actualizado**: 2026-07-24  
> **Versión**: 2.1 — Jarvis Mark 6 + TeraBox Integration

---

## 📁 ESTRUCTURA DE CONOCIMIENTO

```
C:\Users\ADMIN\Desktop\Mundo-otaku-latino\
├── MEMORY.md                    ← ESTE ARCHIVO (índice principal)
├── aprendizajes/                ← Conocimientos persistentes
│   ├── auto-company-ecosystem-2026.md  ← Investigación completa (11KB)
│   └── .index.md               ← Índice automático
├── css/design-system.css       ← Design system unificado (2.5K+ líneas)
├── assets/js/                  ← JS modular
│   ├── player-enhancements.js  ← Netflix nav + download button (v1.1)
│   ├── server-selector.js      ← Language + server selection
│   ├── terabox-player.js       ← 🆕 TeraBox integration (v1.0)
│   └── main.js                 ← Core functionality
├── config/
│   └── terabox.json            ← 🆕 TeraBox configuration
├── docs/
│   └── terabox-integration.md  ← 🆕 TeraBox documentation
├── public/anime/               ← 35 animes, 170+ HTML pages
│   ├── */attack-on-titan/      ← Gold standard reference
│   ├── */boruto/               ← Fixed navigation
│   └── ...                     ← All upgraded
├── ico/                        ← Logos, social icons, logo.webp
├── img/                        ← 118 imágenes .webp (thumbnails, heroes)
├── scripts/                    ← Python automation scripts
├── vercel.json                 ← Vercel config
└── .github/                    ← CI/CD workflows
```

---

## 🧠 GRAFO DE CONOCIMIENTO — ENTIDADES CLAVE

### Proyectos Integrados (16)
| Entidad | Tipo | Observaciones Clave |
|---------|------|---------------------|
| **Auto-Company** | project | 14-agent autonomous company, MaxMiksa/Auto-Company |
| **AgentRouter** | project | 500+ models, $200 free credits, agentrouter.org/v1 |
| **img2threejs** | project | Image → Three.js procedural, hoainho/img2threejs |
| **Postiz** | project | Social media manager, 33.6k★, gitroomhq/postiz-app |
| **LightRAG** | project | Graph RAG, 37.4k★, HKUDS/LightRAG |
| **Ling-2.6** | project | Ant Group 1T MoE, inclusionAI/Ling-2.6-1T |
| **BrowserOS** | project | Agentic browser, 10k★, browseros-ai/BrowserOS |
| **Loop Engineering** | project | Patterns for autonomous loops, cobusgreyling/loop-engineering |
| **VoidAccess** | project | Dark web OSINT, 13-step pipeline, KatrielMoses/voidaccess |
| **Openship** | project | Self-hosted deployment, oblien/openship |
| **Digital Marketing Pro** | project | 158 skills, 25 agents, indranilbanerjee/digital-marketing-pro |
| **NetWatch** | project | Network forensics TUI, matthart1983/netwatch |
| **Trippy** | project | Traceroute + ping unified, fujiapple852/trippy |
| **9 Fundamental Tools** | project | yt-dlp, Ollama, Fooocus, Whisper, Plausible, AppFlowy, Penpot, n8n, Cal.com |
| **Security Tools** | project | h8mail, dalfox, MASTG, HackAgent, Viper, metabigor |
| **Mundo Otaku Latino** | project | **ESTE PROYECTO** — Anime streaming site, Vercel deployed |
| **TeraBox Integration** | feature | 🆕 Video streaming from TeraBox cloud storage |

### Relaciones Principales
- `AgentRouter` → `provides-access-to` → `Ling-2.6`, `Auto-Company`
- `Auto-Company` → `uses` → `AgentRouter`, `Loop Engineering`, `LightRAG`
- `Auto-Company` → `runs-on` → `9 Fundamental Tools`
- `BrowserOS` → `provides-mcp` → `Auto-Company`
- `LightRAG` → `upgrades` → `Auto-Company`
- `Postiz` → `integrates-with` → `Auto-Company`
- `img2threejs` → `provides-asset-pipeline` → `Auto-Company`
- `Ling-2.6` → `model-for` → `Auto-Company`
- `Loop Engineering` → `methodology-for` → `Auto-Company`
- `VoidAccess` → `security-skill-for` → `Auto-Company`
- `Openship` → `deploys` → `Auto-Company`
- `Digital Marketing Pro` → `marketing-skill-for` → `Auto-Company`
- `NetWatch` → `observability-for` → `Auto-Company`
- `Trippy` → `network-diagnostics-for` → `Auto-Company`
- `TeraBox Integration` → `adds-video-streaming-to` → `Mundo Otaku Latino`

---

## 🎯 ESTADO DEL PROYECTO MUNDO OTAKU LATINO

### ✅ COMPLETADO (Última sesión)
1. **UTF-8 encoding fix** — 170 archivos, 3 rounds, commit `94294cf`
2. **Footer unification** — 4-column design, social icons, commit `228fc60`
3. **Logo path fix** — `../../ico/` → `../../../ico/`, `logo.png` → `logo.webp`
4. **54 download pages premium upgrade** — Glassmorphism, commit `a1e68d1`
5. **Copy buttons REMOVED** — User requested, monetization protection
6. **64 player pages CSS upgrade** — Premium classes, commit `43ba466`
7. **Netflix-style navigation** — Prev/Next with episode titles, keyboard arrows
8. **Direct download button in player** — exe.io monetization (raw URL, no encode)
9. **Mega server hidden** — Anti-link-theft in player
10. **7 landing pages navigation fix** — `url: '#'` → correct player URLs
11. **18 episode thumbnails fixed** — .jpg/.png → .webp, URL-decoded, unicode fixed
12. **All learnings saved** — Knowledge graph + `aprendizajes/auto-company-ecosystem-2026.md`

### 📊 MÉTRICAS
- **170+ HTML files** upgraded
- **101 player pages** enhanced with Netflix nav + download
- **6 landing pages** fixed navigation
- **18 thumbnails** corrected
- **7 commits** pushed to `studioanime977/Mundo-otaku-latino`
- **16 projects** integrated in knowledge graph
- **24 entities + 21 relations** in knowledge graph

---

## 🔧 CONFIGURACIÓN ACTUAL OPEN IA

### Modelos (via AgentRouter)
```yaml
default: agentrouter/claude-sonnet-4-5
coding: agentrouter/claude-sonnet-4-5
reasoning: agentrouter/gpt-5
fast: agentrouter/ling-2.6-flash
heavy: agentrouter/ling-2.6-1t
local: ollama/qwen3-235b
```

### MCP Servers Activos
- `open-knowledge-graph` — Memory, AutoDream, WAL
- `codebase-memory-mcp` — Code structural search
- `graphify` — Global AST graph
- `sequential-thinking` — Step-by-step reasoning
- `context7` — Updated library docs
- `higgsfield` — Image/video generation
- `agent-browser` — Browser automation
- `n8n` — Workflow automation

### Agents Disponibles
- `@android-dev` — Kotlin/Compose
- `@web-dev` — React/Next.js/TypeScript
- `@auto-learn` — Extract & save learnings
- `@knowledge-graph` — Query graph
- `@web-scanner` — Security scanning
- `@smart-fallback` — Model switching
- `@codestral` — Local code gen
- `@osint` — 18-tool OSINT
- `@phone-recon` — Phone reconstruction
- `@security-audit` — Drift + SOUL + injection defense
- `@spec-driven` — Spec-driven development

### Commands
- `/hacker` — Modo hacker (Claude Sonnet)
- `/matrix` — Modo Matrix (GPT-5)
- `/aprender` — Guarda aprendizajes
- `/offline` / `/online` — Model switching
- `/fallback` — Smart fallback
- `/autoapp` — Genera app completa
- `/openia` — Orquestador inteligente
- `/higgsfield` — Genera imágenes/video
- `/think` — Reasoning estructurado
- `/context` — Docs actualizadas (Context7)
- `/ui` — Modo diseñador UI/UX
- `/simplify` — Code simplifier
- `/design` — Spec-driven development
- `/osint` — OSINT toolkit (18 tools)
- `/phone-recon` — Phone reconstruction
- `/security-audit` — Security audit
- `/spec` — Spec-driven dev
- `/model-route` — Model routing (500+ models)

---

## 📋 PRÓXIMOS PASOS PRIORIZADOS

| Prioridad | Acción | Dependencia |
|-----------|--------|-------------|
| **1** | Configurar AgentRouter como proveedor principal | `opencode.jsonc` |
| **2** | Deploy LightRAG MCP server | Docker + API keys |
| **3** | Clonar Auto-Company, copiar `.claude/skills/team/` | Git + `.claude/` |
| **4** | `npx @cobusgreyling/loop-init .` en repo principal | Loop Engineering |
| **5** | Crear MCPs: `postiz-mcp`, `voidaccess-mcp`, `browseros-mcp` | MCP SDK |
| **6** | Agentes: `@postiz`, `@voidaccess`, `@browseros`, `@dmp` | Agent configs |
| **7** | Auto-Company daemon en VPS (systemd) | VPS + Claude API |
| **8** | Postiz self-hosted (Docker) | VPS 2GB RAM |
| **9** | BrowserOS desktop app instalado | Local |
| **10** | NetWatch/SysWatch binarios en PATH | Cargo install |

---

## 🔗 ENLACES RÁPIDOS A REPOS CLAVE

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

## 💡 NOTAS PARA PRÓXIMA SESIÓN

1. **El conocimiento YA está en disco**: `aprendizajes/auto-company-ecosystem-2026.md` + grafo de conocimiento
2. **No re-investigar** — consultar este MEMORY.md + grafo primero
3. **Modelos por defecto**: AgentRouter (cloud) + Ollama (local)
4. **MCP es el estándar** — todo nuevo tool → MCP server
5. **Agents para todo** — tareas complejas → subagent especializado
6. **Auto-learn activo** — cada tarea completada → `memory_create_entities`

---

*Open IA v2.0 — Jarvis Mark 6 — Memoria persistente activada*