#!/usr/bin/env python3
"""World news for Saturday 28 November 2026, in one picture.

``entry.png`` — a 1024 by 1024 newspaper page drawn offline while this
entry was built — ships in this repository. This program writes it to the
output directory. It uses only the standard library, touches no network,
and never looks at the clock or at any random source, so every run writes
the same bytes.

    MAKEFUN_OUTPUT_DIR=/tmp/ni28-out python3 main.py
    python3 main.py --out-dir /tmp/ni28-out
    python3 main.py --verify-only

A missing or damaged image, or a folder that cannot be written, prints an
error and exits non-zero; a good run exits zero and prints what it wrote.
"""

import hashlib
import os
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
IMAGE_NAME = "entry.png"
EXPECTED_SIDE = 1024
MAX_BYTES = 1024 * 1024


def fail(reason):
    sys.stderr.write("error: " + reason + "\n")
    return 1


def read_image():
    """Load the bundled picture and check it is the expected PNG."""
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, IMAGE_NAME)
    with open(path, "rb") as handle:
        blob = handle.read()
    if len(blob) > MAX_BYTES:
        raise ValueError(
            "%s is %d bytes, over the %d-byte limit"
            % (IMAGE_NAME, len(blob), MAX_BYTES)
        )
    if len(blob) < 33 or blob[:8] != PNG_SIGNATURE:
        raise ValueError("%s is not a PNG file" % IMAGE_NAME)
    if blob[12:16] != b"IHDR" or int.from_bytes(blob[8:12], "big") != 13:
        raise ValueError("%s does not start with a 13-byte IHDR chunk" % IMAGE_NAME)
    width = int.from_bytes(blob[16:20], "big")
    height = int.from_bytes(blob[20:24], "big")
    if width != EXPECTED_SIDE or height != EXPECTED_SIDE:
        raise ValueError(
            "%s is %dx%d, expected %dx%d"
            % (IMAGE_NAME, width, height, EXPECTED_SIDE, EXPECTED_SIDE)
        )
    if not blob.endswith(b"IEND" + b"\xaeB`\x82"):
        raise ValueError("%s is truncated: no IEND chunk at the end" % IMAGE_NAME)
    return path, blob, width, height


def parse_args(argv):
    """Return (out_dir, verify_only) for the flags this program accepts."""
    out_dir = None
    verify_only = False
    index = 0
    while index < len(argv):
        arg = argv[index]
        if arg == "--verify-only":
            verify_only = True
        elif arg == "--out-dir":
            index += 1
            if index >= len(argv):
                raise ValueError("--out-dir needs a directory after it")
            out_dir = argv[index]
        elif arg.startswith("--out-dir="):
            out_dir = arg[len("--out-dir="):]
            if not out_dir:
                raise ValueError("--out-dir needs a non-empty directory")
        elif arg in ("-h", "--help"):
            print(__doc__)
            sys.exit(0)
        else:
            raise ValueError("unknown argument: " + arg)
        index += 1
    return out_dir, verify_only


def output_folder(flag_dir):
    """--out-dir wins, then $MAKEFUN_OUTPUT_DIR, then /output."""
    if flag_dir:
        return flag_dir
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir is not None:
        if env_dir == "":
            raise ValueError("MAKEFUN_OUTPUT_DIR is set but empty")
        return env_dir
    return "/output"


def run(argv):
    try:
        flag_dir, verify_only = parse_args(argv)
        path, blob, width, height = read_image()
    except (OSError, ValueError) as exc:
        return fail(str(exc))
    digest = hashlib.sha256(blob).hexdigest()
    if verify_only:
        print(
            "verified %s: %dx%d, %d bytes, sha256=%s"
            % (path, width, height, len(blob), digest)
        )
        return 0
    try:
        folder = output_folder(flag_dir)
        os.makedirs(folder, exist_ok=True)
        destination = os.path.join(folder, IMAGE_NAME)
        with open(destination, "wb") as handle:
            handle.write(blob)
        with open(destination, "rb") as handle:
            written = handle.read()
        if written != blob:
            raise ValueError("wrote %s but the bytes differ" % destination)
    except (OSError, ValueError) as exc:
        return fail(str(exc))
    print(
        "wrote %s: %dx%d, %d bytes, sha256=%s"
        % (destination, width, height, len(blob), digest)
    )
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
