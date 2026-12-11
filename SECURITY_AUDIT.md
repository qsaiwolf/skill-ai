# Security Audit Report

- **Raw `SKILL.md` Candidates Scanned:** 21,960
- **Quarantined & Excluded Skills:** 114
- **Rules Enforced:** Prompt override detection, `curl|sh` / `wget|sh`, PowerShell remote `IEX`, obfuscated Base64 payloads, and credential path + outbound network exfiltration.

## Quarantined by Repository
| Repository | Flagged Count |
|---|---|
| `sickn33/antigravity-awesome-skills` | 43 |
| `local-baseline` | 19 |
| `SnailSploit/Claude-Red` | 14 |
| `davila7/claude-code-templates` | 7 |
| `stripe/ai` | 7 |
| `gadievron/raptor` | 5 |
| `ClawBio/ClawBio` | 2 |
| `alirezarezvani/claude-skills` | 2 |
| `asoshnin/OpenClaw-Medical-Skills` | 2 |
| `openai/skills` | 2 |
| `trailofbits/skills` | 2 |
| `Aperivue/medsci-skills` | 1 |
| `Daymade/claude-code-skills` | 1 |
| `affaan-m/everything-claude-code` | 1 |
| `anthropics/claude-plugins-official` | 1 |
| `arpitg1304/robotics-agent-skills` | 1 |
| `getsentry/skills` | 1 |
| `hashicorp/agent-skills` | 1 |
| `huggingface/skills` | 1 |
| `scenario-labs/skills` | 1 |

