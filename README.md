# skill-ai — Modular Multi-Domain AI Agent Skills Library

**8,545 open-source `SKILL.md` skill packages** (plus **1,154 Agensi MCP marketplace skills** indexed in [`AGENSI_INDEX.md`](./AGENSI_INDEX.md) = **9,699 total skills**), audited for supply-chain safety, deduplicated, and organized into **12 modular sections** for Antigravity, Claude Code, Codex, Cursor, and Gemini CLI.

## Sections / الأقسام

| Section | Arabic | Skills | Browse |
|---|---|---:|---|
| `01-medicine-clinical-biology` | الطب والأدبيات السريرية والبيولوجيا | 1324 | [`sections/01-medicine-clinical-biology`](./sections/01-medicine-clinical-biology/README.md) |
| `02-carpentry-woodworking-architecture` | النجارة والأخشاب والعمارة والبناء | 50 | [`sections/02-carpentry-woodworking-architecture`](./sections/02-carpentry-woodworking-architecture/README.md) |
| `03-electrical-power-solar-energy` | الهندسة الكهربائية والطاقة الشمسية والقدرة | 31 | [`sections/03-electrical-power-solar-energy`](./sections/03-electrical-power-solar-energy/README.md) |
| `04-electronics-pcb-embedded-iot` | الإلكترونيات وتصميم PCB والأنظمة المدمجة وPLC | 74 | [`sections/04-electronics-pcb-embedded-iot`](./sections/04-electronics-pcb-embedded-iot/README.md) |
| `05-mechanical-cad-cnc-robotics` | الميكانيكا والتكييف وCAD/CNC والروبوتات | 106 | [`sections/05-mechanical-cad-cnc-robotics`](./sections/05-mechanical-cad-cnc-robotics/README.md) |
| `06-civil-industrial-trades-professions` | الهندسة المدنية والصناعية والزراعة والمئات من التخصصات المهنية | 488 | [`sections/06-civil-industrial-trades-professions`](./sections/06-civil-industrial-trades-professions/README.md) |
| `07-multi-agent-self-improvement` | تعدد الوكلاء والتحسين الذاتي والذاكرة والتقييم | 197 | [`sections/07-multi-agent-self-improvement`](./sections/07-multi-agent-self-improvement/README.md) |
| `08-security-defense-auditing` | الأمن السيبراني والاختراق الأخلاقي والتدقيق | 648 | [`sections/08-security-defense-auditing`](./sections/08-security-defense-auditing/README.md) |
| `09-commerce-marketing-finance-legal` | التجارة والتسويق والمالية والقانون | 881 | [`sections/09-commerce-marketing-finance-legal`](./sections/09-commerce-marketing-finance-legal/README.md) |
| `10-research-science-docs` | البحث العلمي وقراءة الأوراق والوثائق والعلوم | 638 | [`sections/10-research-science-docs`](./sections/10-research-science-docs/README.md) |
| `11-software-architecture-backend-cloud` | هندسة البرمجيات والخلفية وقواعد البيانات والسحابة | 3578 | [`sections/11-software-architecture-backend-cloud`](./sections/11-software-architecture-backend-cloud/README.md) |
| `12-frontend-ui-mobile-design` | الواجهات والتصميم وتطبيقات الجوال والوسائط | 530 | [`sections/12-frontend-ui-mobile-design`](./sections/12-frontend-ui-mobile-design/README.md) |

## Selective Installation / التثبيت الانتقائي (قسم واحد أو مهارة واحدة)

### 1. Download Only One Section via Git Sparse Checkout
```bash
git clone --filter=blob:none --sparse https://github.com/qsaiwolf/skill-ai.git
cd skill-ai
git sparse-checkout set sections/03-electrical-power-solar-energy
```

### 2. Search & Install via Built-in Scripts
```bash
python scripts/search_skills.py "stm32 OR pcb"
python scripts/install_skills.py --skill carpentry-engineering-machinery
python scripts/install_skills.py --section 04-electronics-pcb-embedded-iot
```

## Upstream Attribution & References / المراجع وحقوق المصادر

Every open-source skill in this library originates from verified community, enterprise, and research repositories (including `sickn33/antigravity-awesome-skills`, `wonsukchoi/domain-experts`, `asoshnin/OpenClaw-Medical-Skills`, `K-Dense-AI/claude-scientific-skills`, `ClawBio/ClawBio`, `Aperivue/medsci-skills`, `awslabs/hcls-agent-skills`, `trailofbits/skills`, `affaan-m/everything-claude-code`, `alirezarezvani/claude-skills`, `anthropics/claude-plugins-official`, `openai/skills`, `microsoft/skills`, `alicanrowe/hardwood-furniture-cad`, `IxTechCrypto/kicad-skills`, `roman01la/embedded-electronics-skills`, `arpitg1304/robotics-agent-skills`, and more).
- Full list of all **68 upstream sources**, licenses, and exact skill counts: [`SOURCES.md`](./SOURCES.md)
- Agensi Marketplace directory (Paid & Free, loaded dynamically via MCP, never redistributed): [`AGENSI_INDEX.md`](./AGENSI_INDEX.md)
- Pre-packaging supply-chain security audit (`113` quarantined entries): [`SECURITY_AUDIT.md`](./SECURITY_AUDIT.md)