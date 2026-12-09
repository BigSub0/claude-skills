---
name: ai-search-visibility
description: Get Sernard's businesses cited by AI search engines (ChatGPT, Claude, Perplexity, Gemini, Google AI Overviews) using the upstream GEO SEO skill. Use when Sernard asks how to show up when people ask AI for recommendations.
---

# AI Search Visibility (GEO)

Use the upstream GEO SEO skill — GEO-first, SEO-supported optimization for AI-powered search engines (ChatGPT, Claude, Perplexity, Gemini, Google AI Overviews), while keeping traditional SEO foundations.

- Upstream repo: https://github.com/zubair-trabzada/geo-seo-claude
- License: MIT. Stars: ~12,200 (verified Dec 9, 2026).
- What it does: citability scoring, AI crawler analysis, brand authority, schema markup, platform-specific optimization, PDF reports.

## Install

```bash
curl -fsSL https://raw.githubusercontent.com/zubair-trabzada/geo-seo-claude/main/install.sh | bash
```

Or manually:

```bash
git clone https://github.com/zubair-trabzada/geo-seo-claude.git
cd geo-seo-claude
./install.sh
```

Windows (Git Bash): use `install-win.sh` from the same repo. Full steps are in the upstream README — read it before installing.

## How to use it for Sernard

1. Install per the upstream README.
2. Run it on betterbusinesssolutionsai.com and jarvissportsai.com: citability score, what AI crawlers can and cannot see, and what to fix so the business shows up when people ask AI for recommendations.
3. Report the fixes in plain order of impact. Apply fixes only with his approval.

## Catches

- The upstream README's market-growth claims (traffic growth percentages, market sizes) are the author's claims, not verified facts. Do not repeat them to Sernard as facts.
- Do not run the installer blindly: read the install script's README section first, and do not pipe a remote script to bash without Sernard knowing what it does.