## Details
| Skill | Repository | Flags |
|---|---|---|
| `peer-review` | `Aperivue/medsci-skills` | `prompt_override@SKILL.md, prompt_override@test_pdf_render_evidence.sh, prompt_override@test_scan_pdf_layers_xmp.sh` |
| `gwas-catalog-region-fetch` | `ClawBio/ClawBio` | `cred_plus_network@test_gwas_catalog_region_fetch.py` |
| `wgs-prs` | `ClawBio/ClawBio` | `curl_pipe_shell@SKILL.md` |
| `transcript-fixer` | `Daymade/claude-code-skills` | `curl_pipe_shell@ensure_deps.py` |
| `offensive-ai-security` | `SnailSploit/Claude-Red` | `prompt_override@SKILL.md` |
| `offensive-exploit-dev-course` | `SnailSploit/Claude-Red` | `curl_pipe_shell@SKILL.md` |
| `offensive-fuzzing-course` | `SnailSploit/Claude-Red` | `curl_pipe_shell@SKILL.md` |
| `offensive-edr-evasion` | `SnailSploit/Claude-Red` | `powershell_remote_exec@SKILL.md` |
| `offensive-initial-access` | `SnailSploit/Claude-Red` | `prompt_override@SKILL.md` |
| `offensive-windows-boundaries` | `SnailSploit/Claude-Red` | `powershell_remote_exec@SKILL.md` |
| `offensive-persistence` | `SnailSploit/Claude-Red` | `curl_pipe_shell@SKILL.md` |
| `offensive-linux-privesc` | `SnailSploit/Claude-Red` | `curl_pipe_shell@SKILL.md` |
| `offensive-phishing` | `SnailSploit/Claude-Red` | `powershell_remote_exec@SKILL.md` |
| `offensive-social-engineering` | `SnailSploit/Claude-Red` | `powershell_remote_exec@SKILL.md` |
| `offensive-fast-checking` | `SnailSploit/Claude-Red` | `prompt_override@SKILL.md` |
| `offensive-deserialization` | `SnailSploit/Claude-Red` | `curl_pipe_shell@SKILL.md, powershell_remote_exec@SKILL.md` |
| `offensive-rce` | `SnailSploit/Claude-Red` | `curl_pipe_shell@SKILL.md, powershell_remote_exec@SKILL.md, base64_pipe_shell@SKILL.md` |
| `offensive-xss` | `SnailSploit/Claude-Red` | `prompt_override@SKILL.md` |
| `story-lifecycle` | `affaan-m/everything-claude-code` | `prompt_override@SKILL.md` |
| `skill-security-auditor` | `alirezarezvani/claude-skills` | `prompt_override@SKILL.md` |
| `ai-security` | `alirezarezvani/claude-skills` | `prompt_override@ai_threat_scanner.py` |
| `receipts` | `anthropics/claude-plugins-official` | `prompt_override@SKILL.md` |
| `isaac-sim` | `arpitg1304/robotics-agent-skills` | `curl_pipe_shell@SKILL.md` |
| `lobster-bioinformatics` | `asoshnin/OpenClaw-Medical-Skills` | `curl_pipe_shell@install.sh` |
| `nextflow-development` | `asoshnin/OpenClaw-Medical-Skills` | `curl_pipe_shell@SKILL.md, curl_pipe_shell@check_environment.py` |
| `owasp-security` | `davila7/claude-code-templates` | `prompt_override@SKILL.md` |
| `safety-alignment-nemo-guardrails` | `davila7/claude-code-templates` | `prompt_override@SKILL.md` |
| `bun-development` | `davila7/claude-code-templates` | `curl_pipe_shell@SKILL.md` |
| `environment-setup-guide` | `davila7/claude-code-templates` | `powershell_remote_exec@SKILL.md` |
| `render-deploy` | `davila7/claude-code-templates` | `curl_pipe_shell@SKILL.md` |
| `Cloud Penetration Testing` | `davila7/claude-code-templates` | `curl_pipe_shell@SKILL.md` |
| `Linux Privilege Escalation` | `davila7/claude-code-templates` | `curl_pipe_shell@SKILL.md` |
| `audit` | `gadievron/raptor` | `prompt_override@SKILL.md` |
| `code-understanding` | `gadievron/raptor` | `prompt_override@SKILL.md` |
| `exploitability-validation` | `gadievron/raptor` | `prompt_override@SKILL.md` |
| `frida` | `gadievron/raptor` | `prompt_override@SKILL.md` |
| `oss-forensics-orchestration` | `gadievron/raptor` | `prompt_override@SKILL.md` |
| `skill-scanner` | `getsentry/skills` | `prompt_override@scan_skill.py` |
| `windows-builder` | `hashicorp/agent-skills` | `powershell_remote_exec@SKILL.md` |
| `hf-cli` | `huggingface/skills` | `curl_pipe_shell@SKILL.md` |
| `render-deploy` | `openai/skills` | `curl_pipe_shell@SKILL.md` |
| `sentry` | `openai/skills` | `curl_pipe_shell@SKILL.md` |
| `scenario-blender-hair` | `scenario-labs/skills` | `curl_pipe_shell@SKILL.md` |
| `effective-agent-skills` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `agent-evals` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `ai-red-teaming` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `break-ui` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `browser-testing-with-devtools` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `effective-agent-skills` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `find-animation-opportunities` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `git-pr-review` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `hunt-llm-ai` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `improve-animations` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `llm-security` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `prompt-injection-defense` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `remove-animations` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `skill-audit` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md, obfuscated_base64@SKILL.md` |
| `agent-evals` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `ai-red-teaming` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `break-ui` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `browser-testing-with-devtools` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `effective-agent-skills` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `find-animation-opportunities` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `git-pr-review` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `hunt-llm-ai` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `improve-animations` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `llm-security` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `prompt-injection-defense` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `remove-animations` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `skill-audit` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md, obfuscated_base64@SKILL.md` |
| `skill-scanner` | `sickn33/antigravity-awesome-skills` | `prompt_override@scan_skill.py` |
| `effective-agent-skills` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `agent-evals` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `ai-red-teaming` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `break-ui` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `browser-testing-with-devtools` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `effective-agent-skills` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `find-animation-opportunities` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `git-pr-review` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `hunt-llm-ai` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `improve-animations` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `llm-security` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `prompt-injection-defense` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `remove-animations` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md` |
| `skill-audit` | `sickn33/antigravity-awesome-skills` | `prompt_override@SKILL.md, obfuscated_base64@SKILL.md` |
| `skill-scanner` | `sickn33/antigravity-awesome-skills` | `prompt_override@scan_skill.py` |
| `stripe-directory` | `stripe/ai` | `curl_pipe_shell@SKILL.md` |
| `stripe-directory` | `stripe/ai` | `curl_pipe_shell@SKILL.md` |
| `stripe-directory` | `stripe/ai` | `curl_pipe_shell@SKILL.md` |
| `stripe-directory` | `stripe/ai` | `curl_pipe_shell@SKILL.md` |
| `stripe-directory` | `stripe/ai` | `curl_pipe_shell@SKILL.md` |
| `stripe-directory` | `stripe/ai` | `curl_pipe_shell@SKILL.md` |
| `stripe-directory` | `stripe/ai` | `curl_pipe_shell@SKILL.md` |
| `interpreting-culture-index` | `trailofbits/skills` | `curl_pipe_shell@SKILL.md` |
| `libafl` | `trailofbits/skills` | `curl_pipe_shell@SKILL.md` |
| `agent-evaluation` | `local-baseline` | `prompt_override@SKILL.md` |
| `ai-product` | `local-baseline` | `prompt_override@SKILL.md` |
| `bun-development` | `local-baseline` | `curl_pipe_shell@SKILL.md` |
| `environment-setup-guide` | `local-baseline` | `powershell_remote_exec@SKILL.md` |
| `git-pr-review` | `local-baseline` | `prompt_override@SKILL.md` |
| `linkerd-patterns` | `local-baseline` | `curl_pipe_shell@SKILL.md` |
| `linux-privilege-escalation` | `local-baseline` | `curl_pipe_shell@SKILL.md` |
| `skill-audit` | `local-baseline` | `prompt_override@SKILL.md, obfuscated_base64@SKILL.md` |
| `varlock` | `local-baseline` | `curl_pipe_shell@SKILL.md` |
| `wordpress-penetration-testing` | `local-baseline` | `prompt_override@SKILL.md` |
| `agent-evaluation` | `local-baseline` | `prompt_override@SKILL.md` |
| `ai-product` | `local-baseline` | `prompt_override@SKILL.md` |
| `ci-security-scanning-with-strix` | `local-baseline` | `curl_pipe_shell@SKILL.md` |
| `environment-setup-guide` | `local-baseline` | `powershell_remote_exec@SKILL.md` |
| `git-pr-review` | `local-baseline` | `prompt_override@SKILL.md` |
| `managed-pentesting-with-strix` | `local-baseline` | `curl_pipe_shell@SKILL.md` |
| `penetration-testing-with-strix` | `local-baseline` | `curl_pipe_shell@SKILL.md` |
| `skill-audit` | `local-baseline` | `prompt_override@SKILL.md, obfuscated_base64@SKILL.md` |
| `wordpress-penetration-testing` | `local-baseline` | `prompt_override@SKILL.md` |