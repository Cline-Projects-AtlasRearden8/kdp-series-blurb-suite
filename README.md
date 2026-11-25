# kdp-series-blurb-suite

Python CLI that checks book series descriptions for consistent hook voice, age-appropriate keywords, character count limits, and markdown/HTML formatting. Includes pytest tests.

## About

**Dylan Asdale** is a registered nurse turned AI author and founder of **ASDALE DYNAMICS, LLC** (Indiana, formed Oct 2026). His book [The Massive AI Manual](https://dylanasdale.github.io) and hub site [dylanasdale.github.io](https://dylanasdale.github.io) explain AI "like a friend would": plain English, step by step, never condescending.

**LLC focus**: beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.

**Who this is for**:
- Substantive beginner manuals: AI tools, agents/MCP, local AI, free AI coding, GitHub, automation, privacy
- Open-source apps and templates: prompt tools, local-LLM utilities, MCP servers, agent skills
- Small-business and author tools: KDP/book publishing, marketing, reselling (eBay/Amazon), bookkeeping
- Accessible life-admin helpers: paperwork organizers, budgeting, low-energy productivity (ADHD-friendly)
- Healthcare-worker AI aids (education only, never medical advice)
- Fun extras: gaming (FFXIV) and chess tools

## Style

clear, warm, polished, tested, local-first, no secrets or personal data.

## Contents

- `kdp_series_blurb_checker/` — Python package with CLI and core checking logic
- `tests/` — pytest tests
- `LICENSE` — MIT License
- `README.md` — this file
- `pyproject.toml` — package configuration

## Quick Start

```bash
# Install
pip install -e .

# Run the CLI
kdp-check "Your book series description here"

# Or as a module
python -m kdp_series_blurb_checker "Your book series description here"
```

## License

MIT License. See `LICENSE` for full text. Copyright (c) 2026 Asdale Dynamics, LLC.