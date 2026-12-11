# `skill-ai` — Modular Multi-Domain AI Agent Skills Library

> **10,365 verified AI Agent Skills** across **15 modular sections** — combining **9,033 open-source `SKILL.md` packages** (1,568 with deterministic executable scripts) from **87 upstream repositories** and **1,332 Agensi MCP marketplace listings** (**1,163 Paid** / **169 Free**).  
> Audited for supply-chain safety, deduplicated, and compatible with **Antigravity, Claude Code, Codex, Cursor, Gemini CLI, OpenCode, and GitHub Copilot**.

**مكتبة مهارات ذكاء اصطناعي شاملة ومقسمة إلى 15 قسماً متخصصاً** (للمبرمجين، الأطباء، المهندسين، النجارين، الكهربائيين، مصممي الـ 3D، المونتاج، التعدين والكربتو، التجارة والأمن السيبراني، وتعدد الوكلاء) — مفحوصة أمنياً، خالية من التكرار، وتدعم التنزيل الجزئي لقسم واحد أو مهارة واحدة.

---

## Key Highlights / أبرز المميزات

| Metric | Value | Details |
|---|---:|---|
| **Total Indexed Skills** | **10,365** | Searchable offline via [`catalog.db`](./catalog.db) (SQLite FTS5), [`catalog.json`](./catalog.json), or [`catalog.csv`](./catalog.csv) |
| **Open-Source File Skills (`sections/`)** | **9,033** | Ready-to-install `SKILL.md` directories across 15 domain folders |
| **Skills with Deterministic Scripts** | **1,568** | Bundled Python/Shell/TS calculators, validators, and API fetchers |
| **Agensi MCP Marketplace Index** | **1,332** | **1,163 Paid** + **169 Free** in [`AGENSI_INDEX.md`](./AGENSI_INDEX.md) (loaded on demand; never redistributed) |
| **Upstream Sources Credited** | **87** | Full repository & license attribution in [`SOURCES.md`](./SOURCES.md) |
| **Security-Quarantined Entries** | **114** | Excluded pre-packaging by supply-chain rules in [`SECURITY_AUDIT.md`](./SECURITY_AUDIT.md) |

---

## Repository Structure / هيكل المستودع

```text
skill-ai/
├── README.md                  # You are here (guide, sections, CLI usage)
├── SOURCES.md                 # Full attribution & licenses for all 87 upstream sources
├── AGENSI_INDEX.md            # 1,332 Agensi MCP skills (Paid vs Free, load via get_skill)
├── SECURITY_AUDIT.md          # Report of 114 quarantined skills excluded for safety
├── catalog.db                 # SQLite FTS5 full-text search database
├── catalog.json               # Machine-readable master catalog (10,365 entries)
├── catalog.csv                # Excel/spreadsheet-ready master index
├── scripts/
│   ├── search_skills.py       # Instant CLI search across all 10,365 skills
│   └── install_skills.py      # Selective installer (single skill or entire section)
└── sections/                  # 15 modular skill categories (sparse-checkout ready)
    ├── 01-medicine-clinical-biology/
    ├── 02-carpentry-woodworking-architecture/
    ├── ...
    └── 15-3d-modeling-blender-shaders/
```

---

## The 15 Modular Sections / الأقسام الـ 15

Click any section to browse its full skill table and `git sparse-checkout` instructions:

