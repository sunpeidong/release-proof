#!/usr/bin/env python3
"""Render a release review from target-bound observations."""

import argparse
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

LABELS = {
    "en": {
        "pass": "Passed", "fail": "Failed", "blocked": "Blocked",
        "pending": "Pending", "conflict": "Conflicting outcomes need review.",
        "missing": "No matching observation in the required scope and time window.",
        "headers": ("Check", "Status", "Target", "Evidence"),
    },
    "zh": {
        "pass": "通过", "fail": "失败", "blocked": "受阻",
        "pending": "待验证", "conflict": "证据结论冲突，需要复核。",
        "missing": "要求的范围和时间窗口内缺少对应证据。",
        "headers": ("检查项", "状态", "目标范围", "证据"),
    },
}


def nonempty_text(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a nonempty string")
    return value


def scope_map(value):
    if not isinstance(value, dict) or not value:
        raise ValueError("scope must be a nonempty object")
    for key, item in value.items():
        nonempty_text(key, "scope key")
        nonempty_text(item, f"scope.{key}")
    return value


def timestamp(value):
    value = nonempty_text(value, "timestamp")
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    result = datetime.fromisoformat(value)
    if result.tzinfo is None:
        raise ValueError("timestamp must include a time zone")
    return result


def object_rows(document, key):
    rows = document.get(key)
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise ValueError(f"{key} must be a list of objects")
    return rows


def load_review(path):
    document = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(document, dict):
        raise ValueError("review must be a JSON object")
    title = nonempty_text(document.get("title"), "title")
    since = timestamp(document["since"]) if "since" in document else None
    checks = {}
    for check in object_rows(document, "checks"):
        check_id = nonempty_text(check.get("id"), "check.id")
        if check_id in checks:
            raise ValueError(f"duplicate check ID {check_id!r}")
        checks[check_id] = (
            nonempty_text(check.get("label"), "check.label"), scope_map(check.get("scope"))
        )
    if not checks:
        raise ValueError("review must include at least one check")

    observations = defaultdict(list)
    for item in object_rows(document, "observations"):
        check_id = nonempty_text(item.get("check"), "observation.check")
        if check_id not in checks:
            raise ValueError(f"unknown check ID {check_id!r}")
        outcome = item.get("outcome")
        if outcome not in ("pass", "fail", "blocked"):
            raise ValueError(f"invalid outcome for {check_id!r}")
        source = nonempty_text(item.get("source"), "observation.source")
        scope = scope_map(item.get("scope"))
        observed_at = timestamp(item.get("observed_at"))
        expected_scope = checks[check_id][1]
        scope_matches = all(scope.get(key) == value for key, value in expected_scope.items())
        if scope_matches and (since is None or observed_at >= since):
            observations[check_id].append((observed_at, outcome, source))
    return title, checks, observations


def result_for(records, labels):
    if not records:
        return "pending", labels["missing"]
    newest = max(record[0] for record in records)
    latest = [record for record in records if record[0] == newest]
    outcomes = {record[1] for record in latest}
    evidence = "; ".join(dict.fromkeys(record[2] for record in latest))
    evidence = f"{newest.isoformat()} — {evidence}"
    if len(outcomes) > 1:
        return "pending", f'{labels["conflict"]} {evidence}'
    return latest[0][1], evidence


def markdown_text(value):
    line = " ".join(value.splitlines())
    for character in ("\\", "|", "`", "[", "]", "*", "_", "<", ">"):
        line = line.replace(character, "\\" + character)
    return line


def table_row(values):
    return "| " + " | ".join(markdown_text(value) for value in values) + " |"


def render(title, checks, observations, language):
    labels = LABELS[language]
    lines = [
        "# " + markdown_text(title), "",
        table_row(labels["headers"]), "| --- | --- | --- | --- |",
    ]
    statuses = set()
    for check_id, (label, target) in checks.items():
        status, evidence = result_for(observations[check_id], labels)
        statuses.add(status)
        scope = ", ".join(f"{key}={value}" for key, value in target.items())
        lines.append(table_row((label, labels[status], scope, evidence)))
    print("\n".join(lines))
    if "fail" in statuses:
        return 1
    return 0 if statuses == {"pass"} else 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path, help="path to a local JSON review")
    parser.add_argument("--lang", choices=tuple(LABELS), default="en")
    args = parser.parse_args()
    try:
        review = load_review(args.review)
    except (OSError, ValueError) as error:
        print(f"Invalid review: {error}", file=sys.stderr)
        return 3
    return render(*review, args.lang)


if __name__ == "__main__":
    sys.exit(main())
