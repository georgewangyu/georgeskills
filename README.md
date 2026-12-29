# georgeskills

Modular execution skills and reusable tooling for the liferepo personal
operating system. Where `liferepo` defines what to do, `georgeskills` defines
how to do it.

---

## Philosophy

An AI assistant is only as capable as the tools it can invoke. Skills in this
repo are modular, single-purpose building blocks — each with a clear trigger,
defined inputs, a workflow, and an output contract. The AI loads a skill by
name, follows the workflow, and produces the expected output without needing
bespoke instructions every time.

Design rules:

- **One responsibility per skill.** A skill does one kind of work. Complex
  tasks are handled by composing multiple skills in sequence.
- **No hardcoded private data.** Skills use generic placeholders and resolve
  private state via environment variables or the private repo pointer config.
  Personal account handles, tokens, and paths stay in the private repo.
- **Trigger-driven.** Each skill defines exactly when to use it. The AI
  selects the right skill from the trigger conditions, not from keyword
  matching on the skill name.
- **Output contracts.** Every skill specifies what it produces and where. This
  makes skill output predictable and composable.

---

## Structure

```
georgeskills/
  AGENTS.md                    ← session bootstrap
  README.md                    ← this file
  MEMORY_TAGS.md               ← canonical tag vocabulary for memory extraction
  MIGRATION_QUEUE.md           ← pending migrations from private repo to skills
  skills/
    <skill-name>/
      SKILL.md                 ← skill definition (trigger, inputs, workflow, output)
      scripts/                 ← optional supporting scripts
  scripts/
    bootstrap_private_repo.py  ← scaffold a new private repo from liferepo templates
    sync-to-codex.sh           ← symlink skills into ~/.codex/skills/
    sync-to-agents.sh          ← symlink skills into ~/.agents/skills/
  templates/
    SKILL_TEMPLATE.md          ← template for new skills
```

---

## Skill Catalog

### Current Highlights

These are the skill clusters that have been moving fastest recently:

- **Books and reading workflows:** `apple-books-export-ops` exports Apple Books
  annotations; `book-note-quality-ops` checks whether book notes are
  public-ready before they feed a catalog or Books Radar-style site. Private
  live reading-note workflows should live in private overlay repos.
- **Social-video strategy and discovery:** hook selection, talking points,
  platform checks/transcription, trend research, and watchlists remain here.
  The cohesive editing and production skill stack now lives in the sibling
  `george-video-ops` domain package.
- **Voice and writing:** `voice-calibration-ops` builds a source-derived voice
  profile and applies it to posts, essays, emails, and launch notes.
- **Repo and workflow quality:** `repo-readme-onboarding-ops`,
  `decision-gate-ops`, `live-proof-gate-ops`, and
  `agent-eval-harness-ops` turn recurring judgment calls into inspectable
  rubrics, proof gates, and README/onboarding passes.
- **Local operations:** `mac-storage-cleanup-ops` and `disk-space-ops` separate
  safe-ish cleanup candidates from review-first app data.
- **Frontend and catalog work:** `public-website-foundation-ops`,
  `frontend-catalog-design-ops`, `frontend-art-direction-ops`,
  `frontend-polish-pass-ops`, and `video-companion-page-ops` support public
  websites, catalogs, companion pages, and polished frontend prototypes.

- **Clothing imagery:** `clothing-cutout-ops` creates consistent transparent garment sprites from photo/video references, with construction and hanger checks.

### Data Exports

| Skill | Description |
|---|---|
| `exports-ops` | Umbrella skill for multi-source export pipelines. Use when no more specific export skill applies. |
| `apple-notes-export-ops` | Export Apple Notes into private markdown artifacts for journaling and context-building. |
| `apple-books-export-ops` | Explain and run Apple Books highlights, notes, and bookmarks export into private markdown drafts. |
| `book-note-quality-ops` | Evaluate public-ready book recommendation notes for substance, source safety, section consistency, and copyable markdown quality. |
| [`email-ops`](skills/email-ops/README.md) | Install a local-first Gmail workflow: connector or own OAuth setup, whole-thread triage, local drafts and exact-approved replies. |
| `calendar-ops` | Work with the Google Calendar export pipeline for schedule context and day planning. |
| `cursor-chat-export-ops` | Export Cursor chats into private artifacts for search, review, and context recovery. |

