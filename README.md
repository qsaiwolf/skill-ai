# skill-ai — Modular Multi-Domain AI Agent Skills Library

**9,033 open-source `SKILL.md` skill packages** (plus **1,332 Agensi MCP marketplace skills** — **1,163 Paid** / **169 Free** — indexed in [`AGENSI_INDEX.md`](./AGENSI_INDEX.md) = **10,365 total skills**), audited for supply-chain safety, deduplicated, and organized into **15 modular sections** for Antigravity, Claude Code, Codex, Cursor, and Gemini CLI.

## Sections / الأقسام

| Section | Arabic | Skills | Browse |
|---|---|---:|---|
| `01-medicine-clinical-biology` | الطب والأدبيات السريرية والبيولوجيا | 1324 | [`sections/01-medicine-clinical-biology`](./sections/01-medicine-clinical-biology/README.md) |
| `02-carpentry-woodworking-architecture` | النجارة والأخشاب والعمارة والبناء | 47 | [`sections/02-carpentry-woodworking-architecture`](./sections/02-carpentry-woodworking-architecture/README.md) |
| `03-electrical-power-solar-energy` | الهندسة الكهربائية والطاقة الشمسية والقدرة | 31 | [`sections/03-electrical-power-solar-energy`](./sections/03-electrical-power-solar-energy/README.md) |
| `04-electronics-pcb-embedded-iot` | الإلكترونيات وتصميم PCB والأنظمة المدمجة وPLC | 72 | [`sections/04-electronics-pcb-embedded-iot`](./sections/04-electronics-pcb-embedded-iot/README.md) |
| `05-mechanical-cad-cnc-robotics` | الميكانيكا والتكييف وCAD/CNC والروبوتات | 101 | [`sections/05-mechanical-cad-cnc-robotics`](./sections/05-mechanical-cad-cnc-robotics/README.md) |
| `06-civil-industrial-trades-professions` | الهندسة المدنية والصناعية والزراعة والمئات من التخصصات المهنية | 447 | [`sections/06-civil-industrial-trades-professions`](./sections/06-civil-industrial-trades-professions/README.md) |
| `07-multi-agent-self-improvement` | تعدد الوكلاء والتحسين الذاتي والذاكرة والتقييم | 198 | [`sections/07-multi-agent-self-improvement`](./sections/07-multi-agent-self-improvement/README.md) |
| `08-security-defense-auditing` | الأمن السيبراني والاختراق الأخلاقي والتدقيق | 611 | [`sections/08-security-defense-auditing`](./sections/08-security-defense-auditing/README.md) |
| `09-commerce-marketing-finance-legal` | التجارة والتسويق والمالية والقانون | 855 | [`sections/09-commerce-marketing-finance-legal`](./sections/09-commerce-marketing-finance-legal/README.md) |
| `10-research-science-docs` | البحث العلمي وقراءة الأوراق والوثائق والعلوم | 637 | [`sections/10-research-science-docs`](./sections/10-research-science-docs/README.md) |
| `11-software-architecture-backend-cloud` | هندسة البرمجيات والخلفية وقواعد البيانات والسحابة | 3597 | [`sections/11-software-architecture-backend-cloud`](./sections/11-software-architecture-backend-cloud/README.md) |
| `12-frontend-ui-mobile-design` | الواجهات وتصميم الويب وتطبيقات الجوال | 488 | [`sections/12-frontend-ui-mobile-design`](./sections/12-frontend-ui-mobile-design/README.md) |
| `13-video-photo-montage-media` | المونتاج وتحرير الفيديو والصور والصوتيات والإنتاج الإعلامي | 101 | [`sections/13-video-photo-montage-media`](./sections/13-video-photo-montage-media/README.md) |
| `14-crypto-blockchain-web3-mining` | الكربتو والبلوكشين والعقود الذكية والتعدين | 174 | [`sections/14-crypto-blockchain-web3-mining`](./sections/14-crypto-blockchain-web3-mining/README.md) |
| `15-3d-modeling-blender-shaders` | تصميم الـ 3D وبليندر والمجسمات والسكنات والـ Shaders | 350 | [`sections/15-3d-modeling-blender-shaders`](./sections/15-3d-modeling-blender-shaders/README.md) |

## Selective Installation / التثبيت الانتقائي (قسم واحد أو مهارة واحدة)

```bash
git clone --filter=blob:none --sparse https://github.com/qsaiwolf/skill-ai.git
cd skill-ai
git sparse-checkout set sections/13-video-photo-montage-media
```

## Search & Install Scripts
```bash
python scripts/search_skills.py "blender OR ffmpeg OR mining"
python scripts/install_skills.py --section 14-crypto-blockchain-web3-mining
```

## Upstream Attribution & References / المراجع وحقوق المصادر
- Full list of all upstream sources, licenses, and skill counts: [`SOURCES.md`](./SOURCES.md)
- Agensi Marketplace directory (1,163 Paid, 169 Free): [`AGENSI_INDEX.md`](./AGENSI_INDEX.md)
- Pre-packaging security audit: [`SECURITY_AUDIT.md`](./SECURITY_AUDIT.md)