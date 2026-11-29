#!/usr/bin/env python3
"""Check the entry without touching the network: size, dimensions, reruns."""

import hashlib
import os
import subprocess
import sys
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))


def digest(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def run():
    out = tempfile.mkdtemp()
    subprocess.run([sys.executable, os.path.join(HERE, "generate.py")], check=True,
                   env=dict(os.environ, MAKEFUN_OUTPUT_DIR=out), stdout=subprocess.DEVNULL)
    return os.path.join(out, "entry.png")


first, second = run(), run()
im = Image.open(first)
size = os.path.getsize(first)
assert im.size == (1024, 1024), im.size
assert size <= 1024 * 1024, size
assert digest(first) == digest(second), "two runs wrote different bytes"
assert digest(first) == digest(os.path.join(HERE, "entry.png")), "committed entry.png is stale"
print("ok", im.size, size, "bytes", digest(first))
