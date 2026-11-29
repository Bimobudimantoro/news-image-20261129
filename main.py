#!/usr/bin/env python3
"""Write the entry image to MAKEFUN_OUTPUT_DIR/entry.png (default /output)."""

import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.png"), os.path.join(out_dir, "entry.png"))
print("wrote", os.path.join(out_dir, "entry.png"))
