# Claude Skills — Sernard's Pack

A Claude Code skill pack for Sernard Gill's work. Main goal: **grow Jarvis Sports AI subscribers at jarvissportsai.com** — plus YouTube clipping, marketing for Better Business Solutions AI, and new-content playbooks for his YouTube channels.

Claude Code loads skills from this repo. Sernard's standing rules live in `CLAUDE.md` in this repo.

## Skills in this pack

### Jarvis growth (the priority)

| Skill | What it does |
|---|---|
| `jarvis-growth` | Subscriber funnel for jarvissportsai.com: clips → free sample → trial → $29.99/mo. Research cards only, never a pick. |

### Marketing (Nick Saraev's Claude Code packs — all verified live on GitHub Dec 9, 2026)

| Skill | What it does |
|---|---|
| `marketing-skills` | Conversion optimization, copywriting, email marketing, analytics — upstream `coreyhaines31/marketingskills` (~65,300 stars, MIT). |
| `brand-voice` | Brand voice, campaign planning, marketing automation via Anthropic's official `anthropics/knowledge-work-plugins` (marketing plugin). |
| `seo-audit` | Full SEO audits and website fixes via `AgriciDaniel/claude-seo` (~35,200 stars, MIT). |
| `ai-search-visibility` | Get cited by AI search (ChatGPT, Claude, Perplexity, Gemini) via `zubair-trabzada/geo-seo-claude` (~12,200 stars, MIT). |
| `paid-ads` | Paid ads across 12 platforms via `AgriciDaniel/claude-ads` (~11,700 stars, MIT). Read-only by default — never changes a live ad account without explicit approval. |

### YouTube clipping

| Skill | What it does |
|---|---|
| `youtube-clipping` | Turn long videos into short clips with yt-dlp + AutoClip (already installed and verified). |

### New-content engine (for monetizable channels)

| Skill | What it does |
|---|---|
| `new-content-engine` | General engine for any named channel: audit what works, clip long videos into Shorts, titles/descriptions, cadence, monetization checklist. |
| `movie-man` | **The Movie Man For You** (YouTube, Instagram, TikTok) — **PRIORITY channel.** Faceless voiceover: rankings/explainers/box-office, cadence, funnel to Jarvis via sports-movie crossovers. |
| `just-watch` | **Just Watch** (YouTube) — audit-first playbook; exact format to be confirmed by audit. |
| `four-all-buddies` | **4 All Buddies** (YouTube) — audit-first playbook; exact format to be confirmed by audit. |
| `now-wait-a-damn-minute` | **Now Wait a Damn Minute** (YouTube) — audit-first; name suggests reaction/commentary (confirm by audit). |
| `your-ai-machine` | **Your AI Machine** (YouTube) — audit-first; name suggests AI tools/tech (confirm by audit). |
| `after-the-views` | **After the Views** (YouTube) — audit-first; name suggests post-view commentary (confirm by audit). |
| `trap-daddy` | **Trap Daddy** (YouTube, its own channel) — audit-first; name suggests trap music / Atlanta culture (confirm by audit). Separate from Gadgets with Gabby. |
| `gadgets-with-gabby` | **Gadgets with Gabby** (YouTube, its own channel) — audit-first; name suggests gadget reviews hosted by Gabby (confirm by audit). Separate from Trap Daddy. |
| `cats-shorts` | Cats channel (TikTok, name not yet given) — original cat footage cut into vertical shorts. TikTok posting is Clyde's job; this skill creates the material. |

### Instagram playbooks (Instagram posting is Beacon's job — these skills create the material)

| Skill | What it does |
|---|---|
| `trap-daddy-series` | **Trap Daddy Series** (Instagram) — audit-first series playbook; Reels, grid, Stories, cadence. Separate from the Trap Daddy YouTube channel. |
| `your-ai-machines` | **Your AI Machines** (Instagram, plural "Machines") — audit-first AI tools/tech playbook. Distinct from "Your AI Machine" (YouTube, singular). |
| `gadgets-with-gabby-ig` | **Gadgets_with_Gabby** (Instagram, handle with underscores) — audit-first gadget-review playbook. Distinct from the Gadgets with Gabby YouTube channel. |

