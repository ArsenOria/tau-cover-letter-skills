#!/usr/bin/env python3
"""Assemble a cover letter with an accompanying approval map."""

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


def prepare_letter(data):
    brief = object_value(data, "brief")
    candidate = line(brief.get("candidate"), "candidate")
    job = object_value(brief.get("job"), "job")
    role = line(job.get("role"), "job.role")
    employer = line(job.get("employer"), "job.employer")
    focus = line(job.get("focus"), "job.focus")

    evidence = brief.get("evidence")
    if not isinstance(evidence, list) or not 1 <= len(evidence) <= 3:
        raise ValueError("evidence must contain one to three approved examples")

    examples = []
    seen = set()
    for index, item in enumerate(evidence, 1):
        record = object_value(item, f"evidence #{index}")
        key = line(record.get("id"), "evidence.id")
        if not IDENTIFIER.fullmatch(key) or key in seen:
            raise ValueError(f"invalid or repeated evidence ID {key!r}")
        seen.add(key)
        sentence = line(record.get("sentence"), "evidence.sentence")
        locator = line(record.get("source"), "evidence.source")
        examples.append((key, sentence, locator))

    display_role, display_employer, display_focus = map(markdown, (role, employer, focus))
    letter = [
        "Dear Hiring Team,",
        "",
        f"I'm applying for the {display_role} role at {display_employer}. "
        f"I'm interested in the posting's focus on {display_focus}.",
        "",
        " ".join(markdown(sentence) for _, sentence, _ in examples),
        "",
        "Thank you for considering my application. I would welcome a conversation about the role.",
        "",
        "Sincerely,",
        markdown(candidate),
        "",
        "---",
        "",
        "## Evidence map for review",
        "",
    ]
    for key, sentence, locator in examples:
        letter.append(f"- **{markdown(key)}** · {markdown(sentence)} · {markdown(locator)}")
    return "\n".join(letter) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.brief.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
        report = prepare_letter(data)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Error: {error}\n")
    sys.stdout.write(report)


if __name__ == "__main__":
    main()
