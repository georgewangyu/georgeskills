from __future__ import annotations

import contextlib
import csv
import io
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import send_email_gmail_api as sender  # noqa: E402

FOOTER = "Drafted and sent by an example assistant."


def fake_account() -> SimpleNamespace:
    return SimpleNamespace(
        email="owner@example.com",
        allow_send=True,
        assistant_signature=FOOTER,
        get_credentials=lambda: object(),
    )


def preview(*voice_args: str) -> tuple[int, str | None, str]:
    """Run the CLI in --preview-only mode with Gmail stubbed; return (code, body, stderr)."""
    captured: dict[str, str] = {}
    gmail = MagicMock()

    def capture(preview_dir, from_email, to, subject, body, **kwargs):
        captured["body"] = body
        return Path("preview.eml"), Path("preview.html")

    argv = ["send_email_gmail_api.py", "--account", "owner@example.com", "--to", "person@example.com",
            "--subject", "Hello", "--body", "Hi there.", "--preview-only", *voice_args]
    err = io.StringIO()
    with patch.object(sys, "argv", argv), \
            patch.object(sender, "find_account", return_value=fake_account()), \
            patch.object(sender, "build", return_value=gmail), \
            patch.object(sender, "write_preview_artifacts", side_effect=capture), \
            contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
        code = sender.main()
    gmail.users.assert_not_called()
    return code, captured.get("body"), err.getvalue()


class SendVoiceCliTests(unittest.TestCase):
    def test_owner_voice_has_no_footer(self) -> None:
        code, body, _ = preview("--voice", "owner")
        self.assertEqual(code, 0)
        self.assertEqual(body, "Hi there.\n")

    def test_assistant_voice_appends_configured_footer(self) -> None:
        code, body, _ = preview("--voice", "assistant")
        self.assertEqual(code, 0)
        self.assertEqual(body, f"Hi there.\n\n---\n{FOOTER}\n")

    def test_missing_voice_is_refused(self) -> None:
        code, body, err = preview()
        self.assertEqual(code, 2)
        self.assertIsNone(body)
        self.assertIn("--voice owner", err)
        self.assertIn("--voice assistant", err)

    def test_no_signature_is_owner_alias(self) -> None:
        code, body, _ = preview("--no-signature")
        self.assertEqual(code, 0)
        self.assertEqual(body, "Hi there.\n")
        code, body, _ = preview("--voice", "owner", "--no-signature")
        self.assertEqual((code, body), (0, "Hi there.\n"))

    def test_assistant_with_no_signature_is_refused(self) -> None:
        code, body, err = preview("--voice", "assistant", "--no-signature")
        self.assertEqual(code, 2)
        self.assertIsNone(body)
        self.assertIn("conflicts", err)


class BatchVoiceTests(unittest.TestCase):
    def run_batch(self, rows: list[dict[str, str]], voice: str | None) -> tuple[int, list[str], str, str]:
        fields = ["lead_id", "contact_email", "draft_subject", "draft_body", "draft_status", "voice"]
        bodies: list[str] = []

        def send(service, from_email, to, subject, body, cc=None, attachments=None):
            bodies.append(body)
            return f"msg-{len(bodies)}"

        with tempfile.TemporaryDirectory() as tmp:
            batch = Path(tmp) / "batch.csv"
            with batch.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                for number, row in enumerate(rows, start=1):
                    writer.writerow({"lead_id": f"lead-{number}", "contact_email": f"person{number}@example.com",
                                     "draft_subject": "Hello", "draft_body": "Body", "draft_status": "approved",
                                     **row})
            before = batch.read_text(encoding="utf-8")
            err = io.StringIO()
            with patch.object(sender, "get_thread_service", return_value=object()), \
                    patch.object(sender, "send_message_via_service", side_effect=send), \
                    contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
                code = sender.run_batch_send(
                    account=fake_account(), batch_csv=batch, output_csv=batch, log_path=None,
                    to_column="contact_email", subject_column="draft_subject", body_column="draft_body",
                    max_workers=1, skip_sent=True, cc=None, attachments=[], voice=voice,
                )
            unchanged = batch.read_text(encoding="utf-8") == before
        return code, bodies, err.getvalue(), "unchanged" if unchanged else "changed"

    def test_row_without_voice_refuses_whole_batch(self) -> None:
        code, bodies, err, csv_state = self.run_batch([{"voice": "assistant"}, {"voice": ""}], voice=None)
        self.assertEqual(code, 1)
        self.assertEqual(bodies, [])
        self.assertEqual(csv_state, "unchanged")
        self.assertIn("lead-2: no voice", err)

    def test_row_voice_and_flag_set_each_body(self) -> None:
        code, bodies, _, _ = self.run_batch([{"voice": "assistant"}, {"voice": ""}], voice="assistant")
        self.assertEqual(code, 0)
        self.assertEqual(bodies, [f"Body\n\n---\n{FOOTER}\n"] * 2)
        code, bodies, _, _ = self.run_batch([{"voice": "owner"}, {"voice": "assistant"}], voice=None)
        self.assertEqual((code, bodies), (0, ["Body\n", f"Body\n\n---\n{FOOTER}\n"]))

    def test_row_voice_conflicting_with_flag_refuses_batch(self) -> None:
        code, bodies, err, _ = self.run_batch([{"voice": "assistant"}], voice="owner")
        self.assertEqual((code, bodies), (1, []))
        self.assertIn("conflicts", err)


if __name__ == "__main__":
    unittest.main()