| # | Section | التخصص بالعربية | Skills | With Scripts | Featured Highlights |
|---|---|---|---:|---:|---|
| 01 | [`01-medicine-clinical-biology`](./sections/01-medicine-clinical-biology/README.md) | الطب والأدبيات السريرية والبيولوجيا | **1,324** | 668 | `medical-evidence-reader`, `medsci-skills`, `hcls-agent-skills`, `ClawBio`, `OpenClaw-Medical-Skills` |
| 02 | [`02-carpentry-woodworking-architecture`](./sections/02-carpentry-woodworking-architecture/README.md) | النجارة والأخشاب والعمارة والبناء | **47** | 2 | `carpentry-engineering-machinery`, `hardwood-furniture-cad`, `seating-load-check`, `Skills-Architects` |
| 03 | [`03-electrical-power-solar-energy`](./sections/03-electrical-power-solar-energy/README.md) | الهندسة الكهربائية والطاقة الشمسية والقدرة | **31** | 4 | `electrical-power-systems-nec`, `solar-data-mcp`, `energy-procurement`, `daylighting-design` |
| 04 | [`04-electronics-pcb-embedded-iot`](./sections/04-electronics-pcb-embedded-iot/README.md) | الإلكترونيات وتصميم PCB والأنظمة المدمجة وPLC | **72** | 19 | `electronics-pcb-embedded`, `kicad-skills`, `oh-my-embedded`, `stm32`, `plc-skill`, `arm-cortex-expert` |
| 05 | [`05-mechanical-cad-cnc-robotics`](./sections/05-mechanical-cad-cnc-robotics/README.md) | الميكانيكا والتكييف وCAD/CNC والروبوتات | **101** | 10 | `mechanical-hvac-fluids`, `text-to-cad`, `cad-design-review`, `openscad`, `ros2`, `robotics-agent-skills` |
| 06 | [`06-civil-industrial-trades-professions`](./sections/06-civil-industrial-trades-professions/README.md) | الهندسة المدنية والصناعية والزراعة والمهن | **447** | 13 | `civil-structural-surveying`, `construction-agent-skills`, 400+ O*NET engineering/industrial/trade roles |
| 07 | [`07-multi-agent-self-improvement`](./sections/07-multi-agent-self-improvement/README.md) | تعدد الوكلاء والتحسين الذاتي والذاكرة | **198** | 23 | `SkillOpt`, `self-improving-agent`, `continual-learning`, `devfleet`, `agentic-os`, `multi-agent-orchestrator` |
| 08 | [`08-security-defense-auditing`](./sections/08-security-defense-auditing/README.md) | الأمن السيبراني والاختراق الأخلاقي والتدقيق | **611** | 60 | `trailofbits/skills`, `raptor`, `Claude-OSINT`, `skill-audit`, `owasp`, `threat-modeling` |
| 09 | [`09-commerce-marketing-finance-legal`](./sections/09-commerce-marketing-finance-legal/README.md) | التجارة والتسويق والمالية والقانون | **855** | 77 | `marketingskills`, `seo-skills`, `stripe/ai`, `shopify`, `financial-modeling`, `gdpr-data-handling` |
| 10 | [`10-research-science-docs`](./sections/10-research-science-docs/README.md) | البحث العلمي وقراءة الأوراق والوثائق | **637** | 138 | `claude-scientific-skills`, `literature-review`, `verify-refs`, `pdf`, `docx`, `xlsx`, `pptx` |
| 11 | [`11-software-architecture-backend-cloud`](./sections/11-software-architecture-backend-cloud/README.md) | هندسة البرمجيات والخلفية وقواعد البيانات والسحابة | **3,597** | 364 | `openai/skills`, `cloudflare/skills`, `supabase`, `hashicorp`, `getsentry`, `microsoft/skills`, `superpowers` |
| 12 | [`12-frontend-ui-mobile-design`](./sections/12-frontend-ui-mobile-design/README.md) | الواجهات وتصميم الويب وتطبيقات الجوال | **488** | 33 | `vercel-labs/agent-skills`, `expo/skills`, `awesome-design-skills`, `react`, `nextjs`, `flutter`, `swiftui` |
| 13 | [`13-video-photo-montage-media`](./sections/13-video-photo-montage-media/README.md) | المونتاج وتحرير الفيديو والصور والصوتيات | **101** | 23 | `video-photo-montage-ffmpeg`, `ffmpeg-skill`, `davinci-resolve`, `capcut`, `lightroom-mcp`, `remotion` |
| 14 | [`14-crypto-blockchain-web3-mining`](./sections/14-crypto-blockchain-web3-mining/README.md) | الكربتو والبلوكشين والعقود الذكية والتعدين | **174** | 9 | `crypto-mining-blockchain-ops`, `binance-skills-hub`, `based-mining-skill`, `web3-skills`, `solana`, `solidity` |
| 15 | [`15-3d-modeling-blender-shaders`](./sections/15-3d-modeling-blender-shaders/README.md) | تصميم الـ 3D وبليندر والمجسمات والسكنات | **350** | 125 | `3d-modeling-blender-pbr`, `blender-skills`, `scenario-labs`, `threejs-skills`, `glsl`, `unreal`, `unity` |