### Social Media

| Skill | Description |
|---|---|
| `voice-calibration-ops` | Build or apply a source-derived writing voice profile, then draft or revise prose so it matches real samples instead of generic AI style. |
| `x-check-xbot` | Pull X/Twitter home and latest feeds with the native xbot engine. Summarizes signal themes. |
| `x-post-xbot` | Post to X/Twitter through the local xbot official API path after public-safety and approval checks. |
| `x-post-ops` | Legacy Bird-based daily X drafting/posting workflow; prefer `x-post-xbot` for approved publishing. |
| `cross-platform-video-publishing-ops` | Publish an approved video across a creator-defined destination set, preserve Instagram ingest quality with measured compression-survival QA, use TikTok Studio and the canonical RedNote website when selected, prepare an approved CTA-led X trailer when a long master exceeds current limits, and require per-platform live proof. |
| `x-check-bird` | Deprecated legacy Bird fallback for explicit baseline or blocked-xbot cases only. |
| `tiktok-check-ops` | Check TikTok account or video public metadata and recent content. |
| `tiktok-transcribe-ops` | Transcribe a TikTok video to text, preferring captions or subtitles before local audio fallback. |
| `instagram-check-ops` | Check Instagram account or post public status and profile metadata. |
| `instagram-transcribe-ops` | Transcribe an Instagram Reel or video post to text, preferring subtitles before local audio fallback. |
| `instagram-carousel-ops` | Create branded Instagram carousel assets, including PNG posters, short MP4 motion pages, editable references, and posting notes. |
| `social-screen-control-ops` | Use Codex Computer Use for bounded logged-in visual checks on social-media pages when CLI or Playwright paths are blocked. |
| `social-motion-diagram-ops` | Create Excalidraw-style static diagrams and short looping motion assets for LinkedIn/X/social drafts. |
| `social-hook-selection-ops` | Select and adapt high-fit hooks for TikTok, Instagram Reels, YouTube Shorts, and short-form video ideas. |
| `shortform-talking-points-ops` | Choose a minimal viable short-form script engine, define its central open loop, and create a natural point-form TikTok, Reels, or Shorts outline. |
| `youtube-check-ops` | Check YouTube channel or video public metadata. Falls back to lightweight public probes. |
| `youtube-transcribe-ops` | Transcribe a YouTube video. Prefers existing subtitles; falls back to local Whisper. |
| `durable-transcript-archive-ops` | Preserve transcripts and source media into a durable archive with provenance and cleanup notes. |
| `social-video-archive-ops` | Archive reference videos from social platforms outside active repos, with provenance notes and repo-side symlinks. |
| `niche-video-watchlist-ops` | Run targeted YouTube/TikTok bot sweeps for niche search lanes and creator watchlists. |
| `account-video-watchlist-ops` | Track a private list of niche creator accounts for new high-view videos worth emulating. |
| `broad-video-trend-radar-ops` | Run broad cross-platform trend sweeps for high-multiplier short-form formats outside a narrow niche. |
| `video-companion-page-ops` | Create local HTML/blog-style companion pages for educational videos with clickable sources, screenshots, diagrams, and talking outlines. |
| `static-note-share-ops` | Publish selected local notes, transcripts, or research docs as sanitized static share pages with explicit redaction and deployment gates. |

### Research

