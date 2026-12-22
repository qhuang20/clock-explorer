# SPDX-License-Identifier: MIT
from hashlib import sha256
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build import build
from paper import PAPER_NAME, approved_paper, select_paper


class ManuscriptTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.release = self.root / ".local/release"
        self.source = self.root / "draft.pdf"
        self.approved = b"%PDF-1.7\nreviewed\n"
        self.source.write_bytes(self.approved)
        self.digest = sha256(self.approved).hexdigest()

    def test_missing_snapshot_is_optional_only_for_community_builds(self):
        self.assertIsNone(approved_paper(self.release))
        previous = self.root / "dist/project" / PAPER_NAME
        previous.parent.mkdir(parents=True)
        previous.write_bytes(self.approved)
        with (
            patch("build.ROOT", self.root),
            self.assertRaisesRegex(ValueError, "Missing approved"),
        ):
            build(require_paper=True)
        self.assertEqual(previous.read_bytes(), self.approved)

    def test_editing_the_draft_cannot_replace_the_reviewed_copy(self):
        select_paper(self.source, self.digest, self.release)
        self.source.write_bytes(b"%PDF-1.7\nnext draft\n")
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            select_paper(self.source, self.digest, self.release)
        self.assertEqual(approved_paper(self.release, required=True), self.approved)

    def test_incomplete_or_modified_snapshot_blocks_rebuild(self):
        select_paper(self.source, self.digest, self.release)
        pdf = self.release / PAPER_NAME
        pdf.write_bytes(b"%PDF-1.7\nchanged\n")
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            approved_paper(self.release)
        pdf.unlink()
        with self.assertRaisesRegex(ValueError, "Missing approved"):
            approved_paper(self.release)