---

## 9 Custom Engineering & Specialist Packs (Zero-Dependency Python Calculators)

These 9 custom skills include deterministic Python stdlib CLIs (verified by unit tests) so agents compute real numbers instead of guessing formulas:

1. **`medical-evidence-reader`** ([`SKILL.md`](./sections/01-medicine-clinical-biology/medical-evidence-reader/SKILL.md)) — PubMed MeSH search, Europe PMC open-access full-text XML section extraction, ClinicalTrials.gov v2 lookup, PICO/GRADE appraisal.
2. **`carpentry-engineering-machinery`** ([`SKILL.md`](./sections/02-carpentry-woodworking-architecture/carpentry-engineering-machinery/SKILL.md)) — Wood moisture movement ($\Delta W = W \cdot c \cdot \Delta MC$), beam bending/deflection ($L/360$), joinery standards, board-feet, kerf-aware 1D cutlist nesting, CNC chip-load & RPM.
3. **`electrical-power-systems-nec`** ([`SKILL.md`](./sections/03-electrical-power-solar-energy/electrical-power-systems-nec/SKILL.md)) — 1-phase/3-phase current, NEC/IEC voltage drop, power factor capacitor bank sizing, solar PV & battery bank sizing.
4. **`electronics-pcb-embedded`** ([`SKILL.md`](./sections/04-electronics-pcb-embedded-iot/electronics-pcb-embedded/SKILL.md)) — RC/LC cutoffs, IPC-2221 PCB trace width/ampacity, thermal junction budget ($T_j$), I2C pull-up bounds.
5. **`mechanical-hvac-fluids`** ([`SKILL.md`](./sections/05-mechanical-cad-cnc-robotics/mechanical-hvac-fluids/SKILL.md)) — Shaft torque & shear stress, hydraulic/shaft pump power, HVAC sensible load & duct sizing.
6. **`civil-structural-surveying`** ([`SKILL.md`](./sections/06-civil-industrial-trades-professions/civil-structural-surveying/SKILL.md)) — Shallow footing bearing checks, Manning open-channel hydraulics, concrete volume & waste estimation.
7. **`video-photo-montage-ffmpeg`** ([`SKILL.md`](./sections/13-video-photo-montage-media/video-photo-montage-ffmpeg/SKILL.md)) — Video bitrate/file size, FFmpeg aspect-ratio crop filters, print DPI sizing, timecode math, EBU R128 `-14 LUFS` standards.
8. **`crypto-mining-blockchain-ops`** ([`SKILL.md`](./sections/14-crypto-blockchain-web3-mining/crypto-mining-blockchain-ops/SKILL.md)) — PoW mining profitability/efficiency ($J/\text{TH}$), farm thermal cooling (`BTU/h`, AC tons, `125%` NEC breaker sizing), AMM impermanent loss.
9. **`3d-modeling-blender-pbr`** ([`SKILL.md`](./sections/15-3d-modeling-blender-shaders/3d-modeling-blender-pbr/SKILL.md)) — UV texel density ($\text{px/m}$), texture VRAM budget (uncompressed & BC7), camera focal-length FOV, PBR metallic-roughness rules.

