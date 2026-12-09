---
name: brand-voice
description: Brand voice, campaign planning, and marketing automation using Anthropic's official Knowledge Work Plugins (marketing plugin). Use when Sernard asks for brand voice, campaign plans, content drafts, or competitive briefs.
---

# Brand Voice & Campaigns

Use Anthropic's official Knowledge Work Plugins — the **marketing** plugin covers drafting content, planning campaigns, enforcing brand voice, briefing on competitors, and reporting performance across channels.

- Upstream repo: https://github.com/anthropics/knowledge-work-plugins
- Source: Anthropic's own GitHub. The repo hosts 11 role plugins (productivity, sales, customer-support, product-management, marketing, legal, finance, data, enterprise-search, bio-research, cowork-plugin-management).
- Install in Claude Code:

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install marketing@knowledge-work-plugins
```

## How to use it for Sernard

1. Install the marketing plugin with the commands above.
2. Set the brand voice for each business before drafting:
   - **Better Business Solutions AI** — plain, direct, Atlanta local-business consultancy. No hype, no invented results.
   - **Jarvis Sports AI** — research language only. Never "pick" language, never sportsbook lines.
   - **The Movie Man For You** — movie-fan voice: direct, fun, opinionated, spoiler-aware.
3. Campaigns: plan the campaign, draft the assets, then stop for Sernard's review before anything is published or sent.
4. Connectors in the plugin (Slack, Canva, Figma, HubSpot, Amplitude, Notion, Ahrefs, SimilarWeb, Klaviyo) are optional — only wire up a connector Sernard actually uses, and only with his approval.

## Catches

- The plugins are generic starting points. Customize the brand voice and workflows to how Sernard actually works — do not assume his tools or terminology.
- Pull requests to the upstream repo are not actively maintained; this skill points at it, it does not fork it.
