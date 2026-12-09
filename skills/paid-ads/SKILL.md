---
name: paid-ads
description: Paid advertising audits and operations across 12 platforms (Google, Meta, YouTube, LinkedIn, TikTok, Microsoft, Apple, Amazon, Reddit, Pinterest, Snapchat, X) using the upstream Paid Ads plugin. Use when Sernard asks for an ad audit, waste/budget diagnostics, or campaign reporting. READ-ONLY by default.
---

# Paid Ads

Use the upstream Paid Ads plugin (formerly Claude Ads) — free, open-source paid-media operations for Claude Code: source-grounded audits, deterministic waste/budget diagnostics, and versioned JSON reports across 12 ad platforms.

- Upstream repo: https://github.com/AgriciDaniel/claude-ads
- License: MIT. Stars: ~11,700 (verified Dec 9, 2026).
- Platforms: Google, Meta, YouTube, LinkedIn, TikTok, Microsoft, Apple, Amazon, Reddit, Pinterest, Snapchat, X.

## Install

In Claude Code:

```text
/plugin install paid-ads --marketplace agricidaniel/claude-ads
```

Or from a terminal:

```bash
claude plugin install paid-ads --marketplace agricidaniel/claude-ads
```

Invoke with `/paid-ads:ads ...` (for example `/paid-ads:ads audit google`). Full steps are in the upstream README.

## How to use it for Sernard

1. Install per the upstream README.
2. Work from ad account exports or API data Sernard provides. Run audits and diagnostics; report what is working, what is broken, and what to fix first.
3. **READ-ONLY by default.** The plugin never changes a live ad account without explicit approval, diff preview, and rollback checks — and this pack adds: never change a budget, bid, or campaign, and never spend money, without Sernard's explicit approval for that exact change.

## Catches — read this first

- **High-risk flag:** a reviewer flagged this pack as high-risk because it touches live ad accounts where real money moves. Treat every account change as a money decision. Audits and reports are safe; changes are not, until Sernard approves them one by one.
- Some platform connections need paid API access or ad-account credentials. Never ask Sernard for credentials in chat, and never store them in this repo.
- If the plugin reports that a marketplace copy is stale (`Plugin paid-ads not found`), update it first: `claude plugin marketplace update ai-marketing-hub-claude-ads` (per the upstream README).
