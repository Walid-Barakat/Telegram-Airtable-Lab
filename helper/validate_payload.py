"""
validate_payload.py

Standalone sanity-checker for the Telegram -> Notion lab.

Purpose: before trusting the n8n Set node's expressions, run a captured
(or sample) Telegram Trigger JSON payload through this script to confirm
every field path the workflow depends on actually exists. This mirrors
the "Recognize" step of the lab's CFU ladder: identify the trigger
output shape before building the Set mappings.

Usage:
    python3 validate_payload.py sample_payload.json
    python3 validate_payload.py            # uses the built-in example payload

Exit code 0 = all required fields found, 1 = one or more missing.
"""

import json
import sys
from typing import Any


# Field paths the n8n Set node expressions read from, expressed the same
# way you'd write them in n8n (dot notation), so this list stays easy to
# keep in sync with workflow/telegram-to-notion.json.
REQUIRED_PATHS = [
    "message.text",
    "message.from.username",   # allowed to be missing IF first_name exists
    "message.from.first_name",
    "message.chat.id",
]

FALLBACK_GROUPS = [
    {"message.from.username", "message.from.first_name"},
]


EXAMPLE_PAYLOAD = {
    "message": {
        "text": "How do I implement RAG for my documents?",
        "from": {"username": "sample_user", "first_name": "Sample"},
        "chat": {"id": -1001234567890, "title": "Support"},
    }
}


def get_path(data: dict, path: str) -> Any:
    node = data
    for part in path.split("."):
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


def validate(payload: dict) -> list[str]:
    """Return a list of human-readable problems. Empty list = all good."""
    problems = []
    found = {}

    for path in REQUIRED_PATHS:
        value = get_path(payload, path)
        found[path] = value

    # message.text is always mandatory
    if found.get("message.text") in (None, ""):
        problems.append("Missing 'message.text' — the Set node's 'Message text' field "
                         "and the IF guard both depend on this.")

    if found.get("message.chat.id") is None:
        problems.append("Missing 'message.chat.id' — the Set node's 'Chat' field needs this.")

    # username/first_name fallback group: at least one must be present
    for group in FALLBACK_GROUPS:
        if all(found.get(p) in (None, "") for p in group):
            problems.append(
                f"None of {sorted(group)} present — the 'Sender' expression "
                "'{{ $json.message.from.username || $json.message.from.first_name }}' "
                "would resolve to an empty string."
            )

    return problems


def main() -> int:
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            payload = json.load(f)
        source = sys.argv[1]
    else:
        payload = EXAMPLE_PAYLOAD
        source = "built-in example payload"

    print(f"Validating: {source}\n")

    problems = validate(payload)

    if not problems:
        print("✅ All required fields present. Safe to feed into the Set node mappings.")
        print("\nResolved values the Set node would produce:")
        print(f"  Sender       -> {payload['message']['from'].get('username') or payload['message']['from'].get('first_name')}")
        print(f"  Chat         -> {payload['message']['chat']['id']}"
              + (f" - {payload['message']['chat']['title']}" if payload['message']['chat'].get('title') else ""))
        print(f"  Message text -> {payload['message']['text']}")
        return 0
    else:
        print("❌ Problems found:")
        for p in problems:
            print(f"  - {p}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