| Skill | Description |
|---|---|
| `news-heat-check-ops` | Score current news virality, follower-adjusted breakout, cross-platform spread, and audience fit to decide whether a story is worth covering now. |
| `market-landscape-research-ops` | Map a software or app market: categories, leading products, pricing, user segments, upstarts. |
| `revenue-signal-research-ops` | Estimate which apps or SaaS products are likely making meaningful revenue from public signals. |
| `asymmetric-revenue-case-study-ops` | Produce single-company case studies for small-team or under-the-radar products with disproportionate revenue signals. |
| `breakout-signal-research-ops` | Find products with asymmetric traction relative to their starting base — the low-follower breakout pattern. |
| `person-ignition-case-study-ops` | Research how a public creator, founder, builder, or operator got their first major audience, reputation, or open-source traction spike. |
| `customer-pain-mining-ops` | Mine reviews, forums, and App Store comments for repeated user pain points and unmet needs. |
| `product-hunt-trends-ops` | Scout Product Hunt launches for interesting products, breakout signals, positioning patterns, and market ideas. |
| `github-trends-ops` | Fetch and analyze GitHub trending repositories to surface daily or weekly developer-signal clusters. |
| `ignitionbot-trend-radar-ops` | Run IgnitionBot scored trend sweeps across developer, social, video, RSS, web, and watchlist sources. |
| `yc-company-scouting-ops` | Scout YC companies, batches, and Launch YC posts for standout startups, batch themes, and useful product ideas. |
| `deep-exploration-ops` | Exploration artifact processing and framework distillation support. |
| `closed-source-product-reconstruction-ops` | Inspect public closed-source products to infer stack, frontend/API/backend patterns, open-source analogues, and rebuild plans. |

### Product / Business

| Skill | Description |
|---|---|
| `idea-wedge-selection-ops` | Turn market and pain research into a concrete product direction: wedge, target user, why-now thesis. |
| `product-ignition-critique-ops` | Critique product ideas for pain legibility, ignition events, capture loops, and post-spike survival. |
| `saas-template-fit-ops` | Map a chosen SaaS idea to the right template shape: account model, billing, architecture constraints. |
| `naming-ops` | Generate and screen brandable company, product, and SaaS names with domain and trademark checks. |
| `sales-discovery-email-ops` | Generate respectful first-touch outbound lead messages for sales discovery and consulting outreach. |
| `sales-message-evaluator-ops` | Evaluate first-touch lead messages against buyer specificity, pain clarity, offer strength, CTA, tone, and reply likelihood. |
| `calcom-consultation-offer-ops` | Create, update, publish, and live-verify Cal.com consultation offers, recurring schedules, intake fields, conferencing, and payment wording. |
| `resend-ops` | Set up or maintain Resend email integration, env wiring, and deployment-secret configuration. |
| `stripe-ops` | Reusable local Stripe setup workflow using shared private credentials, Stripe CLI, and the installed upstream Stripe skills. |
| `tax-filing-ops` | Build a repeatable tax-prep workflow with checklist automation, product-specific filing runbooks, and human-reviewed submission gates. |

### Design

| Skill | Description |
|---|---|
| `public-website-foundation-ops` | Start or harden public websites with the required README, design, AGENTS, env, source/data, intake/lead capture, and verification contracts before implementation drifts. |
| `website-page-planning-ops` | Turn a rough site concept into a concrete page plan with section structure and CTA map before design starts. |
| `frontend-art-direction-ops` | Build visual direction for a product UI: style references, typography, color tokens, layout and motion rules. |
| `frontend-catalog-design-ops` | Start catalog-first frontend prototypes for searchable indexes, libraries, radars, directories, and contribution-backed resource hubs. |
| `website-github-issue-form-ops` | Add or retrofit bottom-page GitHub-backed request, contribution, feedback, or audience intake forms with server-side issue creation. |
| `installable-skill-lead-gate-ops` | Add a Books/Loops-style email unlock before showing installable skill commands, with Supabase lead storage and repo-star activation. |
| `frontend-polish-pass-ops` | Final polish pass: responsiveness, accessibility, hierarchy, interaction quality, and perceived performance. |
| `frontend-e2e-evaluator-ops` | End-to-end frontend evaluation for real user journeys, fake controls, link integrity, screenshots, responsive fit, and launch confidence. |
| `pencil-design-orchestration-ops` | Run a repeatable Pencil MCP design workflow from the coding agent through to frontend handoff. |
| `disk-space-ops` | Inspect disk usage, highlight large folders/files, and suggest conservative cleanup targets with risk framing. |
| `mac-storage-cleanup-ops` | Evaluate recurring macOS cleanup candidates, separate safe-ish caches/logs from review-first app data, and guide conservative cleanup passes. |

