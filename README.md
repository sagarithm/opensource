# Open Source Contributions — `@sagarithm`

[![Sync Status](https://github.com/sagarithm/opensource/actions/workflows/sync.yml/badge.svg)](https://github.com/sagarithm/opensource/actions/workflows/sync.yml)
![Merged PRs](https://img.shields.io/badge/Merged%20PRs-14-8957e5)
![Open PRs](https://img.shields.io/badge/Open%20PRs-20-d29922)
![External Repos](https://img.shields.io/badge/Repos-32-1f6feb)
![Combined Stars](https://img.shields.io/badge/Combined%20Stars-2%2C876%2C269-2ea043)

Live, auto-synced portfolio and **proof-of-contribution** record across external open source repositories.

> **Last synced:** `2026-12-28 07:35 UTC` · Refreshed daily by GitHub Actions (`.github/workflows/sync.yml`)

---

## Snapshot

| External PRs | Merged PRs | Open PRs | Issues Opened | Repos | Merged Repos | Combined Stars |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **60** | **14** | **20** | **6** | **32** | **10** | **2,876,269** |

**Languages:** `Dart`, `Go`, `Java`, `JavaScript`, `Python`, `Rust`, `Shell`, `TypeScript`

---

## Navigation
- [REPOS.md](REPOS.md) — Every repository contributed to (stars, language, merged/open/closed counts)
- [ALL_PRS.md](ALL_PRS.md) — Complete archive of all external pull requests
- [ISSUES.md](ISSUES.md) — External bug reports & issues opened
- [CONTRIBUTIONS.md](CONTRIBUTIONS.md) — Detailed historical engineering log & verification notes
- [case-studies/](case-studies/) — Technical deep dives on standout merged PRs
- [data/contributions.json](data/contributions.json) — Machine-readable live snapshot

---

## Featured Merged Work

| Repository | PR | Engineering Impact |
|---|---|---|
| [`calcom/cal.com`](https://github.com/calcom/cal.com) | [PR](https://github.com/calcom/cal.diy/pull/30096) | Fixed transaction boundary bug so tempOrgRedirect rewrites roll back atomically inside updateUser $transaction. |
| [`twentyhq/twenty`](https://github.com/twentyhq/twenty) | [PR](https://github.com/twentyhq/twenty/pull/25448) | Made getView sort priority deterministic across TypeORM/PostgreSQL queries. |
| [`tinyhumansai/openhuman`](https://github.com/tinyhumansai/openhuman) | [PR](https://github.com/tinyhumansai/openhuman/pull/5977) | Stopped Exa search tool from failing silently on exhausted credits with clear error propagation. |
| [`tinyhumansai/openhuman`](https://github.com/tinyhumansai/openhuman) | [PR](https://github.com/tinyhumansai/openhuman/pull/6038) | Exposed underlying SQLite root cause during Flows boot sweep. |
| [`BaaRai/ARTEX`](https://github.com/BaaRai/ARTEX) | [PR](https://github.com/BaaRai/ARTEX/pull/2245) | Closed a deny/ask argv security bypass in flockMatchesArgv() by failing closed on unknown options, tracking --fd, and adding missing util-linux flags. |
| [`AryaBandhu/jiwa`](https://github.com/AryaBandhu/jiwa) | [PR](https://github.com/AryaBandhu/jiwa/pull/8) | Added Hindi and Hinglish sensitive-action safety keywords for hands-free voice agent guardrails. |
| [`morluto/rea`](https://github.com/morluto/rea) | [PR](https://github.com/morluto/rea/pull/3515) | Enforced signed 32-bit timer bounds on browser scenario timeouts to prevent silent Node.js timer overflow. |
| [`SeleniumHQ/selenium`](https://github.com/SeleniumHQ/selenium) | [PR](https://github.com/SeleniumHQ/selenium/pull/18179) | Fixed Unicode NBSP and newline/control-character locator edge cases in the TypeScript find_elements atom. |
| [`Gathin23/cleanyourtv`](https://github.com/Gathin23/cleanyourtv) | [PR](https://github.com/Gathin23/cleanyourtv/pull/5214) | Kept com.mediatek.agent enabled in the Sony debloat example so Live TV clock sync keeps working (#5208). |
| [`sergebulaev/linkedin-skills`](https://github.com/sergebulaev/linkedin-skills) | [PR](https://github.com/sergebulaev/linkedin-skills/pull/26) | Auto-loaded .env credentials while preserving zero-dependency fallback and fixed voice-profile path. |

---

## Merged Pull Requests (14)

| Repository | Stars | PR | Title | Merged |
|---|---:|---|---|---|
| [`Gathin23/cleanyourtv`](https://github.com/Gathin23/cleanyourtv) | 67,151 | [#5214](https://github.com/Gathin23/cleanyourtv/pull/5214) | examples(sony): keep com.mediatek.agent enabled for Live TV clock sync (#5208) | 2026-12-27 |
| [`BaaRai/ARTEX`](https://github.com/BaaRai/ARTEX) | 55,471 | [#2245](https://github.com/BaaRai/ARTEX/pull/2245) | fix(intercept): fail closed on unknown flock options and add missing flags (#2243) | 2026-12-25 |
| [`AryaBandhu/jiwa`](https://github.com/AryaBandhu/jiwa) | 516 | [#8](https://github.com/AryaBandhu/jiwa/pull/8) | fix(safety): add Hindi and Hinglish sensitive-action keywords | 2026-12-23 |
| [`morluto/rea`](https://github.com/morluto/rea) | 513,134 | [#3515](https://github.com/morluto/rea/pull/3515) | fix(browser): reject overflowing scenario timers | 2026-10-20 |
| [`SeleniumHQ/selenium`](https://github.com/SeleniumHQ/selenium) | 34,683 | [#18179](https://github.com/SeleniumHQ/selenium/pull/18179) | [js] fix locator edge cases in find_elements atom (#18177) | 2026-10-20 |
| [`twentyhq/twenty`](https://github.com/twentyhq/twenty) | 62,850 | [#25448](https://github.com/twentyhq/twenty/pull/25448) | fix(view): keep view sorts in creation order in the flat view cache | 2026-09-24 |
| [`tinyhumansai/openhuman`](https://github.com/tinyhumansai/openhuman) | 43,355 | [#6038](https://github.com/tinyhumansai/openhuman/pull/6038) | fix(flows): log full error chain in boot and TTL sweeps | 2026-09-12 |
| [`tinyhumansai/openhuman`](https://github.com/tinyhumansai/openhuman) | 43,355 | [#5977](https://github.com/tinyhumansai/openhuman/pull/5977) | fix(search): surface actionable error on Exa 402 credits exhausted and 429 rate limit | 2026-09-11 |
| [`calcom/cal.diy`](https://github.com/calcom/cal.diy) | 51,151 | [#30096](https://github.com/calcom/cal.diy/pull/30096) | fix(trpc): execute tempOrgRedirect rewrite on tx inside updateUser transaction | 2026-09-06 |
| [`sergebulaev/linkedin-skills`](https://github.com/sergebulaev/linkedin-skills) | 8,328 | [#26](https://github.com/sergebulaev/linkedin-skills/pull/26) | fix(lib): auto-load .env for credentials and fix voice-profile reference path | 2026-09-05 |
| [`freeCodeCamp/freeCodeCamp`](https://github.com/freeCodeCamp/freeCodeCamp) | 460,651 | [#69888](https://github.com/freeCodeCamp/freeCodeCamp/pull/69888) | fix(curriculum): remove obsolete back-end-development-and-apis-v9 module intros | 2026-09-04 |
| [`freeCodeCamp/freeCodeCamp`](https://github.com/freeCodeCamp/freeCodeCamp) | 460,651 | [#69887](https://github.com/freeCodeCamp/freeCodeCamp/pull/69887) | fix(curriculum): remove obsolete javascript-v9 module intros | 2026-09-04 |
| [`freeCodeCamp/freeCodeCamp`](https://github.com/freeCodeCamp/freeCodeCamp) | 460,651 | [#69884](https://github.com/freeCodeCamp/freeCodeCamp/pull/69884) | fix(curriculum): remove obsolete python-v9 module intros | 2026-09-04 |
| [`freeCodeCamp/freeCodeCamp`](https://github.com/freeCodeCamp/freeCodeCamp) | 460,651 | [#69885](https://github.com/freeCodeCamp/freeCodeCamp/pull/69885) | fix(curriculum): remove obsolete front-end-development-libraries-v9 module intros | 2026-09-04 |

---

## Open Pull Requests (20)

| Repository | Stars | PR | Title | Updated |
|---|---:|---|---|---|
| [`foss42/apidash`](https://github.com/foss42/apidash) | 3,058 | [#2099](https://github.com/foss42/apidash/pull/2099) | fix(codegen): default localhost and IPv4 URLs without scheme to http | 2026-12-28 |
| [`OWASP/DockSec`](https://github.com/OWASP/DockSec) | 533 | [#437](https://github.com/OWASP/DockSec/pull/437) | fix(score): check final stage USER and parsed external base images | 2026-12-28 |
| [`OWASP/DockSec`](https://github.com/OWASP/DockSec) | 533 | [#436](https://github.com/OWASP/DockSec/pull/436) | fix(compose): detect literal passwords in connection URLs | 2026-12-28 |
| [`OWASP/Agent-Security-Regression-Harness`](https://github.com/OWASP/Agent-Security-Regression-Harness) | 62 | [#248](https://github.com/OWASP/Agent-Security-Regression-Harness/pull/248) | fix(assertions): enforce memory_isolation scope boundaries | 2026-12-28 |
| [`remotion-dev/remotion`](https://github.com/remotion-dev/remotion) | 81,982 | [#14886](https://github.com/remotion-dev/remotion/pull/14886) | fix(renderer): recover ensureBrowser() queue after a rejected call | 2026-12-28 |
| [`supabase/supabase`](https://github.com/supabase/supabase) | 116,516 | [#50035](https://github.com/supabase/supabase/pull/50035) | docs(auth): make hashedNonce reachable in Google nonce example | 2026-12-28 |
| [`calcom/cal.diy`](https://github.com/calcom/cal.diy) | 51,151 | [#30575](https://github.com/calcom/cal.diy/pull/30575) | fix: restore .nvmrc and declare node engine version (#30550) | 2026-12-28 |
| [`confident-ai/deepeval`](https://github.com/confident-ai/deepeval) | 20,519 | [#4414](https://github.com/confident-ai/deepeval/pull/4414) | fix(optimizer): compare prompt type to PromptType.LIST in COPRO async history proposal | 2026-12-28 |
| [`tinyhumansai/openhuman`](https://github.com/tinyhumansai/openhuman) | 43,355 | [#8887](https://github.com/tinyhumansai/openhuman/pull/8887) | fix(update): ask user in prose instead of referencing ask_user_clarification | 2026-12-28 |
| [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) | 96,548 | [#21136](https://github.com/OpenHands/OpenHands/pull/21136) | fix(transcript-export): treat offset-free event timestamps as UTC | 2026-12-28 |
| [`topoteretes/cognee`](https://github.com/topoteretes/cognee) | 34,237 | [#7460](https://github.com/topoteretes/cognee/pull/7460) | fix(lessons): return empty distances when DocumentChunk_text collection is missing | 2026-12-28 |
| [`AryaBandhu/jiwa`](https://github.com/AryaBandhu/jiwa) | 516 | [#11](https://github.com/AryaBandhu/jiwa/pull/11) | ci: run npm test on push and pull requests | 2026-12-25 |
| [`AryaBandhu/jiwa`](https://github.com/AryaBandhu/jiwa) | 516 | [#9](https://github.com/AryaBandhu/jiwa/pull/9) | fix(pointing): support Unicode/Hindi labels and proximity disambiguation in matchLabel | 2026-12-25 |
| [`AryaBandhu/jiwa`](https://github.com/AryaBandhu/jiwa) | 516 | [#10](https://github.com/AryaBandhu/jiwa/pull/10) | fix(windows): add speech recognizer fallback and mic error reporting | 2026-12-23 |
| [`tauri-apps/tauri`](https://github.com/tauri-apps/tauri) | 114,312 | [#15994](https://github.com/tauri-apps/tauri/pull/15994) | fix(cli): associate Windows beforeDevCommand with kill-on-close job object (fix #15930) | 2026-12-22 |
| [`shadcn-ui/ui`](https://github.com/shadcn-ui/ui) | 131,813 | [#11744](https://github.com/shadcn-ui/ui/pull/11744) | fix(sidebar): expose aria-expanded state on SidebarTrigger | 2026-10-14 |
| [`vercel/next.js`](https://github.com/vercel/next.js) | 144,137 | [#98315](https://github.com/vercel/next.js/pull/98315) | fix(types): apply AppType generic parameters to App props instead of only pageProps (#42846) | 2026-09-07 |
| [`astral-sh/uv`](https://github.com/astral-sh/uv) | 93,965 | [#21495](https://github.com/astral-sh/uv/pull/21495) | fix(uv-fs): loop on EINTR during file lock acquisition (#15996) | 2026-09-06 |
| [`vercel/next.js`](https://github.com/vercel/next.js) | 144,137 | [#98284](https://github.com/vercel/next.js/pull/98284) | docs(contributing): recommend running pnpm build before pnpm dev on fresh clone | 2026-09-05 |
| [`shadcn-ui/ui`](https://github.com/shadcn-ui/ui) | 131,813 | [#11800](https://github.com/shadcn-ui/ui/pull/11800) | fix(separator): use data-[orientation=...] attribute selectors | 2026-09-05 |

---

## Agentic Systems Review & Root-Cause Triage Sprint (Dec 2026)

197 code-grounded contributions across 35 active Agentic Systems repositories (175 PR reviews, 20 source-verified root-cause Issue Triage comments, and 2 deep QA PR reviews), followed by 3 targeted fix PRs.

| PR Reviews (Rounds 1–4) | Root-Cause Issue Triage (Round 5) | Deep QA PR Reviews (Round 5) | Active Repositories |
| :---: | :---: | :---: | :---: |
| **175** | **20** | **2** | **35** |

| Domain | Repositories |
|---|---|
| **Frameworks & SDKs** | `huggingface/smolagents`, `crewAIInc/crewAI`, `agno-agi/agno`, `FoundationAgents/MetaGPT`, `Significant-Gravitas/AutoGPT`, `langchain-ai/langchain`, `langchain-ai/langgraph`, `openai/openai-agents-python`, `pydantic/pydantic-ai` |
| **Coding Agents & Tooling** | `All-Hands-AI/OpenHands`, `cline/cline`, `Aider-AI/aider`, `block/goose`, `microsoft/semantic-kernel`, `anthropics/claude-code`, `openai/codex`, `continuedev/continue` |
| **Memory, Research & Eval** | `topoteretes/cognee`, `assafelovic/gpt-researcher`, `promptfoo/promptfoo`, `confident-ai/deepeval`, `langgenius/dify`, `langflow-ai/langflow`, `coze-dev/coze-studio`, `OpenBMB/ChatDev` |
| **Orchestration & Infra** | `n8n-io/n8n`, `agentscope-ai/agentscope`, `google/adk-python`, `bytedance/deer-flow`, `SWE-agent/SWE-agent`, `BerriAI/litellm`, `openagents-org/openagents`, `2FastLabs/agent-squad`, `aiming-lab/AutoResearchClaw`, `langfuse/langfuse` |

**Follow-up Fix PRs:**
- [`confident-ai/deepeval#4414`](https://github.com/confident-ai/deepeval/pull/4414) — Fix lowercase `"list"` prompt-type check in `COPROProposer.a_propose_from_history` (#4410)
- [`topoteretes/cognee#7460`](https://github.com/topoteretes/cognee/pull/7460) — Handle missing `DocumentChunk_text` collection in `lesson_distances()` (#7458)
- [`OpenHands/OpenHands#21136`](https://github.com/OpenHands/OpenHands/pull/21136) — Reuse `parseEventTimestamp()` in transcript export to preserve UTC on offset-free timestamps (#21135)


---

## GSoC 2027 Top-5 Orgs Sprint (Dec 2026)

20 code-grounded PR reviews and 5 targeted fix PRs across five GSoC 2027 organizations: OWASP, Rocket.Chat, Kubeflow, Jenkins, and API Dash.

| PR Reviews (Rounds 8–9) | Fix PRs Opened (Rounds 7–8) | Organizations | OWASP/DockSec#436 |
| :---: | :---: | :---: | :---: |
| **20** | **5** | **5** | **APPROVED (12/12 CI)** |

| Domain | Repositories |
|---|---|
| **OWASP (3 reviews)** | `OWASP/Nest`, `OWASP/DockSec`, `OWASP/Agent-Security-Regression-Harness` |
| **Rocket.Chat (5 reviews)** | `RocketChat/Rocket.Chat` |
| **Kubeflow (5 reviews)** | `kubeflow/sdk` |
| **Jenkins (5 reviews)** | `jenkinsci/jenkins`, `jenkinsci/pipeline-dora-metrics-plugin`, `jenkinsci/workflow-cps-plugin` |
| **API Dash (2 reviews)** | `foss42/apidash` |

**Follow-up Fix PRs:**
- [`OWASP/DockSec#436`](https://github.com/OWASP/DockSec/pull/436) — Detect literal passwords in connection URLs such as `DATABASE_URL` (#435) — APPROVED, 12/12 CI green
- [`OWASP/DockSec#437`](https://github.com/OWASP/DockSec/pull/437) — Reuse `_final_user()` and `find_base_images()` in Dockerfile configuration score (#429)
- [`OWASP/Agent-Security-Regression-Harness#248`](https://github.com/OWASP/Agent-Security-Regression-Harness/pull/248) — Enforce dict/string memory-isolation scope boundaries (#212) — 199 passed
- [`OWASP/Nest#6445`](https://github.com/OWASP/Nest/pull/6445) — Pass `limit`/`offset` into `useIssueMutations` `refetchQueries` (#6441) — 65/65 Jest passed
- [`foss42/apidash#2099`](https://github.com/foss42/apidash/pull/2099) — Use `http` scheme for scheme-less localhost/IPv4 URLs in codegen (#2095) — 5/5 Flutter tests passed


---

## Repository Structure
```text
opensource/
├── .github/workflows/sync.yml    # Daily auto-sync + manual workflow_dispatch
├── scripts/sync_contributions.py # Fetches live PRs, issues, stars & languages
├── data/
│   ├── contributions.json        # Auto-generated JSON snapshot
│   └── curated.json              # Manual featured highlights & config
├── case-studies/                 # Deep-dive writeups for standout merged PRs
├── README.md                     # Executive dashboard & live badges
├── REPOS.md                      # Repository-by-repository contribution matrix
├── ALL_PRS.md                    # Complete PR archive (merged/open/closed)
├── ISSUES.md                     # External issues archive
└── CONTRIBUTIONS.md              # Detailed historical engineering log
```

---

## Support & Sponsorship
- **Ko-fi:** [ko-fi.com/sagarithm](https://ko-fi.com/sagarithm)
- **PayPal:** [paypal.me/thesagarithm](https://paypal.me/thesagarithm)
- **PhonePe / UPI (India):** `sagarithm@ybl`
