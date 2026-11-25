"""pytest tests for kdp_series_blurb_checker.checker."""

from kdp_series_blurb_checker.checker import (
    CheckResult,
    check_age_appropriate_keywords,
    check_character_count,
    check_hook_voice,
    run_all_checks,
)


def test_check_result_dataclass():
    result = CheckResult(name="test", passed=True, message="all good")
    assert result.name == "test"
    assert result.passed is True
    assert result.message == "all good"
    assert result.suggestion is None

    result2 = CheckResult(name="test2", passed=False, message="bad", suggestion="fix it")
    assert result2.suggestion == "fix it"


def test_check_hook_voice_friendly():
    """Friendly voice should pass."""
    result = check_hook_voice("Step by step, like a friend would show you")
    assert result.passed is True
    assert "consistent" in result.message


def test_check_hook_voice_formal():
    """Formal voice should fail."""
    result = check_hook_voice("Furthermore, therefore, consequently, the algorithm proceeds")
    assert result.passed is False


def test_check_hook_voice_no_patterns():
    """No patterns detected should nudge the user."""
    result = check_hook_voice("Some random text without connectors.")
    assert result.passed is False


def test_check_age_appropriate_keywords_8_12_too_advanced():
    """Advanced keywords should be flagged for ages 8-12."""
    results = check_age_appropriate_keywords(
        "This book teaches neural network and deep learning", age_range="8-12"
    )
    assert any(r.passed is False for r in results)
    advanced_found = any(
        r.name == "age-appropriate-keywords" and not r.passed for r in results
    )
    assert advanced_found


def test_check_age_appropriate_keywords_8_12_ok():
    """Simple language should pass for ages 8-12."""
    results = check_age_appropriate_keywords(
        "Step by step you can learn AI", age_range="8-12"
    )
    assert any(r.passed is True for r in results)


def test_check_age_appropriate_keywords_13_18_too_advanced():
    """Advanced keywords should be flagged for ages 13-18."""
    results = check_age_appropriate_keywords(
        "This book teaches artificial intelligence and API usage", age_range="13-18"
    )
    assert any(r.passed is False for r in results)


def test_check_age_appropriate_keywords_13_18_too_babyish():
    """Babyish keywords should be flagged for ages 13-18."""
    results = check_age_appropriate_keywords(
        "See spot run and nap time", age_range="13-18"
    )
    assert any(r.passed is False for r in results)


def test_check_age_appropriate_keywords_13_18_ok():
    """Appropriate language should pass for ages 13-18."""
    results = check_age_appropriate_keywords(
        "Learn AI tools step by step", age_range="13-18"
    )
    assert any(r.passed is True for r in results)


def test_check_character_count_within_limit():
    """Description within character limit should pass."""
    result = check_character_count("Hello world", max_chars=100)
    assert result.passed is True
    assert "within limit" in result.message


def test_check_character_count_over_limit():
    """Description over character limit should fail."""
    long_text = "a " * 300  # 600 chars
    result = check_character_count(long_text, max_chars=500)
    assert result.passed is False
    assert "exceeds" in result.message


def test_run_all_checks_basic():
    """Run all checks on a description."""
    text = "Step by step, like a friend would learn AI."
    results = run_all_checks(text, max_chars=500, age_range="8-12")
    assert "hook-voice" in results
    assert "age-appropriate-keywords" in results
    assert "character-count" in results
    assert "markdown-html-formatting" in results


def test_run_all_checks_character_count_fail():
    """Character count check should fail on long text."""
    long_text = "a " * 600
    results = run_all_checks(long_text, max_chars=500, age_range="8-12")
    cc_results = results["character-count"]
    assert cc_results[0].passed is False