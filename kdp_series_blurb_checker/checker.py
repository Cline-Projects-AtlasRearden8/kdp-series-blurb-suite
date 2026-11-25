"""Core checking logic for book series descriptions."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class CheckResult:
    """Result of a single check on a description."""
    name: str
    passed: bool
    message: str
    suggestion: Optional[str] = None


# Age-appropriate keyword lists

# Keywords considered too advanced for ages 8-12 (middle grade)
_ADVANCED_KEYWORDS_8_12 = {
    "neural network",
    "deep learning",
    "algorithm",
    "artificial intelligence",
    "machine learning",
    "API",
    "deployment",
    "container",
    "microservice",
}

# Keywords considered too babyish for ages 13-18 (YA)
_BABYISH_KEYWORDS_13_18 = {
    "potty",
    "mommy",
    "daddy",
    "baby",
    "nap",
    "see spot run",
    "touch and feel",
}


def _age_appropriate_keywords(age_range: str) -> dict[str, set[str]]:
    """Return dict of restricted keyword sets for the given age range."""
    if age_range == "8-12":
        return {"too_advanced": _ADVANCED_KEYWORDS_8_12}
    if age_range == "13-18":
        return {
            "too_advanced": _ADVANCED_KEYWORDS_8_12,
            "too_babyish": _BABYISH_KEYWORDS_13_18,
        }
    return {"too_advanced": set(), "too_babyish": set()}


# Hook voice consistency

# Patterns that indicate a "friend-like, plain English" hook voice.
_FRIENDLY_HOOK_PATTERNS = [
    r"\b(like|so|just|actually|really)\b",
    r"\b(step|try|let's|let us)\b",
    r"\b(don't|can't|won't)\b",
]

# Patterns that indicate a more formal/academic voice.
_FORMAL_HOOK_PATTERNS = [
    r"\b(furthermore|moreover|thus|hence|therefore)\b",
    r"\b(in order to|subsequently|consequently)\b",
    r"\b(significant|notable|paramount)\b",
]


def check_hook_voice(text: str) -> CheckResult:
    """Check for consistent hook voice in the description.

    A friendly/plain-English hook voice uses casual connectors
    (like, so, just, actually, really, step, try, let's).
    Formal academic patterns are flagged as inconsistent with
    the expected friendly voice.
    """
    text_lower = text.lower()
    friendly_hits = sum(1 for p in _FRIENDLY_HOOK_PATTERNS if re.search(p, text_lower))
    formal_hits = sum(1 for p in _FORMAL_HOOK_PATTERNS if re.search(p, text_lower))

    if formal_hits > friendly_hits and formal_hits > 0:
        return CheckResult(
            name="hook-voice",
            passed=False,
            message=(
                "Hook voice seems formal ({} formal patterns found). "
                "Use plain English, friendly phrasing like 'like', 'so', 'step by step'."
            ).format(formal_hits),
            suggestion=(
                "Rewrite in a friendlier, more conversational tone. "
                "Avoid words like 'furthermore', 'consequently', 'therefore'."
            ),
        )

    # If no friendly patterns at all, nudge the user
    if friendly_hits == 0 and formal_hits == 0:
        return CheckResult(
            name="hook-voice",
            passed=False,
            message=(
                "No clear hook voice detected. "
                "Consider adding friendly phrasing: 'like', 'so', 'step', 'try', 'let's'."
            ),
            suggestion="Add some friendly connectors like 'like', 'so', or 'step by step' to ground the reader.",
        )

    return CheckResult(name="hook-voice", passed=True, message="Hook voice looks consistent and friendly.")


# Age-appropriate keywords

def check_age_appropriate_keywords(
    text: str,
    age_range: str = "8-12",
) -> List[CheckResult]:
    """Check for age-inappropriate keywords in the description.

    For ages 8-12: flags advanced technical terms (neural network, algorithm, etc.)
    For ages 13-18: flags both advanced terms and babyish terms (potty, see spot run, etc.)
    """
    restrictions = _age_appropriate_keywords(age_range)
    results: List[CheckResult] = []

    if "too_advanced" in restrictions:
        found = [w for w in restrictions["too_advanced"] if w in text.lower()]
        if found:
            results.append(
                CheckResult(
                    name="age-appropriate-keywords",
                    passed=False,
                    message=(
                        "Words too advanced for ages {}: {}. "
                        "Use simpler language suitable for the target age."
                    ).format(age_range, ', '.join(found)),
                    suggestion=(
                        "Replace advanced terms with simpler explanations. "
                        "Example: 'neural network' -> 'computer brain that learns'."
                    ),
                )
            )

    if age_range == "13-18" and "too_babyish" in restrictions:
        found = [w for w in restrictions["too_babyish"] if w in text.lower()]
        if found:
            results.append(
                CheckResult(
                    name="age-appropriate-keywords",
                    passed=False,
                    message=(
                        "Words too babyish for ages {}: {}. "
                        "Use more mature language suitable for teens."
                    ).format(age_range, ', '.join(found)),
                    suggestion=(
                        "Replace babyish terms with age-appropriate language. "
                        "Example: 'potty training' -> 'bathroom habits'."
                    ),
                )
            )

    if not any(r.passed is False for r in results):
        results.append(
            CheckResult(
                name="age-appropriate-keywords",
                passed=True,
                message="Keywords are appropriate for ages {}.".format(age_range),
            )
        )

    return results


# Character count limit

def check_character_count(
    text: str,
    max_chars: int = 500,
) -> CheckResult:
    """Check that the description does not exceed the character limit."""
    count = len(text)
    if count <= max_chars:
        return CheckResult(
            name="character-count",
            passed=True,
            message="Character count ({}) within limit of {}.".format(count, max_chars),
        )
    return CheckResult(
        name="character-count",
        passed=False,
        message="Character count ({}) exceeds limit of {}.".format(count, max_chars),
        suggestion="Trim {} characters. Consider cutting adjectives or tightening phrasing.".format(count - max_chars),
    )


# Markdown/HTML formatting

def check_markdown_html_formatting(text: str) -> List[CheckResult]:
    """Check for balanced markdown and HTML formatting in the description.

    Flags unbalanced tags that could render incorrectly.
    """
    results: List[CheckResult] = []

    # Check for unbalanced HTML tags
    html_tags = re.findall(r"<[^>]+", text)
    open_tags = [t for t in html_tags if not t.startswith("</") and not t.startswith("<!")]
    close_tags = [t for t in html_tags if t.startswith("</")]

    # Self-closing tags
    self_closing = {"br", "img", "hr", "input", "meta", "link", "break"}
    balanced_open = []
    for tag in open_tags:
        tag_name = tag[1:].split()[0].lower()
        if tag_name not in self_closing:
            balanced_open.append(tag_name)

    # Check closing tags against opening tags
    for close in close_tags:
        tag_name = close[2:].split()[0].lower()
        if balanced_open and balanced_open[-1] == tag_name:
            balanced_open.pop()
        else:
            results.append(
                CheckResult(
                    name="markdown-html-formatting",
                    passed=False,
                    message="Unbalanced HTML tag: </{}>.".format(tag_name),
                    suggestion="Check for missing opening <{}> tag or remove the unmatched closing tag.".format(tag_name),
                )
            )
            break

    if not any(r.passed is False for r in results):
        if balanced_open:
            results.append(
                CheckResult(
                    name="markdown-html-formatting",
                    passed=False,
                    message="Unbalanced HTML tag: <{}> lacks closing tag.".format(balanced_open[0]),
                    suggestion="Add a closing tag </{}> or ensure the element is self-closing.".format(balanced_open[0]),
                )
            )
        else:
            results.append(
                CheckResult(
                    name="markdown-html-formatting",
                    passed=True,
                    message="Markdown/HTML formatting appears balanced.",
                )
            )

    return results


# Public API

def run_all_checks(
    text: str,
    *,
    max_chars: int = 500,
    age_range: str = "8-12",
) -> dict[str, list[CheckResult]]:
    """Run all quality checks on a book series description.

    Returns a dict mapping check names to lists of CheckResult objects.
    """
    return {
        "hook-voice": [check_hook_voice(text)],
        "age-appropriate-keywords": check_age_appropriate_keywords(text, age_range=age_range),
        "character-count": [check_character_count(text, max_chars=max_chars)],
        "markdown-html-formatting": check_markdown_html_formatting(text),
    }
