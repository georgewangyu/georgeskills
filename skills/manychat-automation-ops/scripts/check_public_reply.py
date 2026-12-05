"""Check the public-reply portion of an Instagram ManyChat release receipt."""

import argparse
import json
from pathlib import Path


def valid_replies(replies):
    return isinstance(replies, list) and bool(replies) and all(
        isinstance(reply, str) and reply.strip() for reply in replies
    )


def check(receipt, expected, approved_replies=None):
    campaign = receipt.get("manychat") if isinstance(receipt, dict) else None
    evidence = campaign.get("public_reply") if isinstance(campaign, dict) else None
    if not isinstance(evidence, dict):
        return "missing manychat.public_reply evidence"
    if evidence.get("saved_enabled") is not expected:
        return "saved public-reply switch is missing or differs from the approved setting"
    if expected:
        replies = evidence.get("saved_replies")
        if not valid_replies(approved_replies):
            return "enabled public replies require the nonblank approved reply variants"
        if not valid_replies(replies):
            return "missing or blank saved public-reply text"
        if replies != approved_replies:
            return "saved public-reply variants differ from the exact approved copy"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--expected", choices=["on", "off"], required=True)
    parser.add_argument("--approved-replies", type=Path, help="JSON array from the approved campaign brief")
    args = parser.parse_args()
    try:
        receipt = json.loads(args.receipt.read_text())
        approved_replies = json.loads(args.approved_replies.read_text()) if args.approved_replies else None
    except (OSError, ValueError) as error:
        parser.exit(1, f"Cannot read receipt or approved copy: {error}\n")
    error = check(receipt, args.expected == "on", approved_replies)
    if error:
        parser.exit(1, f"Public reply unverified: {error}\n")
    print("Public-reply configuration evidence matches the approved setting.")


if __name__ == "__main__":
    main()