### TikTok content (TikTok posting is Clyde's job — this skill creates material for him)

| Skill | What it does |
|---|---|
| `tiktok-content` | TikTok content ideas for Your AI Machine, The Movie Man For You (PRIORITY), and the cats channel (name not yet given). Finished clips + captions + hashtags + sound notes for Clyde to post. |

## How the upstream packs were verified

Each upstream repo was checked live on GitHub on Dec 9, 2026: real repo, star count, and license (all MIT except Anthropic's official plugins repo). Install commands in each skill come from the upstream README. Nothing was invented — if a skill says "follow the upstream README," that is because the exact install step was not captured here.

Known catches (from the Dec 6 review):
- These skills run in Claude Code, not in Beacon. Beacon wrote this pack; Claude Code runs it.
- Some features need paid API keys (ad platforms, some SEO data extensions, LLM moment-picking for clipping).
- The paid-ads pack was flagged by a reviewer as high-risk: it touches live ad accounts. It is read-only by default, and this pack forbids any account change without Sernard's explicit approval.

## Nick Saraev sweep (Dec 9, 2026)

- Instagram @morenicksaraev: 25 most recent posts scanned Dec 6; 4 newer posts (Dec 7–9) checked Dec 9 — 15 Gemini UI repos, Garry Tan's GStack/GBrain knowledge-brain post, a free-models website post, and 5 Claude Code plugins (Playwright, OmniRoute, Headroom, Humanizer, Marketing Skills). The plugin repos and the free-models site could not be verified from the captions alone (no repo names or links given), so they are NOT skills in this pack — they are noted here as unverified leads, not facts.
- YouTube (Nick Saraev, ~654K subscribers, daily): top videos are long-form "full course" masterclasses tied to a money-making build (Claude Code Full Course, 3M views) plus rapid trendjacking on AI model drops. That pattern — one exhaustive course + fast trend videos — is built into the `new-content-engine` skill.

## Install (on Sernard's computer, in Claude Code)

```bash
git clone https://github.com/BigSub0/claude-skills.git
```

## Loading the skills

1. Clone the repo above (or `git pull` if you already have it).
2. In Claude Code, install the upstream plugin packs each skill points to — each `SKILL.md` gives the exact command (for example, the paid-ads skill installs with `/plugin install paid-ads --marketplace agricidaniel/claude-ads`).
3. Copy this pack's own skills into Claude Code's skills folder, or open Claude Code in the repo directory so it can read them. The skills live at `skills/<name>/` in this repo:
   - Personal (all projects): copy each `skills/<name>/` folder to `~/.claude/skills/`
   - One project only: copy to `<project>/.claude/skills/`
4. Restart Claude Code (or start a new session). Ask it to list its skills to confirm they loaded.
5. The `CLAUDE.md` at the root of this repo carries Sernard's standing rules — copy it into a project as `CLAUDE.md` (or keep it here as the reference) so Claude Code follows those rules in that project.

## Still needed from Sernard

- Cats TikTok channel name (only TikTok name still missing — Your AI Machine and The Movie Man For You are confirmed on TikTok).
- Channel + first video + LLM-key-or-Whisper decision for the clipping workflow.
- Audits for Just Watch, 4 All Buddies, Now Wait a Damn Minute, Your AI Machine, After the Views, Trap Daddy, and Gadgets with Gabby — each playbook starts with an audit because the exact format of each channel is confirmed by evidence, not assumed from the name.

## License rules (standing)

Only Sernard's own footage, CC BY footage (with credit), or public-domain footage. Posted or public to watch does not mean free to use. See `CLAUDE.md`.
