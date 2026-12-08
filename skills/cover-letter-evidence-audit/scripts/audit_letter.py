#!/usr/bin/env python3
"""Check extracted cover letter claims against approved wording and target details."""

import argparse
import json
import re
import sys
from pathlib import Path


IDENTIFIER = re.compile(r"[A-Za-z][A-Za-z0-9_-]*\Z")


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def object_value(value, name):
    if not isinstance(value, dict):
        raise ValueError(f"{name} must be an object")
    return value


def line(value, name):
    if not isinstance(value, str) or not value.strip() or len(value.splitlines()) != 1:
        raise ValueError(f"{name} must be a nonempty single line")
    return value.strip()


def markdown(text):
    return re.sub(r"([\\`*_{}\[\]<>|])", r"\\\1", text)


def target(data, title):
    job = object_value(data.get("job"), f"{title}.job")
    return {
        "Role": line(job.get("role"), f"{title}.job.role"),
        "Employer": line(job.get("employer"), f"{title}.job.employer"),
    }


def audit(brief_data, draft_data):
    brief = object_value(brief_data, "brief")
    draft = object_value(draft_data, "draft")
    approved_job = target(brief, "brief")
    draft_job = target(draft, "draft")

    evidence = brief.get("evidence")
    if not isinstance(evidence, list) or not evidence:
        raise ValueError("evidence must contain approved examples")
    approved = {}
    for index, item in enumerate(evidence, 1):
        record = object_value(item, f"evidence #{index}")
        key = line(record.get("id"), "evidence.id")
        if not IDENTIFIER.fullmatch(key) or key in approved:
            raise ValueError(f"invalid or repeated evidence ID {key!r}")
        approved[key] = (
            line(record.get("sentence"), "evidence.sentence"),
            line(record.get("source"), "evidence.source"),
        )

    claims = draft.get("claims")
    if not isinstance(claims, list) or not claims:
        raise ValueError("claims must contain the factual sentences from the draft")
    results = [
        "# Cover letter evidence audit",
        "",
        "## Target",
        "",
    ]
    findings = 0
    for field in approved_job:
        expected = approved_job[field]
        actual = draft_job[field]
        if actual == expected:
            results.append(f"- {field} · Matches · {markdown(actual)}")
        else:
            findings += 1
            results.append(f"- {field} · Review · Draft says {markdown(actual)}. Brief lists {markdown(expected)}.")

    results.extend(["", "## Claims", ""])
    for index, item in enumerate(claims, 1):
        record = object_value(item, f"claim #{index}")
        sentence = line(record.get("sentence"), "claim.sentence")
        key = record.get("evidence_id")
        if key is not None:
            key = line(key, "claim.evidence_id")
            if not IDENTIFIER.fullmatch(key):
                raise ValueError(f"invalid claim evidence ID {key!r}")

        if key not in approved:
            findings += 1
            reason = "No evidence ID supplied." if key is None else f"Unknown evidence ID {markdown(key)}."
            results.append(f"{index}. **Review** · {markdown(sentence)} · {reason}")
            continue

        expected, locator = approved[key]
        if sentence == expected:
            results.append(f"{index}. **Matches** · {markdown(sentence)} · {markdown(key)} · {markdown(locator)}")
        else:
            findings += 1
            results.append(
                f"{index}. **Review** · {markdown(sentence)} · Approved wording is {markdown(expected)} "
                f"· {markdown(key)} · {markdown(locator)}"
            )

    results.extend(["", f"Review items · {findings}"])
    return "\n".join(results) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("draft_claims", type=Path)
    args = parser.parse_args()
    try:
        brief = json.loads(args.brief.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
        draft = json.loads(args.draft_claims.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
        report = audit(brief, draft)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Error: {error}\n")
    sys.stdout.write(report)


if __name__ == "__main__":
    main()