---

## Quick Start / طرق الاستخدام والتثبيت

### Option A: Selective Download from GitHub (Single Section Only)
If you do **not** want to download all 9,033 skills, use Git Sparse Checkout to pull only the section(s) you need:

```bash
git clone --filter=blob:none --sparse https://github.com/qsaiwolf/skill-ai.git
cd skill-ai
# Example: pull only Electronics & 3D Modeling sections
git sparse-checkout set sections/04-electronics-pcb-embedded-iot sections/15-3d-modeling-blender-shaders
```

### Option B: Search Offline via CLI or Excel
Requires Python 3.8+ (zero external packages needed):

```bash
# Search across all 10,365 skills (GitHub + Agensi)
python scripts/search_skills.py "pubmed OR clinical"
python scripts/search_skills.py "blender OR shader" --section 15-3d-modeling-blender-shaders
python scripts/search_skills.py "stm32 OR kicad" --limit 20
```
- Non-developers can open [`catalog.csv`](./catalog.csv) directly in Excel or Google Sheets to filter by section, pricing, or description.

### Option C: Install a Single Skill or Entire Section into Your AI Agent
```bash
# Install one skill into ~/.agents/skills (default)
python scripts/install_skills.py --skill carpentry-engineering-machinery

# Install an entire section
python scripts/install_skills.py --section 13-video-photo-montage-media

# Install into a specific agent's global directory
python scripts/install_skills.py --skill medical-evidence-reader --target ~/.claude/skills
python scripts/install_skills.py --skill medical-evidence-reader --target ~/.gemini/config/skills
```

### Target Skill Directories by AI Tool
| AI Tool | Global Skills Directory | Project-Level Directory |
|---|---|---|
| **Antigravity / Gemini** | `~/.gemini/config/skills/<skill>/` | `.agents/skills/<skill>/` |
| **Agents Standard (Codex / OpenCode / Cursor)** | `~/.agents/skills/<skill>/` | `.agents/skills/<skill>/` |
| **Claude Code** | `~/.claude/skills/<skill>/` | `.claude/skills/<skill>/` |
| **Cursor** | `~/.cursor/skills/<skill>/` | `.cursor/skills/<skill>/` |

---

## Agensi Marketplace Skills (Paid & Free)

Skills from [Agensi](https://agensi.io) are **indexed only** in [`AGENSI_INDEX.md`](./AGENSI_INDEX.md) (**1,163 Paid** / **169 Free**) and are never copied into `sections/`. Inside an Agensi-connected agent session, load or purchase them on demand:

```text
get_skill(slug="self-improving-agent")
```

Creator paid listings (including `QW Account System Pro` and `AMXX Pawn Expert & Decompiler`) remain strictly under the **Paid** section of [`AGENSI_INDEX.md`](./AGENSI_INDEX.md) and are excluded from free open-source directories.

---

## Security & Upstream Attribution

- **Supply-Chain Screening:** Every file-based skill and bundled script (`.py`, `.sh`, `.ps1`, `.js`, `.ts`) was scanned before inclusion for prompt overrides, `curl|sh` / `wget|sh` droppers, PowerShell remote `IEX`, Base64 obfuscated payloads, and credential harvesting. **114 flagged entries** were quarantined and excluded — see [`SECURITY_AUDIT.md`](./SECURITY_AUDIT.md).
- **Review Before Executing Scripts:** Skills marked `REVIEW_SCRIPTS` contain executable scripts (such as API fetchers or CAD/FFmpeg automation); inspect scripts inside a skill's `scripts/` folder before running in sensitive environments.
- **Credits & Licenses:** Every upstream repository, license (`MIT`, `Apache-2.0`, `CC`, etc.), and exact contribution count is documented in [`SOURCES.md`](./SOURCES.md), and each section's `README.md` credits the upstream repository per skill.
