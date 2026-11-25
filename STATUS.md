# Status: kdp-series-blurb-suite

## What was built

A Python CLI tool and library for checking book series description quality consistency.

**Package**: `kdp-series-blurb-suite`  
**Version**: 0.1.0  
**License**: MIT License (Copyright (c) 2026 Asdale Dynamics, LLC)  

### Checking features

- **Hook voice consistency** — Detects formal academic phrasing vs. friendly plain English connectors (like, so, step, try, let's)
- **Age-appropriate keywords** — Flags advanced technical terms (neural network, algorithm, API, etc.) for ages 8-12, and both advanced and babyish terms (potty, see spot run, etc.) for ages 13-18
- **Character count limits** — Checks description length against configurable limits (default: 500 characters)
- **Markdown/HTML formatting** — Validates balanced HTML tags that could render incorrectly

### CLI usage

```bash
# Install
pip install -e .

# Check a description from text argument
kdp-check "Step by step, like a friend would learn AI"

# Check from stdin (pipe)
echo "Your description" | kdp-check

# With options
kdp-check "Your description" --max-chars 300 --age-range 13-18
```

### Python API

```python
from kdp_series_blurb_checker import run_all_checks

results = run_all_checks("Step by step, like a friend would learn AI")
# Returns dict: {check_name: [CheckResult, ...]}
```

## How to run it

```bash
# From the project folder
pip install -e .

# Run checks
kdp-check "Your book series description here"

# Or as a module
python3 -m kdp_series_blurb_checker "Your description"
```

## Verification results

All 13 pytest tests pass:

- `test_check_result_dataclass` — CheckResult dataclass structure
- `test_check_hook_voice_friendly` — Friendly voice passes
- `test_check_hook_voice_formal` — Formal voice flagged
- `test_check_hook_voice_no_patterns` — No patterns nudges user
- `test_check_age_appropriate_keywords_8_12_too_advanced` — Advanced keywords flagged for 8-12
- `test_check_age_appropriate_keywords_8_12_ok` — Simple language passes for 8-12
- `test_check_age_appropriate_keywords_13_18_too_advanced` — Advanced keywords flagged for 13-18
- `test_check_age_appropriate_keywords_13_18_too_babyish` — Babyish keywords flagged for 13-18
- `test_check_age_appropriate_keywords_13_18_ok` — Appropriate language passes for 13-18
- `test_check_character_count_within_limit` — Within limit passes
- `test_check_character_count_over_limit` — Over limit fails
- `test_run_all_checks_basic` — All check types run
- `test_run_all_checks_character_count_fail` — Character count failure detected

## Known gaps

- Hook voice detection currently only checks for pattern frequency, not stylistic quality
- Age-appropriate keyword lists are hardcoded and not extensible via configuration
- HTML tag balancing is basic (does not handle nested tags, attributes, or markdown syntax like `**bold**`)
- No config file support for custom keyword lists or check thresholds
- CLI does not support reading description from a file path (only stdin or argument)
- Test coverage could be expanded with edge cases for each check type

## For

**Dylan Asdale** — registered nurse turned AI author and founder of ASDALE DYNAMICS, LLC (Indiana, formed Oct 2026). His book *The Massive AI Manual* and hub site [dylanasdale.github.io](https://dylanasdale.github.io) explain AI "like a friend would": plain English, step by step, never condescending.

**LLC focus**: beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.

**This is for**: Dylan's target audiences including beginner AI learners, open-source app users, KDP authors, small-business owners, healthcare workers (education only), and accessible life-admin helpers.

## Style

clear, warm, polished, tested, local-first, no secrets or personal data.