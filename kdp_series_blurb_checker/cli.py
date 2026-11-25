"""CLI entry point for kdp-series-blurb-suite."""

from __future__ import annotations

import sys
import argparse

from kdp_series_blurb_checker.checker import run_all_checks


def format_result(check_name: str, result: object) -> str:
    """Format a CheckResult or list of CheckResults for CLI output."""
    if check_name == "age-appropriate-keywords":
        results = result if isinstance(result, list) else [result]
        lines = [f"  {r.name}: {'PASS' if r.passed else 'FAIL'} — {r.message}" for r in results]
        return "\n".join(lines)
    other = {"hook-voice", "character-count", "markdown-html-formatting"}
    if check_name in other:
        results = result if isinstance(result, list) else [result]
        return "\n".join([f"  {r.name}: {'PASS' if r.passed else 'FAIL'} — {r.message}" for r in results])
    return str(result)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check book series descriptions for quality consistency."
    )
    parser.add_argument(
        "description",
        nargs="?",
        default=None,
        help="Book series description text to check (or read from stdin)",
    )
    parser.add_argument(
        "--max-chars",
        type=int,
        default=500,
        help="Maximum character count for the description (default: 500)",
    )
    parser.add_argument(
        "--age-range",
        type=str,
        default="8-12",
        choices=["8-12", "13-18"],
        help="Target age range for keyword appropriateness (default: 8-12)",
    )
    args = parser.parse_args(argv)

    # Read description from argument or stdin
    if args.description is not None:
        description = args.description
    else:
        description = sys.stdin.read().strip()

    if not description:
        print("Error: No description provided. Provide a description text or pipe via stdin.", file=sys.stderr)
        return 1

    # Run all checks
    results = run_all_checks(description, max_chars=args.max_chars, age_range=args.age_range)

    # Output results
    all_passed = True
    for check_name, check_results in results.items():
        formatted = format_result(check_name, check_results)
        print(f"[{check_name.upper()}]")
        print(formatted)
        if not check_results[0].passed:
            all_passed = False

    # Summary
    print()
    if all_passed:
        print("All checks passed!")
    else:
        print("Some checks failed. Review the output above for details.")

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())