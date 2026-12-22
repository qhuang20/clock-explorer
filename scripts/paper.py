# SPDX-License-Identifier: MIT
"""Select an approved PDF for local site builds without publishing it."""

import argparse
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from project import ROOT

PAPER_NAME = "gflownet-circuits-paper.pdf"
CHECKSUM = PAPER_NAME + ".sha256"


def verify(data, expected):
    if not data.startswith(b"%PDF-") or sha256(data).hexdigest() != expected:
        raise ValueError("Manuscript is not a PDF or differs from the approved SHA-256")


def approved_paper(directory, *, required=False):
    """Read one verified snapshot. Community builds may omit it entirely."""
    if not directory.exists() and not required:
        return None
    pdf = directory / PAPER_NAME
    checksum = directory / CHECKSUM
    if not pdf.is_file() or not checksum.is_file():
        raise ValueError("Missing approved manuscript or checksum in " + str(directory))
    if pdf.is_symlink() or checksum.is_symlink():
        raise ValueError("The approved snapshot and checksum must be regular files")
    data = pdf.read_bytes()
    verify(data, checksum.read_text(encoding="ascii").strip())
    return data


def select_paper(source, expected, directory):
    data = source.read_bytes()
    verify(data, expected)
    directory.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=directory) as tmp:
        pdf = Path(tmp) / PAPER_NAME
        checksum = Path(tmp) / CHECKSUM
        pdf.write_bytes(data)
        checksum.write_text(expected + "\n", encoding="ascii")
        pdf.replace(directory / PAPER_NAME)
        checksum.replace(directory / CHECKSUM)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--sha256", required=True, help="Digest of the reviewed PDF")
    args = parser.parse_args()
    select_paper(args.pdf, args.sha256, ROOT / ".local/release")
    print("Selected local copy", args.sha256)
