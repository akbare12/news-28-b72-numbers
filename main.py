#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261128, variant b72 (numbers).

Stdlib-only on purpose: the grader runs with the standard library only,
so importing PIL or numpy here would fail the run with exit 1. All the
drawing lives in gen.py (PIL, build-time); this file only copies the
already-rendered entry.png into the grader's output directory.

Rules learned the hard way (news-26 b170 / b187):
  - use shutil.copyfile() directly: it creates the destination with mode
    0644, readable by every user. tempfile.mkstemp() + os.replace()
    leaves mode 0600 and the scorer (another user) cannot read it.
  - never os.chmod() the output folder or its parent: the grader runs
    as user `nobody` and that raises PermissionError. chmod only the
    destination *file*, which is safe.
"""
import hashlib
import os
import shutil
import sys


def _here():
    """Directory holding this file (and entry.png)."""
    return os.path.dirname(os.path.abspath(__file__))


def _source_path():
    """The rendered image, sitting next to this file in the repo."""
    return os.path.join(_here(), "entry.png")


def _dest_dir():
    """Grader output dir, or a local 'out' fallback for manual runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "out")


def _dest_path():
    """Full destination path for the copied image."""
    return os.path.join(_dest_dir(), "entry.png")


def _sha256(path):
    """Hex digest of a file, read in chunks so big files stay cheap."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(1024 * 1024)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def _check_source(path):
    """Fail loudly (exit 2) when the rendered image is missing."""
    if not os.path.isfile(path):
        sys.stderr.write("missing source image: %s\n" % path)
        sys.exit(2)
    size = os.path.getsize(path)
    if size == 0 or size > 1024 * 1024:
        sys.stderr.write("bad source size %d: %s\n" % (size, path))
        sys.exit(2)
    return size


def main():
    """Copy entry.png to the output dir, verify, report, exit 0."""
    src = _source_path()
    size = _check_source(src)
    out_dir = _dest_dir()
    dst = _dest_path()
    # The output dir may not exist yet; creating it is fine (we never
    # chmod it — only the destination file gets a chmod, see below).
    os.makedirs(out_dir, exist_ok=True)
    # Direct copy: copyfile creates the destination with mode 0644,
    # world-readable, which is exactly what the scorer needs.
    shutil.copyfile(src, dst)
    # chmod ONLY the destination file (0644, world-readable). Never the
    # folder: the grader runs as `nobody` and chmod on its folder fails.
    os.chmod(dst, 0o644)
    # Verify the copy byte-for-byte before reporting success.
    if _sha256(dst) != _sha256(src):
        sys.stderr.write("copy mismatch: %s\n" % dst)
        sys.exit(3)
    mode = oct(os.stat(dst).st_mode & 0o777)
    print("copied %s (%d bytes) -> %s mode %s" % (src, size, dst, mode))
    return 0


if __name__ == "__main__":
    sys.exit(main())
