"""Check the public-reply portion of an Instagram ManyChat release receipt."""

import argparse
import json
from pathlib import Path


def check(receipt, expected):
    campaign = receipt.get("manychat") if isinstance(receipt, dict) else None
    evidence = campaign.get("public_reply") if isinstance(campaign, dict) else None
    if not isinstance(evidence, dict):
        return "missing manychat.public_reply evidence"
    if evidence.get("saved_enabled") is not expected:
        return "saved public-reply switch is missing or differs from the approved setting"
    if expected:
        replies = evidence.get("saved_replies")
        if not isinstance(replies, list) or not replies or not all(
            isinstance(reply, str) and reply.strip() for reply in replies
        ):
            return "missing or blank saved public-reply text"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--expected", choices=["on", "off"], required=True)
    args = parser.parse_args()
    try:
        receipt = json.loads(args.receipt.read_text())
    except (OSError, ValueError) as error:
        parser.exit(1, f"Cannot read receipt: {error}\n")
    error = check(receipt, args.expected == "on")
    if error:
        parser.exit(1, f"Public reply unverified: {error}\n")
    print("Public-reply configuration evidence matches the approved setting.")


if __name__ == "__main__":
    main()