### Journal and Workflow

| Skill | Description |
|---|---|
| `journal-ops` | Reusable journal ingestion, prep, and derived-context generation logic. |
| `later-queue-orchestrator-ops` | Orchestrate later queues: classify routing, prepare decision-ready briefs, promote work, and enforce proof gates. |
| `later-queue-triage-ops` | Convert deferred work queues into source-first decision cards with fit, risk, proof, blockers, and next action. |
| `live-proof-gate-ops` | Define proof-before-done gates for agent workflows, automations, integrations, and queued work. |
| `decision-gate-ops` | Evaluate meaningful operational, automation, product, workflow, or personal execution decisions with constraints, proof thresholds, reversible defaults, and future principles. |
| `strategic-capacity-allocator` | Interview a person about vision, constraints, evidence, and competing priorities, then recommend an auditable sprint allocation with confidence, opportunity-cost, floor, and cap controls. |
| `personal-vision-interview-ops` | Guide a private, one-question-at-a-time interview and synthesize the answers into a personal vision and decision gate without inventing certainty. |
| `codex-thread-hygiene-ops` | Organize Codex conversations, review cleanup candidates, and verify authorized local pin changes across ambiguous local/hosted records. |
| `skill-forge-ops` | Mine journals, transcripts, PRs, commits, scripts, and agent notes for workflows worth turning into reusable skills. |
| `agent-eval-harness-ops` | Design lightweight eval harnesses for coding or workflow agents, including rubrics and failure taxonomies. |
| `bitter-lesson-check-ops` | Sort agent scaffolding (skills, rules, lints, evals, harnesses) into durable vs temporary with a "10x smarter model" test, and rank where to invest. |
| `repo-readme-onboarding-ops` | Audit and improve repository READMEs and GitHub About metadata for clearer first impressions, quickstarts, usage proof, and contribution onboarding. |
| `rental-search-due-diligence-ops` | Run bounded rental-search due diligence with ranked shortlists, tour questions, risk checks, and stop conditions. |
| `health-ops` | Health data ingestion and derived analytics workflows (Apple Health pipeline). |
| `memory-ops` | Structured memory extraction, validation, promotion, and document salience indexing. |
| `knowledge-ops` | Maintain compiled knowledge pages between raw source artifacts and compact structured memory. |
| `utility-ops` | Resume conversion, PDF text helpers, repo summary generation, and frontmatter backfills. |
| `pdf-reconstruction-ops` | PDF and image text extraction and OCR pre-processing. |

### Career

| Skill | Description |
|---|---|
| `resume-creation-ops` | Orchestrate the complete resume workflow: evidence intake, role variants, template selection, one-page generation, and final ATS and visual QA. |
| `resume-role-tailoring-ops` | Tailor resumes to a target JD, company, role family, and ATS keyword plan while preserving truthful evidence. |
| `resume-formatting-ops` | Build readable resume PDFs and enforce evidence-dense one-page fit with deterministic utilization checks. |
| `resume-ats-validation-ops` | Validate parser order, keyword coverage, truthful evidence, required content, and one-page utilization. |

### Legacy / Maintenance

| Skill | Description |
|---|---|
| `aida-ops` | Maintenance-only Aida bookkeeping and audit tooling. Aida itself is no longer an active workspace project. |

---

## Installation

### 1. Clone

```bash
git clone https://github.com/<user>/georgeskills
```

Place it as a sibling of `liferepo` and your private repo:

```
Workspace/
  liferepo/
  georgeskills/
  <private-repo>/
```

### 2. Enable git hooks

```bash
git config core.hooksPath .githooks
chmod +x .githooks/commit-msg .githooks/pre-commit
```

The same public-safety check runs in CI over every tracked file (`python3 .githooks/public-safety-check.py --tree`), so a clone without hooks is still checked on push.

### Run the checks locally

```bash
pip install -r requirements-dev.txt
ruff check .
pytest -q
```

CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) runs the same three on every push, on macOS with Python 3.9 and 3.12.

### 3. Sync skills to your AI assistant

For Codex:
```bash
./scripts/sync-to-codex.sh
```
This symlinks each skill directory from `skills/` into `~/.codex/skills/`.

For assistants that discover Agent Skills from `~/.agents/skills/`:
```bash
./scripts/sync-to-agents.sh
```
This symlinks this public repository's skills into `~/.agents/skills/`. Private
or domain-specific repositories remain responsible for their own installation
and are not named or traversed by this public helper.

After adding a new skill, re-run the relevant script and restart your AI assistant session so the skill list refreshes.

### 4. Install transcription dependencies (optional)

If you want the local Whisper transcription pipeline (Apple Silicon):

```bash
python3 scripts/transcription/bootstrap_mlx_runtime.py \
  --runtime-dir <durable-runtime-path> \
  --cache-dir <durable-huggingface-cache> \
  --python /opt/homebrew/bin/python3.13
```

Record `MLX_WHISPER_RUNTIME` and `HF_HOME` in
`~/.config/georgeskills/mlx-whisper.env`, then use
`scripts/transcription/run_mlx_transcriber.sh`. Requires native ARM64 Python;
do not use an x86_64 uv-managed interpreter on Apple Silicon.

If the machine has a program that queues heavy jobs, set `MLX_WHISPER_GUARD` in
the same file to its path. The transcriber then runs as `<program> -- <command>`.

---

## Adding a New Skill

1. Create a folder under `skills/<skill-name>/`.
2. Copy `templates/SKILL_TEMPLATE.md` to `skills/<skill-name>/SKILL.md`.
3. Fill in all sections: trigger, inputs, workflow, output contract, guardrails.
4. Add YAML frontmatter with at least `name`, `description`, and
   `metadata.memory_tags`.
5. Run `./scripts/sync-to-codex.sh` and restart your AI assistant.
6. Update the skill catalog table in this README.

### Skill header example

```yaml
---
name: my-skill-ops
description: One-line description of what this skill does and when to use it.
metadata:
  memory_tags:
    - domain:my-domain
    - workflow:my-workflow
    - inputs:web
    - outputs:status-report
    - risk:low
---
```

### Reusability rules

- Do not hardcode usernames, emails, account IDs, or private defaults.
- Use generic placeholders such as `exampleuser`, `<target>`, or `<private-repo>`.
- Put user-specific wrappers and defaults in the private repo.
- When documenting examples, use public-safe sample data.

---

## Private Repo Bootstrap

To scaffold a new private repo from liferepo templates:

```bash
# Guided interactive setup
python3 scripts/bootstrap_private_repo.py --name my-private-repo --create --interactive

# Non-interactive with all modules
python3 scripts/bootstrap_private_repo.py \
  --name my-private-repo \
  --create \
  --init-journal \
  --init-resume \
  --init-exports
```

See `liferepo/docs/PRIVATE_REPO_SETUP.md` for full prerequisites and
integration setup (Gmail API, Google Calendar API, Apple Notes).

---

## Notes

- `~/.codex/skills/` is machine-level, not workspace-local.
- This repo is the editable source of truth for the skills it contains.
- Cohesive domain packages may own their own skill families; the local video
  editing/production family is maintained in sibling `george-video-ops`.
- Skills that reference `<private-repo>` resolve the path via the
  `LIFEREPO_PRIVATE_ROOT` environment variable or the pointer config at
  `liferepo/.liferepo/local/private_repo.json`.
